# METRICS_TRACKER

Optional. Use it when the plan has measured targets (§13.7: quality, cost, latency, licence, consent).
One row per metric. `Result` is `NOT_RUN`, `PASS` or `FAIL`. A `PASS` needs the dataset hash,
measured value and commit, or `validate_plan.py` warns. Write `n/a: <reason>` if there is no dataset.

| Metric | Target | Dataset hash | Value | Commit | Gate phase | Result |
|---|---|---|---|---|---|---|
| | | | | | | NOT_RUN |
