from app.core.config import ATTACK_SEVERITY
from app.schemas.threat import DecisionResult, DetectionResult, TrafficFeatures


def calculate_risk_score(detection: DetectionResult, traffic: TrafficFeatures) -> float:
    severity = ATTACK_SEVERITY.get(detection.attack_type, 50)
    frequency = min(100.0, (traffic.request_rate * 0.08) + (traffic.same_ip_hits * 0.08) + (traffic.failed_logins * 1.2))
    risk_score = (0.5 * detection.confidence) + (0.3 * severity) + (0.2 * frequency)
    return round(min(100.0, risk_score), 2)


def risk_level(score: float) -> str:
    if score >= 80:
        return "HIGH"
    if score >= 50:
        return "MEDIUM"
    return "LOW"


def decide_action(detection: DetectionResult, traffic: TrafficFeatures) -> DecisionResult:
    score = calculate_risk_score(detection, traffic)
    level = risk_level(score)
    attack = detection.attack_type
    confidence = detection.confidence

    if attack == "normal":
        return DecisionResult(
            action="NO_ACTION",
            risk_score=score,
            risk_level=level,
            response_mode="observe",
            reason="Traffic was classified as normal, so no defensive action is required.",
        )

    if confidence >= 90 and score >= 80:
        action_map = {
            "ddos": "BLOCK_SOURCE_IP",
            "brute_force": "LOCK_ACCOUNT",
            "malware": "ISOLATE_HOST",
            "anomaly": "RATE_LIMIT_SOURCE",
        }
        action = action_map.get(attack, "ALERT_ADMIN")
        return DecisionResult(
            action=action,
            risk_score=score,
            risk_level=level,
            response_mode="automatic",
            reason=f"High confidence {confidence}% and high risk score {score} triggered automatic response.",
        )

    if confidence >= 60:
        return DecisionResult(
            action="ALERT_ADMIN",
            risk_score=score,
            risk_level=level,
            response_mode="suggested",
            reason=f"Confidence {confidence}% requires analyst review before automatic containment.",
        )

    return DecisionResult(
        action="MONITOR_ONLY",
        risk_score=score,
        risk_level=level,
        response_mode="observe",
        reason=f"Confidence {confidence}% is below response threshold, so the system will monitor only.",
    )
