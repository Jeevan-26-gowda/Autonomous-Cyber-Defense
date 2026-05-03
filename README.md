# Autonomous Cyber Defense System

A final-year project demo for a self-healing cyber defense system.

It detects simulated threats, calculates confidence and risk, decides a response,
logs events using tamper-proof hash chaining, and displays everything in a web dashboard.

## Features

- ML-based threat detection using scikit-learn
- Rule-based decision engine with confidence thresholds
- Risk scoring from severity, confidence, and frequency
- Simulated self-healing responses
- Tamper-proof secure logging with SHA-256 hash chaining
- Explainable AI output using model feature importance
- FastAPI backend
- React + Chart.js dashboard

## Project Structure

```text
autonomous-cyber-defense/
  backend/
    app/
      core/
      ml/
      routers/
      schemas/
      services/
    data/
    logs/
    models/
    requirements.txt
    run.py
  frontend/
    index.html
    package.json
    src/
  docs/
```

## Run Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Backend runs at:

```text
http://127.0.0.1:8000
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## Run Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

```text
http://127.0.0.1:5173
```

## Demo Flow

1. Open the dashboard.
2. Click `Simulate DDoS`, `Simulate Brute Force`, `Simulate Malware`, or `Normal`.
3. Backend predicts threat type and confidence.
4. Decision engine calculates risk.
5. Response module performs a safe simulated action.
6. Secure logger stores a tamper-proof hash-chained log.
7. Dashboard updates with the latest events and risk chart.

## Important Safety Note

This project is designed for safe academic demonstration. The response module uses simulated defensive actions by default.
