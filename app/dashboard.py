from __future__ import annotations


def dashboard_html() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Agent Observability Dashboard</title>
  <style>
    :root {
      color-scheme: dark;
      --bg: #07111f;
      --panel: rgba(17, 31, 49, .88);
      --panel-2: #101d2e;
      --line: rgba(148, 163, 184, .16);
      --text: #eef6ff;
      --muted: #8da1b8;
      --cyan: #37d4ff;
      --violet: #9b8cff;
      --green: #43e6a2;
      --amber: #ffca67;
      --red: #ff6b81;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      color: var(--text);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif;
      background:
        radial-gradient(circle at 10% 0%, rgba(55, 212, 255, .12), transparent 28%),
        radial-gradient(circle at 92% 12%, rgba(155, 140, 255, .14), transparent 30%),
        var(--bg);
    }
    .shell { width: min(1480px, calc(100% - 40px)); margin: 0 auto; padding: 32px 0 44px; }
    header { display: flex; align-items: flex-end; justify-content: space-between; gap: 24px; margin-bottom: 24px; }
    .eyebrow { color: var(--cyan); font-size: 12px; font-weight: 800; letter-spacing: .16em; text-transform: uppercase; }
    h1 { margin: 7px 0 6px; font-size: clamp(28px, 4vw, 44px); line-height: 1; letter-spacing: -.04em; }
    .subtitle { color: var(--muted); font-size: 14px; }
    .controls { display: flex; align-items: center; flex-wrap: wrap; justify-content: flex-end; gap: 9px; }
    .pill { padding: 8px 11px; border: 1px solid var(--line); border-radius: 999px; color: var(--muted); background: rgba(255,255,255,.025); font-size: 12px; }
    .live { color: var(--green); }
    .live::before { content: ""; display: inline-block; width: 7px; height: 7px; margin-right: 7px; border-radius: 50%; background: currentColor; box-shadow: 0 0 12px currentColor; }
    .grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 16px; }
    .card {
      grid-column: span 4;
      min-height: 285px;
      padding: 20px;
      overflow: hidden;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: linear-gradient(145deg, rgba(20, 36, 56, .94), rgba(11, 23, 38, .88));
      box-shadow: 0 20px 60px rgba(0,0,0,.2);
    }
    .card-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; margin-bottom: 18px; }
    h2 { margin: 0 0 4px; font-size: 15px; letter-spacing: -.01em; }
    .desc, .label, .axis, .empty { color: var(--muted); font-size: 11px; }
    .status { padding: 5px 8px; border-radius: 7px; font-size: 10px; font-weight: 800; letter-spacing: .05em; text-transform: uppercase; }
    .status.ok { color: var(--green); background: rgba(67,230,162,.1); }
    .status.bad { color: var(--red); background: rgba(255,107,129,.1); }
    .metric { margin: 6px 0 2px; font-size: 35px; font-weight: 800; letter-spacing: -.05em; }
    .unit { margin-left: 4px; color: var(--muted); font-size: 12px; font-weight: 600; letter-spacing: 0; }
    .chart { position: relative; height: 150px; margin-top: 12px; }
    svg { width: 100%; height: 100%; overflow: visible; }
    .gridline { stroke: rgba(148,163,184,.12); stroke-width: 1; }
    .threshold { stroke: var(--amber); stroke-width: 1.5; stroke-dasharray: 5 5; }
    .bars { display: grid; gap: 13px; margin-top: 18px; }
    .bar-row { display: grid; grid-template-columns: 42px 1fr 60px; align-items: center; gap: 10px; font-size: 11px; color: var(--muted); }
    .track { height: 9px; overflow: hidden; border-radius: 99px; background: rgba(255,255,255,.06); }
    .fill { height: 100%; min-width: 2px; border-radius: inherit; background: linear-gradient(90deg, var(--cyan), var(--violet)); }
    .split { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 16px; }
    .mini { padding: 14px; border: 1px solid var(--line); border-radius: 12px; background: rgba(255,255,255,.025); }
    .mini strong { display: block; margin-top: 5px; font-size: 19px; }
    .donut { width: 130px; height: 130px; margin: 14px auto 7px; border-radius: 50%; display: grid; place-items: center; background: conic-gradient(var(--green) 0deg, rgba(255,255,255,.07) 0deg); }
    .donut::after { content: ""; width: 94px; height: 94px; border-radius: 50%; background: var(--panel-2); }
    .donut-value { position: absolute; z-index: 1; font-size: 22px; font-weight: 800; }
    .legend { display: flex; justify-content: center; gap: 15px; color: var(--muted); font-size: 10px; }
    .dot { display: inline-block; width: 7px; height: 7px; margin-right: 5px; border-radius: 50%; background: var(--cyan); }
    .footer { display: flex; justify-content: space-between; margin-top: 18px; color: var(--muted); font-size: 11px; }
    @media (max-width: 1050px) { .card { grid-column: span 6; } }
    @media (max-width: 720px) { .shell { width: min(100% - 24px, 1480px); padding-top: 20px; } header { align-items: flex-start; flex-direction: column; } .controls { justify-content: flex-start; } .card { grid-column: span 12; } }
  </style>
