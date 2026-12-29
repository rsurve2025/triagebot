# Spikes: triagebot

## 1. How far do keyword rules get on labels?
- Status: Done
- Method: evals/run.py, 12 hand-written titles written alongside the rules
- Result: 7 of 12 correct.
- Decision: Too weak to run unattended. Optimistic or not, real issues must be tested.

## 2. Model versus rules?
- Status: Blocked: needs model
- Method: 100 real labeled issues, per-label F1
- Result: none
- Decision: Rules stay.

## 3. Is a container sandbox enough?
- Status: Not started
- Method: tests proving no network and no host file access
- Result: none
- Decision: No code execution until then.
