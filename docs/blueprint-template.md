# Day 13 Observability Lab Report

> **Submission note:** All machine-readable tags are preserved. Evidence files are stored in `docs/evidences/`.

## 1. Team Metadata

| Field | Value |
|---|---|
| [GROUP_NAME] | 2A202600579 - Phùng Gia Bảo |
| [REPO_URL] | https://github.com/baopg1810/2A202600579_PhungGiaBao_Day13 |
| [MEMBERS] | Phùng Gia Bảo - Individual submission |

### Responsibilities

| Role | Member |
|---|---|
| Logging, Correlation ID, and PII | Phùng Gia Bảo |
| Tracing and Enrichment | Phùng Gia Bảo |
| SLOs and Alerts | Phùng Gia Bảo |
| Load Testing and Dashboard | Phùng Gia Bảo |
| Demo and Report | Phùng Gia Bảo |

---

## 2. Group Performance

| Metric | Result |
|---|---:|
| [VALIDATE_LOGS_FINAL_SCORE] | 100/100 |
| [TOTAL_TRACES_COUNT] | 100+ |
| [PII_LEAKS_FOUND] | 0 |

### Verification Summary

- Structured JSON logs include correlation IDs and request context.
- Email, phone number, CCCD, credit card, passport, and labeled address data are redacted.
- Langfuse traces include sanitized input/output previews, model, tokens, cost, user hash, and session ID.
- Dashboard contains all six required observability panels.
- Three alert scenarios can fire simultaneously.

---

## 3. Technical Evidence

### 3.1 Logging and Tracing

| Evidence | Location |
|---|---|
| [EVIDENCE_CORRELATION_ID_SCREENSHOT] | `docs/evidences/correlation_id_log.png` |
| Langfuse trace list with 10+ traces | `docs/evidences/Langfuse_traces.png` |
| [EVIDENCE_PII_REDACTION_SCREENSHOT] | `docs/evidences/REDACTED.png` |
| [EVIDENCE_TRACE_WATERFALL_SCREENSHOT] | `docs/evidences/trace_waterfall.png` |

**[TRACE_WATERFALL_EXPLANATION]:**
Trace `99ce80584b40ac916cfd9ba2f8a8dd58` contains a `run` generation span that
took approximately `0.15 seconds`. The span records model
`claude-sonnet-4-5`, session `s09`, environment `dev`, `37` input tokens,
`146` output tokens, and cost `$0.002301`. The query preview proves that
credit-card data was sanitized to `[REDACTED_CREDIT_CARD]` before being sent
to Langfuse.

### 3.2 Dashboard and SLOs

**[DASHBOARD_6_PANELS_SCREENSHOT]:** `docs/evidences/dashboard_firing.png`

The dashboard includes:

1. Latency P50/P95/P99
2. Traffic and request rate
3. Error rate and error breakdown
4. Cost over time
5. Input/output token usage
6. Quality proxy

**[SLO_TABLE]:**

| SLI | Target | Window | Healthy Current Value | Incident Evidence |
|---|---:|---|---:|---:|
| Latency P95 | < 3000 ms | 28d | 150 ms | 5251 ms |
| Error Rate | < 2% | 28d | 0% | 50% |
| Cost Budget | < $2.5/day | 1d | $0.0225 | $0.1878 |
| Quality Score | >= 0.75 | 28d | 0.88 | 0.88 |

### 3.3 Alerts and Runbook

| Alert | Severity | Trigger | Runbook |
|---|---|---|---|
| High latency P95 | P2 | `latency_p95_ms > 5000 for 30m` | [High latency runbook](alerts.md#1-high-latency-p95) |
| High error rate | P1 | `error_rate_pct > 5 for 5m` | [High error-rate runbook](alerts.md#2-high-error-rate) |
| Cost budget spike | P2 | `hourly_cost_usd > 2x_baseline for 15m` | [Cost-spike runbook](alerts.md#3-cost-budget-spike) |

- [ALERT_RULES_SCREENSHOT]: `docs/evidences/alert_rules.png`
- [SAMPLE_RUNBOOK_LINK]: `docs/alerts.md#1-high-latency-p95`

---

## 4. Incident Response

| Field | Details |
|---|---|
| [SCENARIO_NAME] | Combined `rag_slow` + `tool_fail` + `cost_spike` |
| [SYMPTOMS_OBSERVED] | P95 latency increased to 5251 ms, error rate increased to 50%, output tokens increased to 12,384, and total cost increased to $0.1878. |
| [ROOT_CAUSE_PROVED_BY] | `docs/evidences/dashboard_firing.png`, Langfuse traces, and structured `request_failed` logs with `RuntimeError`. |
| [FIX_ACTION] | Disable all incidents using `python scripts/inject_incident.py --scenario all --disable`. |
| [PREVENTIVE_MEASURE] | Monitor latency/error/cost alerts, limit output tokens, use fallback retrieval, and add downstream-tool retry or circuit-breaker behavior. |

### Debugging Flow

```text
Metrics identify the symptoms
  -> Traces isolate slow and expensive requests
  -> Logs explain the RuntimeError and request context
  -> Incident toggles confirm the root cause
```

---

## 5. Individual Contributions and Evidence

### [MEMBER_A_NAME]: Phùng Gia Bảo

**[TASKS_COMPLETED]:**

- Implemented correlation-ID middleware and response timing headers.
- Added structured logging enrichment and recursive PII redaction.
- Integrated Langfuse tracing using the Langfuse 3.x SDK.
- Added in-memory metrics history and a responsive six-panel dashboard.
- Implemented three alert rules and combined incident testing.
- Added PII, metrics, and alert unit tests.
- Collected tracing and dashboard evidence.

**[EVIDENCE_LINK]:** https://github.com/PhungGiaBao/2A202600579_PhungGiaBao_Day13/commits/main

---

## 6. Bonus Items

| Bonus Tag | Result |
|---|---|
| [BONUS_COST_OPTIMIZATION] | Compared normal and cost-spike token usage using dashboard metrics and Langfuse traces. |
| [BONUS_AUDIT_LOGS] | Not implemented. |
| [BONUS_CUSTOM_METRIC] | Implemented quality score, token usage, cost ratio, recent-attempt alert evaluation, and combined incident testing. |

---

## 7. Final Submission Checklist

- [x] Structured logs with correlation IDs
- [x] PII redaction
- [x] 100+ Langfuse traces
- [x] Six-panel dashboard
- [x] Three alert rules and runbooks
- [x] Combined incident demonstration
- [x] Unit tests passing
- [x] Capture `docs/evidences/correlation_id_log.png`
- [x] Create final Git commits and push repository
