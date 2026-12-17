
class PredictionAgent:
    """
    SUB-AGENT 3: Experimental Prediction Agent.

    Uses grouped rule-based sensor indicators and personal baseline
    deviations. This is a demonstration system, not a clinically
    validated cardiac-event prediction model.

    No event timing or medical diagnosis is predicted.
    """

    def __init__(self):
        self.name = "PredictionAgent"

    def predict(self, stats: dict, baseline: dict) -> dict:
        if not stats:
            return self._empty_result()

        risk_score, indicators = self._score_from_stats(
            stats, baseline or {}
        )

        risk_level, demo_label = self._classify_score(risk_score)
        confidence = self._estimate_confidence(stats)

        result = {
            "risk_score": round(risk_score, 2),
            "risk_level": risk_level,
            "predicted_hours": demo_label,
            "confidence_pct": confidence,
            "key_indicators": indicators,
            "window_duration": f"{stats.get('window_duration_min', 0)} min",
            "forecast_horizon": "Experimental demo indicator",
        }

        print(
            f"  [{self.name}] Demo score: {risk_score:.2f} "
            f"({risk_level}) | Data completeness indicator: {confidence}%"
        )

        return result

    def _score_from_stats(self, stats: dict, baseline: dict) -> tuple:
        """
        Groups related measurements to reduce double-counting.
        Each sensor category has a maximum contribution.
        These weights are experimental, not clinically validated.
        """

        contributions = []
        flags = []

        # 1. Heart-rate category: maximum 0.25
        hr = stats.get("heart_rate_mean", 70)
        hr_trend = stats.get("heart_rate_trend", 0)
        hr_base = baseline.get("heart_rate")

        hr_score = 0.0

        if hr > 110:
            hr_score = max(hr_score, 0.20)
            flags.append("High average heart-rate reading")
        elif hr > 95:
            hr_score = max(hr_score, 0.10)
            flags.append("Elevated average heart-rate reading")

        if hr_trend > 20:
            hr_score = max(hr_score, 0.12)
            flags.append("Rising heart-rate trend")

        if hr_base is not None and hr > hr_base + 15:
            hr_score = max(hr_score, 0.08)
            flags.append("Heart rate above personal baseline")

        contributions.append(min(hr_score, 0.25))

        # 2. Oxygen category: maximum 0.25
        spo2 = stats.get("spo2_mean", 98)
        spo2_min = stats.get("spo2_min", 98)
        spo2_base = baseline.get("spo2")

        oxygen_score = 0.0

        if spo2 < 94:
            oxygen_score = max(oxygen_score, 0.20)
            flags.append("Low average SpO2 reading")
        elif spo2 < 96:
            oxygen_score = max(oxygen_score, 0.10)
            flags.append("Reduced average SpO2 reading")

        if spo2_min < 92:
            oxygen_score = max(oxygen_score, 0.15)
            flags.append("Low minimum SpO2 reading")

        if spo2_base is not None and spo2 < spo2_base - 2:
            oxygen_score = max(oxygen_score, 0.08)
            flags.append("SpO2 below personal baseline")

        contributions.append(min(oxygen_score, 0.25))

        # 3. HRV category: maximum 0.20
        hrv = stats.get("hrv_mean", 60)
        hrv_trend = stats.get("hrv_trend", 0)
        hrv_base = baseline.get("hrv")

        hrv_score = 0.0

        if hrv < 20:
            hrv_score = max(hrv_score, 0.16)
            flags.append("Very low average HRV reading")
        elif hrv < 35:
            hrv_score = max(hrv_score, 0.08)
            flags.append("Low average HRV reading")

        if hrv_trend < -20:
            hrv_score = max(hrv_score, 0.10)
            flags.append("Declining HRV trend")

        if hrv_base is not None and hrv < hrv_base * 0.75:
            hrv_score = max(hrv_score, 0.08)
            flags.append("HRV below personal baseline")

        contributions.append(min(hrv_score, 0.20))

        # 4. Blood-pressure category: maximum 0.20
        bp = stats.get("systolic_bp_mean", 120)
        bp_max = stats.get("systolic_bp_max", 120)
        bp_base = baseline.get("systolic_bp")

        bp_score = 0.0

        if bp > 155:
            bp_score = max(bp_score, 0.15)
            flags.append("High average systolic reading")
        elif bp > 140:
            bp_score = max(bp_score, 0.08)
            flags.append("Elevated average systolic reading")

        if bp_max > 175:
            bp_score = max(bp_score, 0.12)
            flags.append("High maximum systolic reading")

        if bp_base is not None and bp > bp_base + 15:
            bp_score = max(bp_score, 0.08)
            flags.append("Blood pressure above personal baseline")

        contributions.append(min(bp_score, 0.20))

        # 5. Stress category: maximum 0.10
        stress = stats.get("stress_index_mean", 0.3)
        stress_base = baseline.get("stress_index")

        stress_score = 0.0

        if stress > 0.8:
            stress_score = max(stress_score, 0.08)
            flags.append("High average stress index")
        elif stress > 0.6:
            stress_score = max(stress_score, 0.04)
            flags.append("Elevated average stress index")

        if stress_base is not None and stress > stress_base + 0.20:
            stress_score = max(stress_score, 0.06)
            flags.append("Stress index above personal baseline")

        contributions.append(min(stress_score, 0.10))

        risk = sum(contributions)

        if not flags:
            flags.append(
                "No rule-based indicators crossed demo thresholds"
            )

        return min(round(risk, 2), 1.0), flags

    def _classify_score(self, risk_score: float) -> tuple:
        """Returns illustrative demo categories, not medical risk."""

        if risk_score >= 0.75:
            return "CRITICAL", "Very high demo indicator"
        elif risk_score >= 0.55:
            return "HIGH", "High demo indicator"
        elif risk_score >= 0.35:
            return "MODERATE", "Moderate demo indicator"
        elif risk_score >= 0.15:
            return "LOW", "Low demo indicator"
        else:
            return "SAFE", "No demo threshold crossed"

    def _estimate_confidence(self, stats: dict) -> int:
        """Data completeness indicator, not model confidence."""

        readings = stats.get("window_size_readings", 0)

        if readings >= 16:
            return 94
        elif readings >= 12:
            return 85
        elif readings >= 8:
            return 72
        else:
            return 60

    def _empty_result(self):
        return {
            "risk_score": 0.0,
            "risk_level": "UNKNOWN",
            "predicted_hours": "Insufficient data",
            "confidence_pct": 0,
            "key_indicators": ["Insufficient data"],
            "forecast_horizon": "Experimental demo indicator",
        }
