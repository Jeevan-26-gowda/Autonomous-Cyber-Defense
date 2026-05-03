from pydantic import BaseModel, Field


class TrafficFeatures(BaseModel):
    source_ip: str = Field(default="192.168.1.20")
    request_rate: float = Field(ge=0)
    failed_logins: float = Field(ge=0)
    packet_size: float = Field(ge=0)
    unique_ports: float = Field(ge=0)
    bytes_per_second: float = Field(ge=0)
    same_ip_hits: float = Field(ge=0)


class DetectionResult(BaseModel):
    attack_type: str
    confidence: float
    explanation: list[dict[str, float | str]]


class DecisionResult(BaseModel):
    action: str
    risk_score: float
    risk_level: str
    response_mode: str
    reason: str


class DefenseEvent(BaseModel):
    event_id: str
    timestamp: str
    source_ip: str
    features: dict[str, float]
    detection: DetectionResult
    decision: DecisionResult
    response: dict[str, str]
    previous_hash: str
    current_hash: str


class LogVerificationResult(BaseModel):
    valid: bool
    checked_entries: int
    message: str
