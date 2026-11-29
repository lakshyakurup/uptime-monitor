mkdir -p assets

cat > assets/status.svg << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 240" role="img" aria-labelledby="t d">
  <title id="t">Uptime status summary</title>
  <desc id="d">Three monitored endpoints, all online, average latency 147.4 milliseconds. Sample data.</desc>
  <rect width="900" height="240" rx="12" fill="#0f1720"/>
  <text x="32" y="44" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="700" fill="#ffffff">Uptime Status</text>
  <text x="868" y="44" text-anchor="end" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#2ecc71">3 / 3 ONLINE · avg 147.4 ms</text>
  <line x1="32" y1="62" x2="868" y2="62" stroke="#2a3644"/>
  <g font-family="Arial, Helvetica, sans-serif" font-size="15" fill="#e6edf3">
    <circle cx="44" cy="100" r="7" fill="#2ecc71"/>
    <text x="64" y="105">https://github.com</text>
    <text x="640" y="105" text-anchor="end" fill="#9fb0c0">HTTP 200</text>
    <text x="868" y="105" text-anchor="end">142.3 ms</text>
    <circle cx="44" cy="140" r="7" fill="#2ecc71"/>
    <text x="64" y="145">https://google.com</text>
    <text x="640" y="145" text-anchor="end" fill="#9fb0c0">HTTP 200</text>
    <text x="868" y="145" text-anchor="end">89.1 ms</text>
    <circle cx="44" cy="180" r="7" fill="#2ecc71"/>
    <text x="64" y="185">https://httpbin.org/status/200</text>
    <text x="640" y="185" text-anchor="end" fill="#9fb0c0">HTTP 200</text>
    <text x="868" y="185" text-anchor="end">210.7 ms</text>
  </g>
  <text x="32" y="220" font-family="Arial, Helvetica, sans-serif" font-size="12" fill="#6b7c8c">Illustrative sample data</text>
</svg>
EOF

cat > assets/latency.svg << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 310" role="img" aria-labelledby="t d">
  <title id="t">Response time by endpoint</title>
  <desc id="d">Bar chart: github.com 142.3 ms, google.com 89.1 ms, httpbin.org 210.7 ms. Sample data.</desc>
  <rect width="900" height="310" rx="12" fill="#0f1720"/>
  <text x="32" y="40" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="700" fill="#ffffff">Response Time by Endpoint (ms)</text>
  <g stroke="#2a3644" stroke-width="1">
    <line x1="220" y1="64" x2="220" y2="236"/>
    <line x1="344" y1="64" x2="344" y2="236"/>
    <line x1="468" y1="64" x2="468" y2="236"/>
    <line x1="592" y1="64" x2="592" y2="236"/>
    <line x1="716" y1="64" x2="716" y2="236"/>
    <line x1="840" y1="64" x2="840" y2="236"/>
  </g>
  <g font-family="Arial, Helvetica, sans-serif" font-size="12" fill="#9fb0c0" text-anchor="middle">
    <text x="220" y="256">0</text><text x="344" y="256">50</text><text x="468" y="256">100</text>
    <text x="592" y="256">150</text><text x="716" y="256">200</text><text x="840" y="256">250</text>
  </g>
  <g font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#e6edf3">
    <text x="204" y="97" text-anchor="end">github.com</text>
    <text x="204" y="152" text-anchor="end">google.com</text>
    <text x="204" y="207" text-anchor="end">httpbin.org</text>
  </g>
  <rect x="220" y="78" width="353" height="30" rx="3" fill="#ff9900"/>
  <rect x="220" y="133" width="221" height="30" rx="3" fill="#2ecc71"/>
  <rect x="220" y="188" width="523" height="30" rx="3" fill="#ff9900"/>
  <g font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="700" fill="#ffffff">
    <text x="581" y="98">142.3</text>
    <text x="449" y="153">89.1</text>
    <text x="751" y="208">210.7</text>
  </g>
  <text x="32" y="292" font-family="Arial, Helvetica, sans-serif" font-size="12" fill="#6b7c8c">Illustrative sample data · green = fastest, amber = slower</text>
</svg>
EOF

