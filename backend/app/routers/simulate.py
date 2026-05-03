from fastapi import APIRouter, HTTPException

from app.ml.model import load_or_train_model
from app.schemas.threat import DefenseEvent, TrafficFeatures
from app.services.decision_engine import decide_action
from app.services.response_engine import execute_response
from app.services.secure_logger import append_event
from app.services.simulator import make_simulated_traffic


router = APIRouter(tags=["simulation"])
model = load_or_train_model()


@router.post("/analyze", response_model=DefenseEvent)
def analyze_traffic(traffic: TrafficFeatures) -> DefenseEvent:
    detection = model.predict(traffic)
    decision = decide_action(detection, traffic)
    response = execute_response(decision, traffic)
    return append_event(traffic, detection, decision, response)


@router.post("/simulate/{kind}", response_model=DefenseEvent)
def simulate_attack(kind: str) -> DefenseEvent:
    try:
        traffic = make_simulated_traffic(kind)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    detection = model.predict(traffic)
    decision = decide_action(detection, traffic)
    response = execute_response(decision, traffic)
    return append_event(traffic, detection, decision, response)
