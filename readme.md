# Project Apollo: Enterprise AI Grid Resilience Pipeline



## Overview
This repository contains a localized, functional mock-up of an enterprise-grade AI architecture designed for the energy and manufacturing sectors. The core objective of this project is to demonstrate how to safely integrate cutting-edge Machine Learning (PyTorch) with 30-year-old legacy systems to predict catastrophic infrastructure failures before they occur.

Rather than just showcasing a standalone ML model, this project highlights **full-lifecycle data systems integration**, spatial-temporal feature engineering, and robust fail-safes required when deploying AI in high-stakes physical environments.

## The Architecture & Engineering Challenges Solved

Deploying AI in heavy industry requires bridging the gap between ancient databases and noisy real-time sensors. This pipeline solves four critical enterprise challenges:

1. **The Legacy Integration Problem (Simulated via SQLite):** Industrial clients rely on massive, aging relational databases. We simulate a legacy mainframe using `SQLite` and demonstrate how to perform real-time lookups (simulating Change Data Capture) without crashing the primary billing systems.
2. **The Spatial-Temporal Mismatch (Solved via Uber's H3):** IoT sensors report data in milliseconds and GPS coordinates; mainframes report in months and customer addresses. We utilize the `h3` geospatial indexing library to force real-time telemetry and static infrastructure data to share a common spatial key, acting as an aligned Feature Store.
3. **The "Garbage In, Garbage Out" Risk (Solved via Scikit-Learn):** A broken sensor sending bad data can trigger false AI alarms, shutting down physical grids. We implemented an Unsupervised "Bouncer" (`IsolationForest`) that quarantines anomalous data payloads *before* they reach the predictive model.
4. **The Predictive Brain (Powered by PyTorch):** Once the data stream is verified and joined with historical context, it is fed into a Supervised Deep Learning network to calculate the precise probability of an imminent physical failure.

## Tech Stack
* **Language:** Python 3.9+
* **Data Engineering & Spatial:** `pandas`, `numpy`, `h3` (Geospatial Indexing), `sqlite3`
* **Machine Learning Gatekeeper:** `scikit-learn` (Isolation Forest for anomaly detection)
* **Deep Learning Engine:** `torch` (PyTorch for supervised failure prediction)

## How to Run Locally

This project is entirely self-contained. You do not need any cloud credentials or massive GPUs to test the pipeline logic.

**1. Clone the repository and install dependencies:**

git clone [https://github.com/abh1nitsen/project-apollo.git](https://github.com/abh1nitsen/project-apollo.git)
cd project-apollo
pip install -r requirements.txt


**2. Initialize the Legacy Mainframe:**
Generates the mock infrastructure database with spatial indices.

python 1_setup_legacy_db.py

**3. Train the AI Models:**
Trains both the Unsupervised Sensor Bouncer and the PyTorch Predictive Neural Network, saving their weights to disk.

python 2_train_models.py

**4. Run the Live Streaming Engine:**
Simulates real-time IoT events hitting the pipeline, merging with legacy data, passing the security gate, and generating a prediction.

python 3_live_grid_engine.py

## Key Design Philosophies

Deploying AI in heavy industry requires bridging the gap between ancient databases and noisy real-time sensors. This pipeline solves four critical enterprise challenges:

1. **Customer-Centric AI:** AI should augment, not replace, domain experts. The final output provides a probabilistic score designed for a "Human-in-the-Loop" operational dashboard.
2. **Resilient Data Systems:** The inclusion of an anomaly detection gatekeeper demonstrates maturity in handling real-world, noisy telemetry data.
3. **Extensibility:** The architecture is designed so that the SQLite mock can be easily swapped for a Cloud Data Warehouse (like BigQuery/Snowflake), and the local sensor simulator can be swapped for a Kafka stream.
