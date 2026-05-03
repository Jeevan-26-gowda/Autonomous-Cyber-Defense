from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import health, logs, simulate


app = FastAPI(
    title="Autonomous Cyber Defense System",
    description="ML threat detection, risk scoring, self-healing response, and tamper-proof logging.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(simulate.router, prefix="/api")
app.include_router(logs.router, prefix="/api")
