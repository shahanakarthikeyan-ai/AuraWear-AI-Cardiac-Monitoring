# AuraWear - AI-Assisted Smart Wearable Monitoring

**Artificial Intelligence | Machine Learning | Deep Learning | IoT**

Developed by Shahana Karthikeyan
B.Tech - Artificial Intelligence and Data Science

## 1. Project Overview

AuraWear is an experimental smart wearable monitoring project exploring physiological data collection, personalized baseline calibration, time-series analysis, and proactive alert concepts.

The project combines AI/ML research with a Python-based multi-agent monitoring prototype.

**Project status:** Research and prototype development.

## 2. Objectives

- Explore continuous physiological signal monitoring.
- Investigate machine learning approaches for cardiac-related research.
- Analyze time-series sensor readings.
- Explore personalized baseline calibration.
- Develop a real-time monitoring dashboard.
- Investigate proactive alert mechanisms.

## 3. Current Software Architecture

Sensor Agent
-> Calibration Agent
-> Window Buffer Agent
-> Prediction Agent
-> Proactive Alert Agent
-> Online Learning / Data Logging Agent

### Implemented Components

- Sensor data simulation and validation.
- Personal baseline calibration.
- Rolling-window statistical feature extraction.
- Experimental rule-based indicator scoring.
- Demonstration alert categories.
- JSON-based session persistence.
- Flask dashboard with Server-Sent Events (SSE).

## 4. AI/ML Research

Models explored during project research:

- Long Short-Term Memory (LSTM)
- Gradient Boosting

Research areas include:

- Data preprocessing
- Feature engineering
- Time-series analysis
- Model training and evaluation
- Prediction calibration

A preliminary project result of **88.28% accuracy** has been reported in earlier model experimentation. Dataset details, evaluation methodology and reproducibility documentation should accompany this result.

**Important:** The current software implementation uses experimental rule-based scoring. It does not currently load or execute a trained LSTM or Gradient Boosting model.

## 5. Hardware Development

Proposed hardware components include:

- Arduino Nano
- Pulse sensor
- Physiological monitoring sensors
- Bluetooth connectivity
- Alert mechanism

Hardware integration and physical sensor validation are ongoing. The current dashboard can operate using simulated readings.

## 6. Technology Stack

- Python
- Flask
- Scikit-learn (research)
- TensorFlow (research)
- HTML, CSS and JavaScript
- JSON
- Arduino IDE (hardware development)

## 7. Running the Software

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Start the application:

   `python server.py`

5. Open `http://localhost:5000` in your browser.

## 8. Research and Intellectual Property

**UK Registered Design**

Sensor-Integrated Innerwear for Cardiac Monitoring and Alert

Design Registration Number: **6529941**

## 9. Future Development

- Integrate and validate physical sensors.
- Improve physiological signal preprocessing.
- Evaluate machine learning model generalization.
- Develop and validate time-series models.
- Investigate reliable alert mechanisms.
- Expand testing and documentation.

## 10. Important Disclaimer

AuraWear is an experimental, non-clinical research prototype. Sensor readings may be simulated. Its rule-based scores and alert categories are not medically validated and must not be used for diagnosis, cardiac-event prediction, or emergency decisions.

No real medical notifications, hospital communication, or emergency dispatch are performed. This project is not a substitute for professional medical care.

---

**Developed by Shahana Karthikeyan**
