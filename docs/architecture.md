# Architecture
Request -> keyword rules for labels + word overlap for duplicates -> JSON. It does not connect to GitHub.

## Operations
Prometheus scrapes `/metrics`; alerts fire on 5xx ratio and downtime. State is in memory and lost on restart.
