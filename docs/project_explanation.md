# Project Explanation

## Title

Autonomous Cyber Defense System Using Machine Learning, Risk Scoring, Self-Healing Response, and Tamper-Proof Logging.

## Problem Statement

Traditional intrusion detection systems usually detect attacks and generate alerts, but they often require manual response from a security analyst. During high-speed attacks such as DDoS or brute force attempts, delayed response can increase damage.

This project proposes an autonomous cyber defense system that detects attacks, calculates risk, selects a response, performs a safe self-healing action, stores tamper-proof logs, and explains the reason behind each decision.

## Objectives

- Detect normal and malicious traffic using machine learning.
- Classify threats such as DDoS, brute force, malware, and anomalies.
- Calculate a risk score using confidence, severity, and suspicious activity frequency.
- Automatically choose a defensive response.
- Maintain secure hash-chained logs to detect tampering.
- Provide explainable AI output for trust and transparency.
- Display live events and analytics in a web dashboard.

## Modules

### Data Collection Layer

The demo uses simulated traffic records. Each record contains features such as request rate, failed logins, packet size, unique ports, bytes per second, and repeated hits from the same IP.

### ML Threat Detection Engine

The backend trains a Random Forest classifier on generated demo profiles. In a production extension, this module can be trained using datasets like NSL-KDD or CICIDS2017.

### Decision Engine

The decision engine combines:

- predicted attack type
- model confidence
- severity of the attack
- frequency of suspicious activity

It then decides whether to automatically respond, alert an administrator, or monitor the event.

### Response Module

The response engine performs safe simulated actions:

- DDoS: block source IP
- Brute force: lock account
- Malware: isolate host
- Anomaly: rate limit source
- Low confidence: monitor only

### Tamper-Proof Logging

Each event log stores the previous log hash and current log hash. If any previous event is modified, the recalculated hash will not match the stored hash, proving that tampering occurred.

### Explainable AI

The system reports the top contributing features using Random Forest feature importance. This helps explain why the system predicted a particular attack type.

### Dashboard

The React dashboard displays:

- simulation controls
- latest decision
- confidence and risk score
- response action
- explainable AI factors
- attack analytics
- secure log verification result

## Risk Score Formula

```text
Risk Score = 0.5 * confidence + 0.3 * severity + 0.2 * frequency
```

The final risk level is:

```text
80-100 = HIGH
50-79  = MEDIUM
0-49   = LOW
```

## Future Enhancements

- Train with CICIDS2017 or NSL-KDD.
- Add live packet capture using Zeek or PyShark.
- Add SHAP-based explainability.
- Store events in PostgreSQL or MongoDB.
- Add administrator approval workflow.
- Integrate with real firewall APIs in a controlled lab.
