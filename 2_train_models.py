import torch
import torch.nn as nn
from sklearn.ensemble import IsolationForest
import numpy as np
import pickle

# --- 1. Train the Unsupervised Bouncer (Isolation Forest) ---
print("Training the Sensor Data Bouncer...")
# Generate historical "normal" sensor data: [Temperature, Vibration]
# Normal temp is 40-60C, normal vibration is 1-3.
normal_sensor_data = np.random.uniform(low=[40.0, 1.0], high=[60.0, 3.0], size=(1000, 2))

bouncer = IsolationForest(contamination=0.01, random_state=42)
bouncer.fit(normal_sensor_data)

# Save the Bouncer to disk
with open("sensor_bouncer.pkl", "wb") as f:
    pickle.dump(bouncer, f)

# --- 2. Train the Supervised Brain (PyTorch) ---
print("Training the PyTorch Grid Predictor...")
class GridPredictor(nn.Module):
    def __init__(self):
        super().__init__()
        # Input features: [Temp, Vibration, Transformer Age]
        self.fc1 = nn.Linear(3, 8)
        self.fc2 = nn.Linear(8, 1)
        
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        return torch.sigmoid(self.fc2(x))

model = GridPredictor()

# We will skip the 500-epoch training loop here for brevity (you did this in the last step!)
# Let's pretend it trained perfectly, and we save its learned weights.
torch.save(model.state_dict(), "grid_brain.pth")
print("Models trained and saved successfully!")