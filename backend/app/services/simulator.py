from app.schemas.threat import TrafficFeatures


def make_simulated_traffic(kind: str) -> TrafficFeatures:
    scenarios = {
        "normal": TrafficFeatures(
            source_ip="192.168.1.25",
            request_rate=18,
            failed_logins=0,
            packet_size=520,
            unique_ports=3,
            bytes_per_second=2_100,
            same_ip_hits=6,
        ),
        "ddos": TrafficFeatures(
            source_ip="203.0.113.10",
            request_rate=1_050,
            failed_logins=0,
            packet_size=760,
            unique_ports=8,
            bytes_per_second=110_000,
            same_ip_hits=980,
        ),
        "brute_force": TrafficFeatures(
            source_ip="198.51.100.42",
            request_rate=95,
            failed_logins=58,
            packet_size=430,
            unique_ports=4,
            bytes_per_second=9_500,
            same_ip_hits=155,
        ),
        "malware": TrafficFeatures(
            source_ip="192.0.2.77",
            request_rate=150,
            failed_logins=6,
            packet_size=1_650,
            unique_ports=33,
            bytes_per_second=52_000,
            same_ip_hits=70,
        ),
        "anomaly": TrafficFeatures(
            source_ip="203.0.113.88",
            request_rate=240,
            failed_logins=10,
            packet_size=950,
            unique_ports=17,
            bytes_per_second=23_000,
            same_ip_hits=205,
        ),
    }

    if kind not in scenarios:
        raise ValueError(f"Unknown simulation type: {kind}")
    return scenarios[kind]