cat > assets/pipeline.svg << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 200" role="img" aria-labelledby="t d">
  <title id="t">Local toolkit pipeline</title>
  <desc id="d">targets.txt feeds uptime_checker.py, then notification_summary.py, then organize_files.py, orchestrated by run_toolkit.py.</desc>
  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0L10 5L0 10z" fill="#9fb0c0"/>
    </marker>
  </defs>
  <rect width="900" height="200" rx="12" fill="#0f1720"/>
  <g font-family="Arial, Helvetica, sans-serif" text-anchor="middle">
    <rect x="24" y="60" width="150" height="80" rx="8" fill="#1b2633" stroke="#2a3644"/>
    <text x="99" y="96" font-size="15" font-weight="700" fill="#ffffff">targets.txt</text>
    <text x="99" y="118" font-size="12" fill="#9fb0c0">URL list</text>
    <rect x="224" y="60" width="190" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="319" y="90" font-size="12" fill="#ff9900">1 · CHECK</text>
    <text x="319" y="112" font-size="14" font-weight="700" fill="#ffffff">uptime_checker.py</text>
    <text x="319" y="130" font-size="11" fill="#9fb0c0">status + latency</text>
    <rect x="464" y="60" width="210" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="569" y="90" font-size="12" fill="#ff9900">2 · NOTIFY</text>
    <text x="569" y="112" font-size="14" font-weight="700" fill="#ffffff">notification_summary.py</text>
    <text x="569" y="130" font-size="11" fill="#9fb0c0">text summary</text>
    <rect x="724" y="60" width="152" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="800" y="90" font-size="12" fill="#ff9900">3 · ORGANIZE</text>
    <text x="800" y="112" font-size="14" font-weight="700" fill="#ffffff">organize_files.py</text>
    <text x="800" y="130" font-size="11" fill="#9fb0c0">sort by type</text>
  </g>
  <g stroke="#9fb0c0" stroke-width="2" fill="none" marker-end="url(#a)">
    <line x1="174" y1="100" x2="222" y2="100"/>
    <line x1="414" y1="100" x2="462" y2="100"/>
    <line x1="674" y1="100" x2="722" y2="100"/>
  </g>
  <text x="450" y="176" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="12" fill="#9fb0c0">Orchestrated by run_toolkit.py</text>
</svg>
EOF

cat > assets/architecture.svg << 'EOF'
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 460" role="img" aria-labelledby="t d">
  <title id="t">AWS reference architecture</title>
  <desc id="d">EventBridge Scheduler triggers a Lambda function that checks target URLs, stores results in S3, emits logs and metrics to CloudWatch, and a CloudWatch alarm notifies via SNS to email or Slack.</desc>
  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0 0L10 5L0 10z" fill="#9fb0c0"/>
    </marker>
  </defs>
  <rect width="1000" height="460" rx="12" fill="#0f1720"/>
  <rect x="20" y="120" width="960" height="320" rx="10" fill="none" stroke="#ff9900" stroke-width="1.5" stroke-dasharray="6 5"/>
  <text x="36" y="144" font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="700" fill="#ff9900">AWS Cloud</text>
  <g font-family="Arial, Helvetica, sans-serif" text-anchor="middle">
    <rect x="300" y="30" width="180" height="70" rx="8" fill="#1b2633" stroke="#2a3644"/>
    <text x="390" y="62" font-size="14" font-weight="700" fill="#ffffff">Target URLs</text>
    <text x="390" y="82" font-size="11" fill="#9fb0c0">HTTPS endpoints</text>
    <rect x="40" y="190" width="180" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="130" y="224" font-size="14" font-weight="700" fill="#ffffff">EventBridge</text>
    <text x="130" y="244" font-size="11" fill="#9fb0c0">schedule, e.g. rate(5 minutes)</text>
    <rect x="300" y="190" width="180" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="390" y="224" font-size="14" font-weight="700" fill="#ffffff">AWS Lambda</text>
    <text x="390" y="244" font-size="11" fill="#9fb0c0">Python · uptime checker</text>
    <rect x="580" y="160" width="180" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="670" y="194" font-size="14" font-weight="700" fill="#ffffff">Amazon S3</text>
    <text x="670" y="214" font-size="11" fill="#9fb0c0">results + summaries</text>
    <rect x="580" y="290" width="180" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="670" y="324" font-size="14" font-weight="700" fill="#ffffff">CloudWatch</text>
    <text x="670" y="344" font-size="11" fill="#9fb0c0">logs · metrics · alarm</text>
    <rect x="800" y="290" width="160" height="80" rx="8" fill="#1b2633" stroke="#ff9900"/>
    <text x="880" y="324" font-size="14" font-weight="700" fill="#ffffff">Amazon SNS</text>
    <text x="880" y="344" font-size="11" fill="#9fb0c0">alert topic</text>
    <rect x="800" y="392" width="160" height="36" rx="8" fill="#1b2633" stroke="#2a3644"/>
    <text x="880" y="415" font-size="13" fill="#ffffff">Email / Slack</text>
  </g>
  <g stroke="#9fb0c0" stroke-width="2" fill="none" marker-end="url(#a)">
    <line x1="220" y1="230" x2="298" y2="230"/>
    <line x1="390" y1="190" x2="390" y2="102"/>
    <path d="M480 220 L530 220 L530 200 L578 200"/>
    <path d="M480 240 L530 240 L530 330 L578 330"/>
    <line x1="760" y1="330" x2="798" y2="330"/>
    <line x1="880" y1="370" x2="880" y2="390"/>
  </g>
  <g font-family="Arial, Helvetica, sans-serif" font-size="11" fill="#9fb0c0">
    <text x="258" y="222" text-anchor="middle">invoke</text>
    <text x="398" y="150">HTTP GET</text>
    <text x="780" y="322" text-anchor="middle">alarm</text>
  </g>
