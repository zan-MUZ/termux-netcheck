# Termux NetCheck

A lightweight network diagnostics CLI for Android Termux.

## Requirements
- Termux
- Python 3.10+
- Internet connection for live checks

## Run
    python netcheck.py
    python netcheck.py --timeout 12
    python netcheck.py --json

## Features
- DNS resolution checks
- HTTPS reachability and response latency
- JSON report at reports/latest.json
- Python standard library only

## Privacy
This tool contacts only the three HTTPS endpoints listed in netcheck.py.
It does not read wallet files, collect passwords, or send blockchain
transactions. DNS results may include local or public resolver results.

## Limitations
Latency is approximate application-level response time, not ICMP ping.
A failed endpoint does not necessarily mean the whole internet is down.
