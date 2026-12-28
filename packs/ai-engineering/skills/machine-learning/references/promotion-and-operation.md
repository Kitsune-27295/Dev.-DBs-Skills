# Promotion, serving, operation

## Choosing the metric

Precision when a wrong positive costs most, recall when a miss does, ranking metrics when order matters, calibration when the probability itself is used. Set the threshold from costs on validation data. Report variance or an interval when runs are noisy.

## Gate that fails closed

```python
import math

def promotion_failures(metrics: dict[str, float], gates: dict[str, tuple[str, float]]) -> list[str]:
    failures = []
    for name, (direction, limit) in gates.items():
        value = metrics.get(name)
        if value is None or not math.isfinite(value):
            failures.append(f"{name}: missing or not finite")
        elif (value < limit) if direction == "min" else (value > limit):
            failures.append(f"{name}: {value} breaks {direction} {limit}")
    return failures
```

Include slice metrics for important groups; an average can rise while a group gets worse.

## Artifact and serving

Carry version, preprocessing, config, data reference and dependency pins with the model. Validate inputs (type, range, staleness) and define behaviour for empty batches and missing features. Make batch jobs idempotent. Log model version and join keys without personal data. Prefer a format that cannot execute code on load.

## Monitoring

Service: errors, timeouts, latency percentiles, queue depth. Data: null rate, range and category drift, freshness. Predictions: score distribution. Outcomes: delayed quality once labels arrive, and whether labels are arriving at all. Each alert has an owner and an action; each important past mistake becomes a regression case.

## Keeping the trail

Per iteration record the change, why, metric and slice movement, decision, and next falsifiable experiment.