</head>
<body>
  <main class="shell">
    <header>
      <div>
        <div class="eyebrow">Day 13 / Observability Lab</div>
        <h1>Agent Operations</h1>
        <div class="subtitle">Live health, performance, spend, and answer-quality signals.</div>
      </div>
      <div class="controls">
        <span class="pill">Time range: 1 hour</span>
        <span class="pill">Refresh: 20 seconds</span>
        <span class="pill live">Live</span>
      </div>
    </header>
    <section class="grid">
      <article class="card">
        <div class="card-head"><div><h2>Latency percentiles</h2><div class="desc">Tail latency against 3,000 ms SLO</div></div><span id="latency-status" class="status ok">Within SLO</span></div>
        <div id="latency-bars" class="bars"></div>
      </article>
      <article class="card">
        <div class="card-head"><div><h2>Traffic</h2><div class="desc">Successful requests in current process</div></div><span class="status ok">Requests</span></div>
        <div class="metric"><span id="traffic">0</span><span class="unit">requests</span></div>
        <div id="traffic-chart" class="chart"></div>
        <div class="footer"><span>Last hour</span><span id="traffic-rate">0 req/min</span></div>
      </article>
      <article class="card">
        <div class="card-head"><div><h2>Error rate</h2><div class="desc">Failed attempts against 2% SLO</div></div><span id="error-status" class="status ok">Healthy</span></div>
        <div class="metric"><span id="error-rate">0.00</span><span class="unit">%</span></div>
        <div id="error-breakdown" class="bars"></div>
        <div class="footer"><span>Error breakdown</span><span id="error-total">0 errors</span></div>
      </article>
      <article class="card">
        <div class="card-head"><div><h2>Cost over time</h2><div class="desc">Current spend versus normal baseline</div></div><span id="cost-status" class="status ok">Normal cost</span></div>
        <div class="metric">$<span id="cost">0.0000</span><span class="unit">total</span></div>
        <div id="cost-chart" class="chart"></div>
        <div class="footer"><span id="cost-ratio">0.00x baseline</span><span id="avg-cost">$0.0000 avg/request</span></div>
      </article>
      <article class="card">
        <div class="card-head"><div><h2>Token usage</h2><div class="desc">Input versus generated output tokens</div></div><span class="status ok">Tokens</span></div>
        <div class="split"><div class="mini"><span class="label">Input</span><strong id="tokens-in">0</strong></div><div class="mini"><span class="label">Output</span><strong id="tokens-out">0</strong></div></div>
        <div id="token-bars" class="bars"></div>
      </article>
      <article class="card">
        <div class="card-head"><div><h2>Quality proxy</h2><div class="desc">Heuristic score against 0.75 target</div></div><span id="quality-status" class="status ok">Target met</span></div>
        <div style="position:relative"><div id="quality-donut" class="donut"></div><div id="quality-value" class="donut-value" style="inset:66px 0 auto;text-align:center">0.00</div></div>
        <div class="legend"><span><i class="dot" style="background:var(--green)"></i>Current score</span><span><i class="dot" style="background:var(--amber)"></i>Target 0.75</span></div>
      </article>
    </section>
    <div class="footer"><span id="updated">Waiting for metrics...</span><span>SLO window: 28 days · Dashboard view: 1 hour</span></div>
  </main>
  <script>
    const colors = { cyan: "#37d4ff", violet: "#9b8cff", green: "#43e6a2", amber: "#ffca67", red: "#ff6b81" };
    const fmt = n => new Intl.NumberFormat("en-US").format(n || 0);
    const status = (id, ok, good, bad) => { const el = document.getElementById(id); el.textContent = ok ? good : bad; el.className = "status " + (ok ? "ok" : "bad"); };
    function sparkline(id, values, color, threshold = null) {
      const el = document.getElementById(id), w = 500, h = 150, pad = 8;
      const all = threshold === null ? values : values.concat([threshold]);
      const max = Math.max(...all, 1), min = Math.min(...all, 0), range = max - min || 1;
      const pts = (values.length ? values : [0]).map((v, i, a) => `${pad + (i * (w - pad * 2) / Math.max(a.length - 1, 1))},${h - pad - ((v - min) / range) * (h - pad * 2)}`).join(" ");
      const line = threshold === null ? "" : `<line class="threshold" x1="${pad}" y1="${h-pad-((threshold-min)/range)*(h-pad*2)}" x2="${w-pad}" y2="${h-pad-((threshold-min)/range)*(h-pad*2)}"/>`;
      el.innerHTML = `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><line class="gridline" x1="0" y1="35" x2="${w}" y2="35"/><line class="gridline" x1="0" y1="75" x2="${w}" y2="75"/><line class="gridline" x1="0" y1="115" x2="${w}" y2="115"/>${line}<polyline fill="none" stroke="${color}" stroke-width="3" points="${pts}"/><polyline fill="url(#fade)" stroke="none" opacity=".11" points="${pad},${h-pad} ${pts} ${w-pad},${h-pad}"/><defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${color}"/><stop offset="1" stop-color="${color}" stop-opacity="0"/></linearGradient></defs></svg>`;
    }
    function bars(id, rows, max) {
      document.getElementById(id).innerHTML = rows.map(r => `<div class="bar-row"><span>${r[0]}</span><div class="track"><div class="fill" style="width:${Math.min(100,(r[1]/Math.max(max,1))*100)}%;background:${r[3] || ""}"></div></div><strong style="color:var(--text);text-align:right">${r[2]}</strong></div>`).join("");
    }
    async function refresh() {
      try {
        const [m, alertData] = await Promise.all([
          fetch("/metrics", {cache:"no-store"}).then(r => r.json()),
          fetch("/alerts", {cache:"no-store"}).then(r => r.json())
        ]);
        const alertMap = Object.fromEntries(alertData.alerts.map(alert => [alert.name, alert]));
        const req = m.history.requests || [], errors = m.history.errors || [];
        document.getElementById("traffic").textContent = fmt(m.traffic);
        document.getElementById("traffic-rate").textContent = `${(req.length / 60).toFixed(2)} req/min`;
        sparkline("traffic-chart", req.map((_, i) => i + 1), colors.cyan);
        bars("latency-bars", [["P50",m.latency_p50,`${m.latency_p50.toFixed(0)} ms`],["P95",m.latency_p95,`${m.latency_p95.toFixed(0)} ms`],["P99",m.latency_p99,`${m.latency_p99.toFixed(0)} ms`]], 3000);
        status("latency-status", alertMap.high_latency_p95.status !== "firing", "Within SLO", "Alert firing");
        document.getElementById("error-rate").textContent = m.error_rate_pct.toFixed(2);
        document.getElementById("error-total").textContent = `${m.error_total} errors`;
        const breakdown = Object.entries(m.error_breakdown);
        document.getElementById("error-breakdown").innerHTML = breakdown.length ? "" : '<div class="empty">No errors recorded. Clean run.</div>';
        if (breakdown.length) bars("error-breakdown", breakdown.map(([k,v]) => [k,v,fmt(v),"linear-gradient(90deg,var(--red),var(--amber))"]), Math.max(...breakdown.map(x=>x[1])));
        status("error-status", alertMap.high_error_rate.status !== "firing", "Healthy", "Alert firing");
        document.getElementById("cost").textContent = m.total_cost_usd.toFixed(4);
        document.getElementById("avg-cost").textContent = `$${m.avg_cost_usd.toFixed(4)} avg/request`;
        let sum = 0; sparkline("cost-chart", req.map(x => sum += x.cost_usd), colors.violet, 2.5);
        document.getElementById("cost-ratio").textContent = `${alertMap.cost_budget_spike.value.toFixed(2)}x baseline`;
        status("cost-status", alertMap.cost_budget_spike.status !== "firing", "Normal cost", "Alert firing");
        document.getElementById("tokens-in").textContent = fmt(m.tokens_in_total);
        document.getElementById("tokens-out").textContent = fmt(m.tokens_out_total);
        bars("token-bars", [["Input",m.tokens_in_total,fmt(m.tokens_in_total)],["Output",m.tokens_out_total,fmt(m.tokens_out_total)]], Math.max(m.tokens_in_total,m.tokens_out_total));
        document.getElementById("quality-value").textContent = m.quality_avg.toFixed(2);
        document.getElementById("quality-donut").style.background = `conic-gradient(var(--green) ${m.quality_avg*360}deg, rgba(255,255,255,.07) 0deg)`;
        status("quality-status", m.quality_avg >= .75, "Target met", "Below target");
        document.getElementById("updated").textContent = `Updated ${new Date().toLocaleTimeString()}`;
      } catch (e) { document.getElementById("updated").textContent = "Metrics unavailable"; }
    }
    refresh(); setInterval(refresh, 20000);
  </script>
</body>
</html>"""
