
import json
import os
from datetime import datetime


class OnlineLearningAgent:
    """
    SUB-AGENT 5: Personal Data and Risk Trend Agent.

    Collects simulated prediction sessions, maintains a personal
    risk trend summary, and persists records as JSON.

    This version does NOT train or retrain an ML model.
    """

    def __init__(self, patient_name: str):
        self.name = "OnlineLearningAgent"
        self.patient_name = patient_name
        self.sessions = []
        self.risk_profile = {}

        safe_name = patient_name.replace(" ", "_")
        self.log_file = f"aura_{safe_name}_data.json"

        self._load_existing_data()

    def _load_existing_data(self):
        """Restore previously saved demo sessions."""
        if not os.path.exists(self.log_file):
            print(f"  [{self.name}] No previous session file found.")
            return

        try:
            with open(self.log_file, "r", encoding="utf-8") as file:
                saved_data = json.load(file)

            self.sessions = saved_data.get("sessions", [])
            self.risk_profile = saved_data.get("risk_profile", {})

            print(
                f"  [{self.name}] Restored "
                f"{len(self.sessions)} previous sessions."
            )

        except (json.JSONDecodeError, OSError) as exc:
            print(f"  [{self.name}] Could not load saved data: {exc}")

    def log_session(self, stats: dict, prediction: dict, alert_level: str):
        """Record one simulated prediction session."""
        entry = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "window_stats": stats,
            "prediction": prediction,
            "alert_level": alert_level,
            "patient": self.patient_name,
            "data_type": "simulated",
            "outcome_verified": False,
        }

        self.sessions.append(entry)
        self._save_data()

        print(
            f"  [{self.name}] Demo session saved. "
            f"Total sessions: {len(self.sessions)}"
        )

    def update_risk_profile(self, stats: dict, risk_score: float):
        """Maintain a descriptive summary of demo risk scores."""
        profile = self.risk_profile

        previous_count = profile.get("session_count", 0)
        previous_average = profile.get("avg_risk", 0.0)

        new_count = previous_count + 1
        new_average = (
            previous_average * previous_count + risk_score
        ) / new_count

        profile["avg_risk"] = round(new_average, 3)
        profile["session_count"] = new_count
        profile["last_updated"] = datetime.now().isoformat(
            timespec="seconds"
        )

        profile["latest_risk_score"] = round(risk_score, 2)

        self.risk_profile = profile
        self._save_data()

        print(
            f"  [{self.name}] Demo risk trend updated. "
            f"Average: {profile['avg_risk']} | "
            f"Sessions: {new_count}"
        )

    def get_training_summary(self) -> dict:
        """Summarize collected data without claiming training readiness."""
        high_risk = sum(
            1
            for session in self.sessions
            if session.get("prediction", {}).get("risk_score", 0) >= 0.6
        )

        return {
            "patient": self.patient_name,
            "total_sessions": len(self.sessions),
            "high_demo_risk_sessions": high_risk,
            "risk_profile": self.risk_profile,
            "ml_model_trained": False,
            "note": "Collected simulated sessions; no verified outcomes.",
        }

    def _save_data(self):
        """Persist collected sessions and profile to JSON."""
        export = {
            "patient": self.patient_name,
            "updated_at": datetime.now().isoformat(timespec="seconds"),
            "data_type": "simulated_demo_data",
            "ml_model_trained": False,
            "risk_profile": self.risk_profile,
            "sessions": self.sessions,
        }

        temporary_file = self.log_file + ".tmp"

        try:
            with open(temporary_file, "w", encoding="utf-8") as file:
                json.dump(export, file, indent=2)

            os.replace(temporary_file, self.log_file)

        except OSError as exc:
            print(f"  [{self.name}] Data save failed: {exc}")

    def export_training_data(self):
        """Export collected records for later research."""
        self._save_data()

        print(
            f"  [{self.name}] Demo data exported: {self.log_file}"
        )
        print(
            f"  [{self.name}] Sessions collected: {len(self.sessions)}"
        )
        print(
            f"  [{self.name}] No ML model has been trained."
        )
