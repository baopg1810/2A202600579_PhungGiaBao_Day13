from __future__ import annotations

from typing import Any

RECENT_ATTEMPTS = 10
NORMAL_COST_PER_REQUEST_USD = 0.0025

ALERT_RULES = (
    {
        "name": "high_latency_p95",
        "severity": "P2",
        "metric": "latency_p95",
        "threshold": 5000.0,
        "condition": "latency_p95_ms > 5000 for 30m",
        "runbook": "docs/alerts.md#1-high-latency-p95",
    },
    {
        "name": "high_error_rate",
        "severity": "P1",
        "metric": "error_rate_pct",
        "threshold": 5.0,
        "condition": "error_rate_pct > 5 for 5m",
        "runbook": "docs/alerts.md#2-high-error-rate",
    },
    {
        "name": "cost_budget_spike",
        "severity": "P2",
        "metric": "cost_ratio",
        "threshold": 2.0,
        "condition": "hourly_cost_usd > 2x_baseline for 15m",
        "runbook": "docs/alerts.md#3-cost-budget-spike",
    },
)


def evaluate_alerts(metrics: dict[str, Any]) -> dict[str, Any]:
    requests = metrics.get("history", {}).get("requests", [])
    errors = metrics.get("history", {}).get("errors", [])
    attempts = sorted(
        [dict(item, kind="request") for item in requests]
        + [dict(item, kind="error") for item in errors],
        key=lambda item: item.get("ts", ""),
    )[-RECENT_ATTEMPTS:]
    recent_requests = [item for item in attempts if item["kind"] == "request"]
    recent_errors = [item for item in attempts if item["kind"] == "error"]
    recent_latencies = [int(item["latency_ms"]) for item in recent_requests]
    recent_costs = [float(item["cost_usd"]) for item in recent_requests]
    recent_latency_p95 = _percentile(recent_latencies, 95)
    recent_error_rate = (len(recent_errors) / len(attempts)) * 100 if attempts else 0.0
    average_cost = sum(recent_costs) / len(recent_costs) if recent_costs else 0.0
    cost_ratio = average_cost / NORMAL_COST_PER_REQUEST_USD
    values = {
        "latency_p95": recent_latency_p95,
        "error_rate_pct": round(recent_error_rate, 2),
        "cost_ratio": round(cost_ratio, 2),
    }

    alerts = []
    for rule in ALERT_RULES:
        value = values[rule["metric"]]
        alerts.append(
            {
                **rule,
                "value": value,
                "status": "firing" if value > rule["threshold"] else "ok",
            }
        )

    return {
        "evaluation_mode": f"latest {RECENT_ATTEMPTS} attempts; production durations remain in conditions",
        "active_count": sum(alert["status"] == "firing" for alert in alerts),
        "alerts": alerts,
    }


def _percentile(values: list[int], p: int) -> float:
    if not values:
        return 0.0
    items = sorted(values)
    index = max(0, min(len(items) - 1, round((p / 100) * len(items) + 0.5) - 1))
    return float(items[index])
