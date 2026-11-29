<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a0a,100:ff2a2a&height=180&section=header&text=Uptime%20Monitor&fontSize=50&animation=fadeIn&fontColor=ffffff" alt="header" />

# Uptime Monitor Automation Toolkit

**Lightweight Python toolkit** for HTTP uptime checks, notification summaries, and smart file organization.  
Zero external dependencies · CLI-first · GitHub Actions ready.

[![Python](https://img.shields.io/badge/Python-3.10+-ff2a2a?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-ff2a2a?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-ff2a2a?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/main.yml)
[![Deps](https://img.shields.io/badge/Dependencies-None-2ecc71?style=for-the-badge)](requirements.txt)

</div>

---

## Live Status Preview

<div align="center">
  <img src="./assets/status.svg" alt="Uptime status card" width="100%" />
</div>

<br/>

<div align="center">
  <img src="./assets/latency.svg" alt="Latency visualization" width="100%" />
</div>

---

## Pipeline Overview

<div align="center">
  <img src="./assets/pipeline.svg" alt="Toolkit pipeline" width="100%" />
</div>

| Stage | Script | What it does |
|:------|:-------|:-------------|
| **1. Check** | `uptime_checker.py` | Hits every URL in `targets.txt`, reports ONLINE/OFFLINE + latency |
| **2. Notify** | `notification_summary.py` | Writes a clean status summary to a text file |
| **3. Organize** | `organize_files.py` | Sorts files into type-based folders (safe, no overwrites) |
| **Runner** | `run_toolkit.py` | Orchestrates the full flow into a workspace directory |

---

## Features

- **Pure stdlib** — no `pip install` required for core functionality
- **Configurable targets** — just edit `targets.txt` (one URL per line)
- **Timeout-safe** — 5s timeout + spoofed User-Agent
- **Dry-run mode** on the file organizer
- **GitHub Actions** workflow already included
- **Safe file moves** — never overwrites existing files (adds numeric suffix)

---

## Quick Start

```bash
# Clone
git clone https://github.com/lakshyakurup/uptime-monitor.git
cd uptime-monitor

# (Optional) virtualenv
python3 -m venv .venv
source .venv/bin/activate

# No dependencies needed, but you can still run:
pip install -r requirements.txt
```

### Run a quick uptime check

```bash
python3 scripts/uptime_checker.py
```

Example output:
```text
--- Running Uptime Monitor Checks ---
[ONLINE] https://github.com - Status: 200 - Response Time: 142.3ms
[ONLINE] https://google.com - Status: 200 - Response Time: 89.1ms
[ONLINE] https://httpbin.org/status/200 - Status: 200 - Response Time: 210.7ms
```

### Full toolkit run

```bash
python3 scripts/run_toolkit.py --targets targets.txt --workdir ./workspace
```

### File organizer (standalone)

```bash
# Preview
python3 scripts/organize_files.py ./sample_files --dry-run

# Actually move
python3 scripts/organize_files.py ./sample_files --destination ./organized
```

### Notification summary

```bash
python3 scripts/notification_summary.py \
  --output ./output/summary.txt \
  --title "Daily Check" \
  --message "All systems nominal" \
  --status OK
```

---

## Project Structure

```text
uptime-monitor/
├── .github/workflows/main.yml   # CI – runs uptime checker on push/PR
├── assets/                      # Animated status & latency SVGs
├── scripts/
│   ├── uptime_checker.py        # Core HTTP health checker
│   ├── notification_summary.py  # Writes status summary
│   ├── organize_files.py        # Type-based file sorter
│   └── run_toolkit.py           # Full pipeline orchestrator
├── sample_files/                # Demo files for the organizer
├── output/                      # Generated summaries
├── targets.txt                  # URLs to monitor (one per line)
├── requirements.txt             # Empty on purpose (stdlib only)
└── README.md
```

---

## Configuration

Edit `targets.txt`:

```text
https://github.com
https://google.com
https://httpbin.org/status/200
https://your-service.com/health
```

The checker reads this file on every run.

---

## GitHub Actions

A workflow is already set up:

- Triggers on every push / PR to `main`
- Sets up Python 3.10
- Runs `python scripts/uptime_checker.py`

You can extend it later to post results as a PR comment or Slack notification.

---

## License

MIT © [Lakshya Kurup](https://github.com/lakshyakurup)

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a0a,100:ff2a2a&height=100&section=footer&animation=twinkling" width="100%" alt="footer" />

**Built for reliability · Zero bloat · Fully transparent**

</div>
