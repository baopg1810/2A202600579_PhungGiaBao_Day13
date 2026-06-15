from app.alerts import evaluate_alerts


def metrics(
    latency_p95: float = 100,
    errors: int = 0,
    costs: list[float] | None = None,
) -> dict:
    costs = costs or [0.002, 0.002]
    return {
        "latency_p95": latency_p95,
        "error_rate_pct": 0,
        "total_cost_usd": sum(costs),
        "history": {
            "requests": [
                {"ts": f"2026-01-01T00:00:{index:02d}+00:00", "latency_ms": latency_p95, "cost_usd": cost}
                for index, cost in enumerate(costs)
            ],
            "errors": [
                {"ts": f"2026-01-01T00:01:{index:02d}+00:00", "error_type": "RuntimeError"}
                for index in range(errors)
            ],
        },
    }


def test_alerts_are_ok_for_healthy_metrics() -> None:
    result = evaluate_alerts(metrics())

    assert result["active_count"] == 0


def test_each_alert_can_fire() -> None:
    result = evaluate_alerts(metrics(latency_p95=5100, errors=1, costs=[0.008] * 9))

    assert result["active_count"] == 3
    assert {alert["name"] for alert in result["alerts"] if alert["status"] == "firing"} == {
        "high_latency_p95",
        "high_error_rate",
        "cost_budget_spike",
    }
