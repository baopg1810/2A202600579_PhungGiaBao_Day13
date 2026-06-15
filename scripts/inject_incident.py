from __future__ import annotations

import argparse

import httpx

BASE_URL = "http://127.0.0.1:8000"
SCENARIOS = ["rag_slow", "tool_fail", "cost_spike"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", required=True, choices=[*SCENARIOS, "all"])
    parser.add_argument("--disable", action="store_true")
    args = parser.parse_args()

    if not args.disable:
        reset = httpx.post(f"{BASE_URL}/metrics/reset", timeout=10.0)
        reset.raise_for_status()

    scenarios = SCENARIOS if args.scenario == "all" else [args.scenario]
    action = "disable" if args.disable else "enable"
    for scenario in scenarios:
        r = httpx.post(f"{BASE_URL}/incidents/{scenario}/{action}", timeout=10.0)
        r.raise_for_status()
    print(r.status_code, r.json())


if __name__ == "__main__":
    main()