</svg>
EOF

cat > README.md << 'EOF'
# Uptime Monitor Automation Toolkit

A lightweight, dependency-free Python toolkit for HTTP uptime monitoring, status reporting, and automated file organization. Runs locally from the command line, in CI with GitHub Actions, or in the cloud on AWS (Lambda, EventBridge, S3, CloudWatch, SNS).

**Author:** Lakshya Kurup · **License:** MIT · **Python:** 3.10+ · **Dependencies:** none (standard library only)

---

## Table of Contents

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Technology Stack](#technology-stack)
4. [How It Works](#how-it-works)
5. [Sample Results](#sample-results)
6. [Quick Start](#quick-start)
7. [CLI Reference](#cli-reference)
8. [Configuration](#configuration)
9. [CI/CD with GitHub Actions](#cicd-with-github-actions)
10. [AWS Deployment (Reference Architecture)](#aws-deployment-reference-architecture)
11. [Project Structure](#project-structure)
12. [Roadmap](#roadmap)
13. [License](#license)

---

## Overview

The toolkit checks a list of URLs, reports `ONLINE` or `OFFLINE` with HTTP status and response time, writes a plain-text summary, and organizes output files into type-based folders. It is built for small teams and personal projects that need reliable monitoring without installing a monitoring stack.

## Key Features

- **Zero dependencies:** pure Python standard library, no `pip install` needed for core functionality.
- **HTTP health checks:** status code and response time (ms) for every target.
- **Timeout-safe:** 5-second request timeout with a custom User-Agent.
- **Config-driven:** monitored URLs live in `targets.txt`, one per line.
- **Notification summaries:** generates a readable status report as a text file.
- **Safe file organizer:** sorts files by type, never overwrites (adds a numeric suffix), supports `--dry-run`.
- **CI-ready:** GitHub Actions workflow included.
- **Cloud-ready:** reference deployment on AWS Lambda with scheduled runs and alerting.

## Technology Stack

| Area | Technologies |
|:-----|:-------------|
| Language | Python 3.10+, standard library (`urllib`, `argparse`, `pathlib`) |
| Interface | Command-line (CLI) |
| CI/CD | GitHub Actions |
| Cloud (reference) | AWS Lambda, Amazon EventBridge, Amazon S3, Amazon CloudWatch, Amazon SNS, AWS IAM |
| Concepts | Uptime monitoring, health checks, observability, alerting, automation, serverless |

## How It Works

![Toolkit pipeline: targets.txt, uptime checker, notification summary, file organizer](./assets/pipeline.svg)

| Stage | Script | Description |
|:------|:-------|:------------|
| 1. Check | `scripts/uptime_checker.py` | Requests every URL in `targets.txt` and reports status and latency |
| 2. Notify | `scripts/notification_summary.py` | Writes a status summary to a text file |
| 3. Organize | `scripts/organize_files.py` | Sorts files into type-based folders without overwriting |
| Runner | `scripts/run_toolkit.py` | Runs the full flow into a workspace directory |

## Sample Results

The charts below use illustrative sample data that matches the example CLI output.

![Uptime status summary](./assets/status.svg)

![Response time by endpoint](./assets/latency.svg)

## Quick Start

```bash
git clone https://github.com/lakshyakurup/uptime-monitor.git
cd uptime-monitor

# Optional: virtual environment
python3 -m venv .venv
source .venv/bin/activate
```

Run an uptime check:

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

Run the full toolkit:

```bash
python3 scripts/run_toolkit.py --targets targets.txt --workdir ./workspace
```

## CLI Reference

| Command | Option | Purpose |
|:--------|:-------|:--------|
| `run_toolkit.py` | `--targets <file>` | File containing URLs to monitor |
| `run_toolkit.py` | `--workdir <dir>` | Workspace directory for generated output |
| `organize_files.py <dir>` | `--dry-run` | Preview moves without changing files |
| `organize_files.py <dir>` | `--destination <dir>` | Folder to move organized files into |
| `notification_summary.py` | `--output <file>` | Path of the summary file |
| `notification_summary.py` | `--title <text>` | Summary title |
| `notification_summary.py` | `--message <text>` | Summary message body |
| `notification_summary.py` | `--status <value>` | Status label, for example `OK` |

File organizer example:

```bash
# Preview
python3 scripts/organize_files.py ./sample_files --dry-run

# Apply
python3 scripts/organize_files.py ./sample_files --destination ./organized
```

Notification summary example:

```bash
python3 scripts/notification_summary.py \
  --output ./output/summary.txt \
  --title "Daily Check" \
  --message "All systems nominal" \
  --status OK
```

## Configuration

Edit `targets.txt` with one URL per line. The checker reads it on every run.

```text
https://github.com
https://google.com
https://httpbin.org/status/200
https://your-service.com/health
```

## CI/CD with GitHub Actions

The workflow at `.github/workflows/main.yml`:

- Triggers on every push and pull request to `main`
- Sets up Python 3.10
- Runs `python scripts/uptime_checker.py`

## AWS Deployment (Reference Architecture)

This section describes a serverless deployment on AWS. The core scripts run as-is; the Lambda entry point (`lambda_handler.py`) is a thin wrapper you add yourself, and it is not yet part of this repository.

![AWS reference architecture: EventBridge, Lambda, S3, CloudWatch, SNS](./assets/architecture.svg)

| AWS Service | Role |
|:------------|:-----|
| Amazon EventBridge | Scheduled trigger, for example `rate(5 minutes)` |
| AWS Lambda | Runs the uptime checker (Python 3.12 runtime) |
| Amazon S3 | Stores result files and summaries |
| Amazon CloudWatch | Collects logs, custom metrics, and the failure alarm |
| Amazon SNS | Sends alert notifications to email or Slack |
| AWS IAM | Least-privilege execution role for the Lambda function |

### Deployment steps (AWS CLI)

Replace the placeholders in angle brackets.

```bash
# 1. Alert topic and email subscription
aws sns create-topic --name uptime-alerts
aws sns subscribe --topic-arn <TOPIC_ARN> --protocol email --notification-endpoint you@example.com

# 2. Results bucket
aws s3 mb s3://<YOUR_BUCKET_NAME>

# 3. Package and create the function
zip -r function.zip lambda_handler.py scripts targets.txt
aws lambda create-function \
  --function-name uptime-monitor \
  --runtime python3.12 \
  --handler lambda_handler.handler \
  --role <LAMBDA_ROLE_ARN> \
  --timeout 60 \
  --zip-file fileb://function.zip

# 4. Schedule it every 5 minutes
aws events put-rule --name uptime-monitor-schedule --schedule-expression "rate(5 minutes)"
aws lambda add-permission \
  --function-name uptime-monitor \
  --statement-id eventbridge-invoke \
  --action lambda:InvokeFunction \
  --principal events.amazonaws.com \
  --source-arn <RULE_ARN>
aws events put-targets --rule uptime-monitor-schedule --targets "Id"="1","Arn"="<LAMBDA_ARN>"
```

### Recommended IAM permissions

Grant the Lambda role only what it needs:

- `s3:PutObject` on `arn:aws:s3:::<YOUR_BUCKET_NAME>/*`
- `sns:Publish` on the alert topic
- `logs:CreateLogGroup`, `logs:CreateLogStream`, `logs:PutLogEvents` (via `AWSLambdaBasicExecutionRole`)
- `cloudwatch:PutMetricData` if you publish custom metrics

### Alerting

Publish a custom CloudWatch metric (for example, `OfflineTargets`) from the handler, then create an alarm that notifies the SNS topic when the value is greater than 0.

## Project Structure

```text
uptime-monitor/
├── .github/workflows/main.yml   # CI: runs uptime checker on push/PR
├── assets/                      # Static SVG diagrams and charts
│   ├── architecture.svg         # AWS reference architecture
│   ├── latency.svg              # Response time chart (sample data)
│   ├── pipeline.svg             # Local toolkit pipeline
│   └── status.svg               # Status summary card (sample data)
├── scripts/
│   ├── uptime_checker.py        # Core HTTP health checker
│   ├── notification_summary.py  # Writes status summary
│   ├── organize_files.py        # Type-based file sorter
│   └── run_toolkit.py           # Full pipeline orchestrator
├── sample_files/                # Demo files for the organizer
├── output/                      # Generated summaries
├── targets.txt                  # URLs to monitor (one per line)
├── requirements.txt             # Empty on purpose (standard library only)
└── README.md
```

## Roadmap

- [ ] Add `lambda_handler.py` with S3 upload and SNS publish
- [ ] Publish CloudWatch custom metrics for latency and offline count
- [ ] Generate `status.svg` and `latency.svg` from real check results
- [ ] Post results to pull requests or Slack from GitHub Actions
- [ ] Infrastructure as code (AWS SAM or Terraform) for one-command deployment

## License

MIT © [Lakshya Kurup](https://github.com/lakshyakurup)
EOF

echo "Done: README.md + assets/{status,latency,pipeline,architecture}.svg"
