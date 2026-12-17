# AuraWear – AI-Based Smart Wearable Monitoring Prototype

AuraWear is an experimental AI-assisted wearable monitoring project exploring continuous physiological sensor data collection and analysis.

## Features
- Sensor data simulation and validation
- Personal baseline calibration
- Rolling-window statistical analysis
- Rule-based experimental indicator scoring
- Demonstration alert categories
- JSON-based session logging
- Real-time Flask dashboard using Server-Sent Events

## Architecture
Sensor Agent → Calibration Agent → Window Buffer Agent → Prediction Agent → Proactive Alert Agent → Online Learning / Data Logging Agent

## Technologies
- Python
- Flask
- HTML, CSS and JavaScript
- Server-Sent Events (SSE)
- JSON

## Run Locally
1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python server.py`
5. Open http://localhost:5000

## Important Disclaimer
AuraWear is an experimental, non-clinical prototype. Sensor readings may be simulated. Its rule-based scores and alert categories are not medically validated and must not be used for diagnosis, cardiac-event prediction, or emergency decisions. No real medical notifications or emergency dispatch are performed.

## Project Status
Prototype under development.
