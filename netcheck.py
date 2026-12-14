#!/usr/bin/env python3
"""Termux NetCheck: DNS and HTTPS diagnostics."""

import argparse
import json
import socket
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

APP_DIR = Path(__file__).resolve().parent
REPORT_DIR = APP_DIR / "reports"

TARGETS = [
    ("Cloudflare", "https://www.cloudflare.com/"),
    ("Google", "https://www.google.com/generate_204"),
    ("GitHub", "https://github.com/"),
]


def check_dns(host):
    start = time.perf_counter()
    try:
        results = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        addresses = sorted({result[4][0] for result in results})
        return {
            "ok": True,
            "latency_ms": round((time.perf_counter() - start) * 1000, 2),
            "addresses": addresses[:5],
            "error": None,
        }
    except OSError as exc:
        return {
            "ok": False,
            "latency_ms": round((time.perf_counter() - start) * 1000, 2),
            "addresses": [],
            "error": str(exc),
        }


def check_https(url, timeout):
    request = Request(
        url,
        headers={"User-Agent": "Termux-NetCheck/1.0"},
    )
    start = time.perf_counter()

    try:
        with urlopen(request, timeout=timeout) as response:
            status = response.status
        ok = 200 <= status < 400
        error = None
    except HTTPError as exc:
        status = exc.code
        ok = True
        error = None
    except (URLError, TimeoutError, OSError) as exc:
        status = None
        ok = False
        error = str(exc)

    return {
        "ok": ok,
        "status": status,
        "latency_ms": round((time.perf_counter() - start) * 1000, 2),
        "error": error,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check DNS resolution and HTTPS connectivity."
    )
    parser.add_argument("--timeout", type=float, default=8)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not 1 <= args.timeout <= 30:
        parser.error("--timeout must be between 1 and 30 seconds")

    report = {
        "tool": "Termux NetCheck",
        "version": "1.0.0",
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "mode": "read-only diagnostics",
        "targets": [],
    }

    print("=== TERMUX NETCHECK v1.0.0 ===")
    print("DNS + HTTPS | Diagnostics only\n")

    for name, url in TARGETS:
        host = urlparse(url).hostname
        dns = check_dns(host)
        https = check_https(url, args.timeout)

        print(f"[{name}] {host}")
        if dns["ok"]:
            print(f"  DNS   : OK ({dns['latency_ms']} ms)")
        else:
            print(f"  DNS   : FAIL ({dns['error']})")

        if https["ok"]:
            print(f"  HTTPS : HTTP {https['status']} ({https['latency_ms']} ms)")
        else:
            print(f"  HTTPS : FAIL ({https['error']})")

        report["targets"].append({
            "name": name,
            "url": url,
            "dns": dns,
            "https": https,
        })

    report["summary"] = {
        "passed": sum(
            item["dns"]["ok"] and item["https"]["ok"]
            for item in report["targets"]
        ),
        "total": len(TARGETS),
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    output = REPORT_DIR / "latest.json"
    output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(
        f"\nRingkasan: {report['summary']['passed']}/"
        f"{report['summary']['total']} target terjangkau"
    )
    print(f"Laporan: {output}")

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
