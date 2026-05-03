# API Examples

## Health Check

```bash
curl http://127.0.0.1:8000/api/health
```

## Simulate DDoS

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/ddos
```

## Simulate Brute Force

```bash
curl -X POST http://127.0.0.1:8000/api/simulate/brute_force
```

## Analyze Custom Traffic

```bash
curl -X POST http://127.0.0.1:8000/api/analyze ^
  -H "Content-Type: application/json" ^
  -d "{\"source_ip\":\"203.0.113.50\",\"request_rate\":900,\"failed_logins\":0,\"packet_size\":700,\"unique_ports\":8,\"bytes_per_second\":95000,\"same_ip_hits\":850}"
```

## Get Events

```bash
curl http://127.0.0.1:8000/api/events
```

## Verify Tamper-Proof Logs

```bash
curl http://127.0.0.1:8000/api/logs/verify
```
