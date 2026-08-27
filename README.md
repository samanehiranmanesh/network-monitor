# Network Health Monitor & Alerting Engine

A Python-based active monitoring engine designed to perform real-time latency checks, track node availability, and trigger diagnostic alerts.

## Key Capabilities
- **Regex Telemetry Extraction:** Uses Regular Expressions to parse system ping metrics (latency & status).
- **Automated Incident Alerting:** Generates formatted alerts for unreachable target nodes.
- **Historical Metrics Persistence:** Stores time-series latency profiles in formatted JSON logs.

## Quick Start
```bash
python monitor.py