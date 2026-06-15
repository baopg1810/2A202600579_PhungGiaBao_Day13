from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta, timezone
from statistics import mean
from threading import Lock

REQUEST_LATENCIES: list[int] = []
REQUEST_COSTS: list[float] = []
REQUEST_TOKENS_IN: list[int] = []
REQUEST_TOKENS_OUT: list[int] = []
ERRORS: Counter[str] = Counter()
TRAFFIC: int = 0
QUALITY_SCORES: list[float] = []
REQUEST_HISTORY: list[dict] = []
ERROR_HISTORY: list[dict] = []
METRICS_LOCK = Lock()


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _trim_history(now: datetime) -> None:
    cutoff = now - timedelta(hours=1)
    REQUEST_HISTORY[:] = [
        item for item in REQUEST_HISTORY if datetime.fromisoformat(item["ts"]) >= cutoff
    ]
    ERROR_HISTORY[:] = [
        item for item in ERROR_HISTORY if datetime.fromisoformat(item["ts"]) >= cutoff
    ]


def record_request(latency_ms: int, cost_usd: float, tokens_in: int, tokens_out: int, quality_score: float) -> None:
    global TRAFFIC
    now = _now()
    with METRICS_LOCK:
        TRAFFIC += 1
        REQUEST_LATENCIES.append(latency_ms)
        REQUEST_COSTS.append(cost_usd)
        REQUEST_TOKENS_IN.append(tokens_in)
        REQUEST_TOKENS_OUT.append(tokens_out)
        QUALITY_SCORES.append(quality_score)
        REQUEST_HISTORY.append(
            {
                "ts": now.isoformat(),
                "latency_ms": latency_ms,
                "cost_usd": cost_usd,
                "tokens_in": tokens_in,
                "tokens_out": tokens_out,
                "quality_score": quality_score,
            }
        )
        _trim_history(now)



def record_error(error_type: str) -> None:
    now = _now()
    with METRICS_LOCK:
        ERRORS[error_type] += 1
        ERROR_HISTORY.append({"ts": now.isoformat(), "error_type": error_type})
        _trim_history(now)


def reset() -> None:
    global TRAFFIC
    with METRICS_LOCK:
        REQUEST_LATENCIES.clear()
        REQUEST_COSTS.clear()
        REQUEST_TOKENS_IN.clear()
        REQUEST_TOKENS_OUT.clear()
        ERRORS.clear()
        QUALITY_SCORES.clear()
        REQUEST_HISTORY.clear()
        ERROR_HISTORY.clear()
        TRAFFIC = 0



def percentile(values: list[int], p: int) -> float:
    if not values:
        return 0.0
    items = sorted(values)
    idx = max(0, min(len(items) - 1, round((p / 100) * len(items) + 0.5) - 1))
    return float(items[idx])



def snapshot() -> dict:
    now = _now()
    with METRICS_LOCK:
        _trim_history(now)
        error_total = sum(ERRORS.values())
        total_attempts = TRAFFIC + error_total
        return {
            "traffic": TRAFFIC,
            "latency_p50": percentile(REQUEST_LATENCIES, 50),
            "latency_p95": percentile(REQUEST_LATENCIES, 95),
            "latency_p99": percentile(REQUEST_LATENCIES, 99),
            "avg_cost_usd": round(mean(REQUEST_COSTS), 4) if REQUEST_COSTS else 0.0,
            "total_cost_usd": round(sum(REQUEST_COSTS), 4),
            "tokens_in_total": sum(REQUEST_TOKENS_IN),
            "tokens_out_total": sum(REQUEST_TOKENS_OUT),
            "error_total": error_total,
            "error_rate_pct": round((error_total / total_attempts) * 100, 2)
            if total_attempts
            else 0.0,
            "error_breakdown": dict(ERRORS),
            "quality_avg": round(mean(QUALITY_SCORES), 4) if QUALITY_SCORES else 0.0,
            "history": {
                "window": "1h",
                "requests": list(REQUEST_HISTORY),
                "errors": list(ERROR_HISTORY),
            },
        }
