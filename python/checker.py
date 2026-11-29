#!/usr/bin/env python3
"""
Advanced Uptime Checker
-----------------------
Pure-Python HTTP health checker with latency, status codes, and JSON output.
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.request
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional
import yaml


@dataclass
class CheckResult:
    name: str
    url: str
    online: bool
    status_code: Optional[int]
    latency_ms: Optional[float]
    error: Optional[str] = None


def load_targets(config_path: str) -> list[dict]:
    with open(config_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data.get("targets", [])


def check_url(name: str, url: str, timeout: float = 5.0) -> CheckResult:
    try:
        start = time.perf_counter()
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "UptimeMonitor/2.0 (+https://github.com/lakshyakurup/uptime-monitor)"},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            latency = round((time.perf_counter() - start) * 1000, 2)
            return CheckResult(
                name=name,
                url=url,
                online=True,
                status_code=resp.status,
                latency_ms=latency,
            )
    except Exception as exc:
        return CheckResult(
            name=name,
            url=url,
            online=False,
            status_code=None,
            latency_ms=None,
            error=str(exc),
        )


def run_checks(targets: list[dict], timeout: float = 5.0) -> List[CheckResult]:
    results: List[CheckResult] = []
    for t in targets:
        result = check_url(t["name"], t["url"], timeout=timeout)
        results.append(result)
        status = "ONLINE " if result.online else "OFFLINE"
        extra = f"{result.latency_ms}ms" if result.latency_ms is not None else result.error
        print(f"[{status}] {result.name:<15} {result.url} → {extra}")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Advanced Uptime Checker")
    parser.add_argument(
        "--config",
        default="config/targets.yaml",
        help="Path to YAML config",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Request timeout in seconds",
    )
    args = parser.parse_args()

    targets = load_targets(args.config)
    results = run_checks(targets, timeout=args.timeout)

    if args.json:
        print(json.dumps([asdict(r) for r in results], indent=2))


if __name__ == "__main__":
    main()
