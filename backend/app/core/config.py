from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
LOG_DIR = BASE_DIR / "logs"

MODEL_PATH = MODEL_DIR / "threat_model.joblib"
LOG_FILE = LOG_DIR / "secure_events.jsonl"

FEATURE_NAMES = [
    "request_rate",
    "failed_logins",
    "packet_size",
    "unique_ports",
    "bytes_per_second",
    "same_ip_hits",
]

ATTACK_SEVERITY = {
    "normal": 5,
    "ddos": 95,
    "brute_force": 80,
    "malware": 90,
    "anomaly": 60,
}


def ensure_directories() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
