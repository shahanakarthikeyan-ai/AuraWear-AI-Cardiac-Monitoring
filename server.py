import json
import time
import threading
from flask import Flask, Response, render_template, stream_with_context

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from agents.sensor_agent import SensorAgent
from agents.calibration_agent import CalibrationAgent
from agents.window_buffer_agent import WindowBufferAgent
from agents.prediction_agent import PredictionAgent
from agents.proactive_alert_agent import ProactiveAlertAgent
from agents.online_learning_agent import OnlineLearningAgent

app = Flask(__name__)

# Initialize agents once
sensor = SensorAgent(mode="auto")
calibration = CalibrationAgent()
window = WindowBufferAgent(window_size=16)
predictor = PredictionAgent()
alerter = ProactiveAlertAgent("Demo Patient")
learner = OnlineLearningAgent("Demo Patient")

# Calibrate on startup
calibration.calibrate(sensor, samples=8)
sensor.cycle = 0

# Shared stream state
state_lock = threading.Lock()
latest_payload = {
    "cycle": 0,
    "timestamp": "",
    "sim_time": "Waiting for data...",
    "heart_rate": 0,
    "spo2": 0,
    "hrv": 0,
    "systolic_bp": 0,
    "body_temp": 0,
    "stress_index": 0,
    "alert_level": "COLLECTING",
    "risk_score": 0,
    "predicted_hours": "Collecting data...",
    "confidence": 0,
    "indicators": ["Accumulating data..."],
    "window_fill": 0,
    "is_ready": False,
}

producer_started = False


def generate_sensor_data():
    """Generate sensor readings once, independently of browser connections."""
    global latest_payload

    cycle = 0
    last_alert_level = None

    while True:
        try:
            data = sensor.simulate()

            if not sensor.validate(data):
                time.sleep(2)
                continue

            cycle += 1
            window.add(data)

            prediction = {}
            alert_level = "COLLECTING"

            if window.is_ready():
                stats = window.get_stats()
                baseline = calibration.get_baseline()
                prediction = predictor.predict(stats, baseline)
                alert_level = prediction.get("risk_level", "SAFE")

                # Process only risk-category transitions
                if alert_level != last_alert_level:
                    learner.log_session(stats, prediction, alert_level)
                    learner.update_risk_profile(
                        stats, prediction.get("risk_score", 0)
                    )
                    alerter.notify(prediction)
                    last_alert_level = alert_level

            payload = {
                "cycle": cycle,
                "timestamp": data["timestamp"],
                "sim_time": f"{(cycle * 15) // 60}h {(cycle * 15) % 60}m",
                "heart_rate": data["heart_rate"],
                "spo2": data["spo2"],
                "hrv": data["hrv"],
                "systolic_bp": data["systolic_bp"],
                "body_temp": data["body_temp"],
                "stress_index": round(data["stress_index"] * 100),
                "alert_level": alert_level,
                "risk_score": round(
                    prediction.get("risk_score", 0) * 100
                ),
                "predicted_hours": prediction.get(
                    "predicted_hours", "Collecting data..."
                ),
                "confidence": prediction.get("confidence_pct", 0),
                "indicators": prediction.get(
                    "key_indicators", ["Accumulating data..."]
                ),
                "window_fill": min(len(window.buffer), 16),
                "is_ready": window.is_ready(),
            }

            with state_lock:
                latest_payload = payload

        except Exception as exc:
            print(f"[DataProducer] Error: {exc}")

        time.sleep(2)


def start_producer():
    """Start exactly one background producer in this process."""
    global producer_started

    with state_lock:
        if producer_started:
            return
        producer_started = True

    thread = threading.Thread(
        target=generate_sensor_data,
        name="AuraWearDataProducer",
        daemon=True,
    )
    thread.start()
    print("[DataProducer] Single background sensor stream started.")


@app.route("/")
def index():
    return render_template("dashboard.html")


@app.route("/stream")
def stream():
    """Send the same latest sensor data to every connected browser."""

    def generate():
        last_sent_cycle = -1

        while True:
            with state_lock:
                payload = latest_payload.copy()

            if payload["cycle"] != last_sent_cycle:
                yield f"data: {json.dumps(payload)}\n\n"
                last_sent_cycle = payload["cycle"]

            time.sleep(0.25)

    return Response(
        stream_with_context(generate()),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("  AURA WEAR Dashboard Starting...")
    print("  Open browser at: http://localhost:5000")
    print("=" * 50 + "\n")

    start_producer()
    app.run(debug=False, threaded=True, port=5000)
