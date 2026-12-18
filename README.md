# Termux NetCheck

A lightweight, zero-dependency network diagnostics CLI for Android Termux.

Check DNS resolution and HTTPS reachability for selected public endpoints,
then save the results as a structured JSON report.

## Features

- DNS resolution checks with approximate lookup latency.
- HTTPS reachability checks with HTTP status and response time.
- JSON reports for easier inspection and automation.
- Configurable request timeout from 1 to 30 seconds.
- Python standard library only; no third-party Python packages required.
- Designed for read-only network diagnostics.

## Requirements

- Android with Termux.
- Python 3.10 or newer.
- Internet access for live connectivity checks.

## Installation

Install Python if it is not already available:

    pkg install python

Clone the repository:

    git clone --branch v1.0.0 --depth 1 https://github.com/zan-MUZ/termux-netcheck.git
    cd termux-netcheck

## Usage

Run the standard connectivity check:

    python netcheck.py

Set a custom timeout:

    python netcheck.py --timeout 12

Print the complete JSON report to the terminal:

    python netcheck.py --json

The timeout must be between 1 and 30 seconds.

## Report

The tool writes its latest report to:

    reports/latest.json

The report includes the check timestamp, target URLs, DNS results,
HTTPS results, latency measurements, and an overall reachability summary.

Running the tool again replaces the previous report at that location.

## Targets

The current version checks these HTTPS endpoints:

- Cloudflare: `https://www.cloudflare.com/`
- Google: `https://www.google.com/generate_204`
- GitHub: `https://github.com/`

## Testing

Run the automated test suite:

    python -m unittest discover -s tests -v

The tests use mocks to simulate successful and failed DNS and HTTPS checks.
They do not replace a live connectivity test.

## Privacy and Security

- The tool performs DNS lookups and HTTPS requests to its configured targets.
- It does not read wallet files, collect passwords, or submit blockchain transactions.
- DNS results may contain local or public resolver addresses.
- Network requests may reveal normal connection metadata to the contacted services.

Review the source code before using the tool in environments with strict
network or privacy requirements.

## Limitations

- Latency is an approximate application-level measurement, not an ICMP ping.
- Results describe the configured endpoints at the time of the test.
- A failed endpoint does not necessarily mean the entire internet connection is down.
- The tool does not diagnose every possible cause of network problems.

## License

See [LICENSE](LICENSE) for the license terms.
