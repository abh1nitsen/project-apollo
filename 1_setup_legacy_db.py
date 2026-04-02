import sqlite3
import h3

def setup_database():
    # Connect to a local file-based database (Simulating the Mainframe)
    conn = sqlite3.connect("legacy_mainframe.db")
    cursor = conn.cursor()

    # Create a table for our power grid infrastructure
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS transformers (
        id INTEGER PRIMARY KEY,
        lat REAL,
        lng REAL,
        h3_hexagon_id TEXT,
        age_years INTEGER
    )
    ''')

    # Insert dummy data (e.g., Substations in New York)
    transformers_data = [
        (1, 40.7128, -74.0060, 25), # NYC Substation 1 (25 years old)
        (2, 40.7306, -73.9866, 5),  # NYC Substation 2 (5 years old)
    ]

    for t_id, lat, lng, age in transformers_data:
        # MAGIC TRICK: Convert Lat/Lng to a standard H3 Hexagon (Resolution 8 is roughly city-block sized)
        hex_id = h3.latlng_to_cell(lat, lng, 8) 
        cursor.execute('''
        INSERT OR IGNORE INTO transformers (id, lat, lng, h3_hexagon_id, age_years) 
        VALUES (?, ?, ?, ?, ?)
        ''', (t_id, lat, lng, hex_id, age))

    conn.commit()
    conn.close()
    print("Legacy Mainframe DB created and spatial indexing complete!")

if __name__ == "__main__":
    setup_database()