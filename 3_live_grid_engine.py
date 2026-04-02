import sqlite3
import h3
import pickle
import torch
import torch.nn as nn

# 1. Load the Models
class GridPredictor(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(3, 8)
        self.fc2 = nn.Linear(8, 1)
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        return torch.sigmoid(self.fc2(x))

brain = GridPredictor()
brain.load_state_dict(torch.load("grid_brain.pth", weights_only=True))
brain.eval()

with open("sensor_bouncer.pkl", "rb") as f:
    bouncer = pickle.load(f)

# 2. Connect to Legacy DB
conn = sqlite3.connect("legacy_mainframe.db")
cursor = conn.cursor()

def process_live_sensor_data(sensor_id, lat, lng, temp, vibration):
    print(f"\n--- New Data from Sensor {sensor_id} ---")
    
    # Step A: The Bouncer (Unsupervised Check)
    # IsolationForest outputs 1 for normal, -1 for anomaly/garbage
    is_valid = bouncer.predict([[temp, vibration]])[0]
    if is_valid == -1:
        print("BOUNCER ALERT: Data looks like garbage/sensor error. Quarantining!")
        return # Stop processing this bad data
    else:
        print("Bouncer Check Passed: Data format is clean.")

    # Step B: The Spatial Join (H3 Index)
    hex_id = h3.latlng_to_cell(lat, lng, 8)
    print(f"Mapped to Hexagon ID: {hex_id}")
    
    # Step C: Merge with Legacy Data (Feature Store concept)
    cursor.execute("SELECT age_years FROM transformers WHERE h3_hexagon_id=?", (hex_id,))
    result = cursor.fetchone()
    
    if result is None:
        print("No transformer found in this location in the mainframe.")
        return
        
    transformer_age = result[0]
    print(f"Legacy DB Match: Transformer is {transformer_age} years old.")

    # Step D: The Brain (PyTorch Supervised Prediction)
    # We feed it [Temperature, Vibration, Age]
    features = torch.tensor([temp, vibration, transformer_age], dtype=torch.float32)
    failure_probability = brain(features).item()
    
    print(f"AI Failure Probability: {failure_probability * 100:.2f}%")
    if failure_probability > 0.8:
        print("ACTION REQUIRED: Dispatch repair crew immediately!")

# --- SIMULATE THE LIVE STREAM ---

# Scenario 1: A perfectly normal day
process_live_sensor_data(sensor_id=101, lat=40.7128, lng=-74.0060, temp=45.0, vibration=1.5)

# Scenario 2: A bird lands on the sensor (Garbage Data)
process_live_sensor_data(sensor_id=102, lat=40.7128, lng=-74.0060, temp=999.0, vibration=0.0)

# Scenario 3: Real anomaly on an old machine!
process_live_sensor_data(sensor_id=103, lat=40.7128, lng=-74.0060, temp=85.0, vibration=6.5)

conn.close()