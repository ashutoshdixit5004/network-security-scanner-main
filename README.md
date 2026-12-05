# Network Security Scanner (`netscanner`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

A fast, modular Python CLI tool for scanning network targets, identifying active services, detecting known vulnerabilities, assessing security risks, and generating detailed HTML and structured reports.

---

## Features

- **Port & Service Discovery:** Scans target hosts/subnets and fingerprints running network services (`scanner.py`, `services.py`).
- **Vulnerability & Risk Assessment:** Evaluates discovered services against known vulnerabilities and assigns actionable risk scores (`vulns.py`, `risks.py`).
- **Baseline Drift Detection:** Compares current scan results against a saved baseline to flag newly opened ports or unexpected service changes (`baseline.py`).
- **Rich Reporting:** Exports clean, standalone HTML audit reports alongside terminal and structured outputs (`report.py`, `report_html.py`).
- **Container & CI/CD Ready:** Includes a `Dockerfile` for isolated execution and GitHub Actions workflow examples for scheduled scans.

---

## Project Structure

```text
network-security-scanner-main/
├── .github/
│   └── workflows/
│       └── tests.yml
├── netscanner/
│   ├── __init__.py       # Package metadata
│   ├── __main__.py       # CLI entry point
│   ├── cli.py            # Command-line argument parsing & execution
│   ├── scanner.py        # Core network & port scanning engine
│   ├── services.py       # Service banner & protocol detection
│   ├── vulns.py          # Vulnerability lookup & matching
│   ├── risks.py          # Risk scoring & severity classification
│   ├── baseline.py       # Baseline saving & drift comparison
│   ├── report.py         # Core report generator
│   └── report_html.py    # Interactive HTML report builder
├── tests/
│   ├── test_netscanner.py
│   └── test_features.py
├── examples/
│   └── scheduled-scan.yml
├── docs/
│   ├── demo.gif
│   └── example-report.html
├── CHANGELOG.md
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE
├── pyproject.toml
├── README.md
└── SECURITY.md


Installation

1. Local Setup (Python)

Clone the repository and install the package in editable mode:

git clone https://github.com/ashutoshdixit5004/network-security-scanner-main.git
cd network-security-scanner-main
pip install -e .


2. Docker Setup

Build and run the scanner inside a container:

docker build -t netscanner .
docker run --rm netscanner --help


Usage

Run a basic scan against a target IP or hostname:

python -m netscanner <target-ip-or-domain>


Common Workflows

Generate an HTML Report:

python -m netscanner 192.168.1.1 --output report.html


Save a Baseline & Compare Future Scans:

# Save initial baseline
python -m netscanner 192.168.1.0/24 --save-baseline baseline.json

# Compare subsequent scan against baseline
python -m netscanner 192.168.1.0/24 --baseline baseline.json


(See docs/example-report.html for a sample audit output and examples/scheduled-scan.yml for automated CI/CD scheduling.)

Running Tests

Execute the test suite using pytest:

pytest


Security & Responsible Use

Disclaimer: Only run this tool against networks and systems you own or have explicit written authorization to test. Unauthorized scanning may violate local laws and network policies.

To report a security issue in this tool, please see SECURITY.md or contact Ashutosh Dixit at dixitashutosh5004@gmail.com.

Contributing

Contributions, bug reports, and feature requests are welcome. Please review CONTRIBUTING.md before submitting a pull request.

License

This project is licensed under the MIT License — see the LICENSE file for details.
Copyright (c) 2026 Ashutosh Dixit
