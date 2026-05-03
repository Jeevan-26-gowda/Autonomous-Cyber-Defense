from __future__ import annotations

from dataclasses import dataclass

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier

from app.core.config import FEATURE_NAMES, MODEL_PATH, ensure_directories
from app.schemas.threat import DetectionResult, TrafficFeatures


LABELS = np.array(["normal", "ddos", "brute_force", "malware", "anomaly"])


@dataclass
class ThreatModel:
    classifier: RandomForestClassifier

    def predict(self, traffic: TrafficFeatures) -> DetectionResult:
        values = np.array([[getattr(traffic, name) for name in FEATURE_NAMES]])
        probabilities = self.classifier.predict_proba(values)[0]
        best_index = int(np.argmax(probabilities))
        attack_type = str(self.classifier.classes_[best_index])
        confidence = round(float(probabilities[best_index] * 100), 2)

        explanation = self.explain(values[0])
        return DetectionResult(
            attack_type=attack_type,
            confidence=confidence,
            explanation=explanation,
        )

    def explain(self, feature_values: np.ndarray) -> list[dict[str, float | str]]:
        importances = self.classifier.feature_importances_
        total = float(np.sum(importances)) or 1.0
        rows = []

        for name, value, importance in zip(FEATURE_NAMES, feature_values, importances):
            rows.append(
                {
                    "feature": name,
                    "value": round(float(value), 2),
                    "importance": round(float((importance / total) * 100), 2),
                }
            )

        return sorted(rows, key=lambda item: float(item["importance"]), reverse=True)[:3]


def load_or_train_model() -> ThreatModel:
    ensure_directories()
    if MODEL_PATH.exists():
        classifier = joblib.load(MODEL_PATH)
    else:
        classifier = train_demo_model()
    return ThreatModel(classifier=classifier)


def train_demo_model() -> RandomForestClassifier:
    rng = np.random.default_rng(42)
    samples = []
    labels = []

    profiles = {
        "normal": ([20, 0, 500, 3, 2_000, 5], [10, 1, 120, 2, 800, 3]),
        "ddos": ([900, 0, 700, 8, 90_000, 850], [180, 1, 160, 4, 18_000, 160]),
        "brute_force": ([80, 45, 450, 4, 8_000, 120], [25, 15, 100, 2, 2_000, 40]),
        "malware": ([140, 5, 1_400, 28, 45_000, 65], [40, 4, 350, 8, 12_000, 30]),
        "anomaly": ([220, 8, 900, 15, 20_000, 180], [80, 7, 220, 6, 7_000, 80]),
    }

    for label, (mean, std) in profiles.items():
        generated = rng.normal(loc=np.array(mean), scale=np.array(std), size=(220, len(FEATURE_NAMES)))
        generated = np.clip(generated, 0, None)
        samples.extend(generated.tolist())
        labels.extend([label] * len(generated))

    classifier = RandomForestClassifier(n_estimators=160, random_state=42, class_weight="balanced")
    classifier.fit(np.array(samples), np.array(labels))

    ensure_directories()
    joblib.dump(classifier, MODEL_PATH)
    return classifier
