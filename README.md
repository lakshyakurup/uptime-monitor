<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a0a,100:ff2a2a&height=180&section=header&text=Uptime%20Monitor&fontSize=48&animation=fadeIn&fontColor=ffffff" alt="header" />

# Uptime Monitor v2

**Production-grade, multi-language uptime monitoring toolkit**

Python · TypeScript · HTML/CSS/JS · Shell · Docker

[![Python](https://img.shields.io/badge/Python-3.12-ff2a2a?style=for-the-badge&logo=python&logoColor=white)](python/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](ts/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](Dockerfile)
[![License](https://img.shields.io/badge/License-MIT-ff2a2a?style=for-the-badge)](LICENSE)

</div>

---

## Live Status

<div align="center">
  <img src="./assets/status.svg" alt="Status" width="100%" />
</div>

<br/>

<div align="center">
  <img src="./assets/latency.svg" alt="Latency" width="100%" />
</div>

<br/>

<div align="center">
  <img src="./assets/pipeline.svg" alt="Pipeline" width="100%" />
</div>

---

## What’s Inside

| Layer | Language | Purpose |
|:------|:---------|:--------|
| **Core Checker** | Python | High-performance HTTP health checks + JSON API |
| **Modern Checker** | TypeScript | Async/await version with the same config |
| **Dashboard** | HTML + CSS + JS | Beautiful real-time status UI |
| **Ops Scripts** | Shell | Install, check, serve helpers |
| **Containers** | Docker | One-command deployment |

---

## Quick Start

### 1. Install

```bash
git clone https://github.com/lakshyakurup/uptime-monitor.git
cd uptime-monitor
chmod +x scripts/*.sh
./scripts/install.sh
```

### 2. Run checks

```bash
# Python
python3 python/checker.py

# TypeScript
cd ts && npx ts-node src/checker.ts

# Or use the helper
./scripts/check.sh
```

### 3. Launch the dashboard

```bash
./scripts/serve.sh
# → http://localhost:8080
# → http://localhost:8080/api/status  (JSON)
```

### 4. Docker

```bash
docker compose up --build -d
# Dashboard available at http://localhost:8080
```

---

## Configuration

Edit `config/targets.yaml`:

```yaml
check_interval_seconds: 60
timeout_seconds: 5

targets:
  - name: GitHub
    url: https://github.com
    expected_status: 200
  - name: My API
    url: https://api.example.com/health
    expected_status: 200
```

Both the Python and TypeScript checkers read the same file.

---

## Project Structure

```text
uptime-monitor/
├── config/
│   └── targets.yaml          # Single source of truth
├── python/
│   ├── checker.py            # Advanced CLI checker
│   └── api.py                # Stdlib HTTP server + JSON API
├── ts/
│   ├── src/checker.ts        # TypeScript async checker
│   ├── package.json
│   └── tsconfig.json
├── web/
│   ├── index.html            # Dashboard
│   ├── styles.css            # Dark theme UI
│   └── app.js                # Live updates
├── scripts/
│   ├── install.sh
│   ├── check.sh
│   └── serve.sh
├── assets/                   # Animated SVGs
├── Dockerfile
├── docker-compose.yml
└── .github/workflows/ci.yml  # Python + TS + Docker CI
```

---

## API

```http
GET /api/status
```

```json
{
  "results": [
    {
      "name": "GitHub",
      "url": "https://github.com",
      "online": true,
      "status_code": 200,
      "latency_ms": 142.3,
      "error": null
    }
  ]
}
```

---

## CI

GitHub Actions runs on every push/PR and on a 6-hour schedule:

- Python checker
- TypeScript checker
- Docker image build

---

## License

MIT © [Lakshya Kurup](https://github.com/lakshyakurup)

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a0a,100:ff2a2a&height=100&section=footer&animation=twinkling" width="100%" alt="footer" />

**Multi-language · Zero bloat · Production ready**

</div>
