
from datetime import datetime


class ProactiveAlertAgent:
    """
    SUB-AGENT 4: Proactive Alert Agent.

    Demonstration alert agent for AuraWear.
    All alerts are console simulations only.

    No real medical assessment, notifications, hospital
    communication, or emergency dispatch is performed.
    """

    def __init__(self, patient_name: str):
        self.name = "ProactiveAlertAgent"
        self.patient_name = patient_name
        self.alert_log = []

    def notify(self, prediction: dict) -> str:
        """Print a simulated alert based on the demo category."""

        level = prediction.get("risk_level", "UNKNOWN")
        demo_label = prediction.get(
            "predicted_hours", "Insufficient data"
        )
        score = prediction.get("risk_score", 0.0)
        conf = prediction.get("confidence_pct", 0)
        reasons = prediction.get("key_indicators", [])

        print(f"\n[{self.name}] SIMULATION ONLY - {level}")
        print(f"Demo indicator: {demo_label}")
        print(f"Demo score: {score} | Data completeness: {conf}%")
        print(f"Indicators: {', '.join(reasons)}")
        print(
            "NOTICE: This is not a medical assessment "
            "or a real notification."
        )

        if level == "SAFE":
            self._safe_status(score)
        elif level == "LOW":
            self._low_risk_nudge(score, conf)
        elif level == "MODERATE":
            self._moderate_warning(score, reasons)
        elif level == "HIGH":
            self._high_risk_alert(score, reasons)
        elif level == "CRITICAL":
            self._critical_emergency(score, reasons)
        else:
            print("\n[UNKNOWN - SIMULATION] Insufficient data.")

        self.alert_log.append({
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "level": level,
            "risk_score": score,
            "demo_indicator": demo_label,
            "simulation_only": True,
        })

        return level

    def _safe_status(self, score):
        print(f"\n[SAFE - SIMULATION] Demo score: {score}")
        print("No demo scoring threshold was crossed.")

    def _low_risk_nudge(self, score, conf):
        print(f"\n[LOW - SIMULATION] Demo score: {score}")
        print(f"Data completeness indicator: {conf}%")
        print("Example patient message:")
        print("A change was detected in the simulated readings.")
        print("Discuss real health concerns with a qualified clinician.")

    def _moderate_warning(self, score, reasons):
        print(f"\n[MODERATE - SIMULATION] Demo score: {score}")
        print("A moderate demo indicator has been generated.")
        print("Example patient message:")
        print("Consider discussing health concerns with a clinician.")
        print(f"Example caregiver message for {self.patient_name}:")
        print("A simulated moderate-category alert was generated.")
        print("Doctor portal: DEMO FLAG ONLY - no message was sent.")
        print(f"Demo indicators: {', '.join(reasons)}")

    def _high_risk_alert(self, score, reasons):
        print(f"\n[HIGH - SIMULATION] Demo score: {score}")
        print("A high demo indicator has been generated.")
        print("Example patient message:")
        print("This is a simulated high-category alert.")
        print("Seek appropriate medical advice for real health concerns.")
        print(f"Example caregiver message for {self.patient_name}:")
        print("A simulated high-category alert was generated.")
        print("Hospital: NO notification sent.")
        print("Ambulance: NOT contacted or dispatched.")
        print(f"Demo indicators: {', '.join(reasons)}")

    def _critical_emergency(self, score, reasons):
        print(f"\n[CRITICAL - SIMULATION ONLY] Demo score: {score}")
        print("A critical demo indicator has been generated.")
        print("IMPORTANT: This prototype cannot detect or confirm")
        print("a heart attack or predict when a medical event will occur.")
        print("For a real medical emergency, contact local emergency services.")
        print(f"Example caregiver message for {self.patient_name}:")
        print("A simulated critical-category alert was generated.")
        print("Hospital ER: NO contact made. No patient data shared.")
        print("Ambulance: NOT contacted or dispatched.")
        print(f"Demo indicators: {', '.join(reasons)}")
