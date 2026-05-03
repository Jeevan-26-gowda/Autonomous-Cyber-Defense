from app.schemas.threat import DecisionResult, TrafficFeatures


def execute_response(decision: DecisionResult, traffic: TrafficFeatures) -> dict[str, str]:
    simulated_actions = {
        "NO_ACTION": "No response needed.",
        "BLOCK_SOURCE_IP": f"Simulated firewall block for source IP {traffic.source_ip}.",
        "LOCK_ACCOUNT": "Simulated account lock after repeated failed login attempts.",
        "ISOLATE_HOST": f"Simulated isolation of host {traffic.source_ip} from the network.",
        "RATE_LIMIT_SOURCE": f"Simulated bandwidth limit for source IP {traffic.source_ip}.",
        "ALERT_ADMIN": "Security alert generated for administrator review.",
        "MONITOR_ONLY": "Traffic marked for continued monitoring.",
    }

    return {
        "status": "success",
        "mode": "simulation",
        "message": simulated_actions.get(decision.action, "Unknown action simulated."),
    }
