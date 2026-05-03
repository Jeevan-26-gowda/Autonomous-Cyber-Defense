# Viva Questions and Answers

## 1. What is the main aim of your project?

The main aim is to build an autonomous cyber defense system that not only detects cyber attacks but also decides and performs safe response actions automatically.

## 2. How is this different from a normal intrusion detection system?

A normal IDS mainly detects and alerts. This system detects, calculates risk, decides an action, performs a self-healing response, logs securely, and explains the decision.

## 3. Which machine learning model is used?

The project uses a Random Forest classifier because it works well on tabular network traffic features and provides feature importance for explainability.

## 4. What attacks can the system detect?

The demo supports normal traffic, DDoS, brute force, malware-like behavior, and anomaly traffic.

## 5. What is risk scoring?

Risk scoring is a numerical score from 0 to 100 that represents how dangerous an event is. It is calculated using model confidence, attack severity, and suspicious activity frequency.

## 6. Why is tamper-proof logging needed?

Security logs are important evidence. If attackers modify logs, investigation becomes difficult. Hash chaining helps detect whether any previous log entry was changed.

## 7. What is hash chaining?

Hash chaining means each log entry stores the hash of the previous log. If one log is modified, its hash changes and breaks the chain.

## 8. What is Explainable AI in this project?

Explainable AI shows the top features that influenced a prediction, such as high request rate or many failed login attempts.

## 9. Why are responses simulated?

The project uses simulated responses for safety in an academic environment. Real firewall or system actions can be added later in a controlled lab.

## 10. What are the future improvements?

Future improvements include real packet capture, real dataset training, SHAP explainability, database storage, and integration with firewall APIs.
