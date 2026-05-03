from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.core.config import FEATURE_NAMES, LOG_FILE, ensure_directories
from app.schemas.threat import DefenseEvent, DecisionResult, DetectionResult, LogVerificationResult, TrafficFeatures


GENESIS_HASH = "0" * 64


def _canonical_json(data: dict) -> str:
    return json.dumps(data, sort_keys=True, separators=(",", ":"))


def _hash_entry(payload: dict) -> str:
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


def _read_entries(path: Path = LOG_FILE) -> list[dict]:
    ensure_directories()
    if not path.exists():
        return []

    entries = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def get_last_hash() -> str:
    entries = _read_entries()
    if not entries:
        return GENESIS_HASH
    return str(entries[-1]["current_hash"])


def append_event(
    traffic: TrafficFeatures,
    detection: DetectionResult,
    decision: DecisionResult,
    response: dict[str, str],
) -> DefenseEvent:
    ensure_directories()
    previous_hash = get_last_hash()
    base_event = {
        "event_id": str(uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source_ip": traffic.source_ip,
        "features": {name: float(getattr(traffic, name)) for name in FEATURE_NAMES},
        "detection": detection.model_dump(),
        "decision": decision.model_dump(),
        "response": response,
        "previous_hash": previous_hash,
    }
    current_hash = _hash_entry(base_event)
    event = {**base_event, "current_hash": current_hash}

    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event) + "\n")

    return DefenseEvent(**event)


def list_events(limit: int = 50) -> list[DefenseEvent]:
    entries = _read_entries()
    return [DefenseEvent(**entry) for entry in entries[-limit:]][::-1]


def verify_log_chain() -> LogVerificationResult:
    entries = _read_entries()
    previous_hash = GENESIS_HASH

    for index, entry in enumerate(entries, start=1):
        current_hash = entry.get("current_hash")
        entry_without_hash = {key: value for key, value in entry.items() if key != "current_hash"}

        if entry.get("previous_hash") != previous_hash:
            return LogVerificationResult(
                valid=False,
                checked_entries=index,
                message=f"Broken previous hash at log entry {index}.",
            )

        recalculated_hash = _hash_entry(entry_without_hash)
        if recalculated_hash != current_hash:
            return LogVerificationResult(
                valid=False,
                checked_entries=index,
                message=f"Log entry {index} was modified after creation.",
            )

        previous_hash = str(current_hash)

    return LogVerificationResult(
        valid=True,
        checked_entries=len(entries),
        message="Log chain is valid. No tampering detected.",
    )
