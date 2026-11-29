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

The toolkit checks a list of URLs, reports ONLINE or OFFLINE with HTTP status and response time, writes a plain-text summary, and organizes output files into type-based folders. It is built for small teams and personal projects that need reliable monitoring without installing a monitoring stack.

## Key Features

- **Zero dependencies:** pure Python standard library, no pip install needed for core functionality.
- **HTTP health checks:** status code and response time (ms) for every target.
- **Timeout-safe:** 5-second request timeout with a custom User-Agent.
- **Config-driven:** monitored URLs live in targets.txt, one per line.
- **Notification summaries:** generates a readable status report as a text file.
- **Safe file organizer:** sorts files by type, never overwrites (adds a numeric suffix), supports --dry-run.
- **CI-ready:** GitHub Actions workflow included.
- **Cloud-ready:** reference deployment on AWS Lambda with scheduled runs and alerting.

## Technology Stack

| Area | Technologies |
|:-----|:-------------|
| Language | Python 3.10+, standard library (urllib, argparse, pathlib) |
| Interface | Command-line (CLI) |
| CI/CD | GitHub Actions |
| Cloud (reference) | AWS Lambda, Amazon EventBridge, Amazon S3, Amazon CloudWatch, Amazon SNS, AWS IAM |
| Concepts | Uptime monitoring, health checks, observability, alerting, automation, serverless |

## How It Works

![Toolkit pipeline: targets.txt, uptime checker, notification summary, file organizer](./assets/pipeline.svg)

| Stage | Script | Description |
|:------|:-------|:------------|
| 1. Check | scripts/uptime_checker.py | Requests every URL in targets.txt and reports status and latency |
| 2. Notify | scripts/notification_summary.py | Writes a status summary to a text file |
| 3. Organize | scripts/organize_files.py | Sorts files into type-based folders without overwriting |
| Runner | scripts/run_toolkit.py | Runs the full flow into a workspace directory |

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
| run_toolkit.py | --targets <file> | File containing URLs to monitor |
| run_toolkit.py | --workdir <dir> | Workspace directory for generated output |
| organize_files.py <dir> | --dry-run | Preview moves without changing files |
| organize_files.py <dir> | --destination <dir> | Folder to move organized files into |
| notification_summary.py | --output <file> | Path of the summary file |
| notification_summary.py | --title <text> | Summary title |
| notification_summary.py | --message <text> | Summary message body |
| notification_summary.py | --status <value> | Status label, for example OK |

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

Edit targets.txt with one URL per line. The checker reads it on every run.

```text
https://github.com
https://google.com
https://httpbin.org/status/200
https://your-service.com/health
```

## CI/CD with GitHub Actions

The workflow at .github/workflows/main.yml:

- Triggers on every push and pull request to main
- Sets up Python 3.10
- Runs python scripts/uptime_checker.py

## AWS Deployment (Reference Architecture)

This section describes a serverless deployment on AWS. The core scripts run as-is; the Lambda entry point (lambda_handler.py) is a thin wrapper you add yourself, and it is not yet part of this repository.

![AWS reference architecture: EventBridge, Lambda, S3, CloudWatch, SNS](./assets/architecture.svg)

| AWS Service | Role |
|:------------|:-----|
| Amazon EventBridge | Scheduled trigger, for example rate(5 minutes) |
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

- s3:PutObject on arn:aws:s3:::<YOUR_BUCKET_NAME>/*
- sns:Publish on the alert topic
- logs:CreateLogGroup, logs:CreateLogStream, logs:PutLogEvents (via AWSLambdaBasicExecutionRole)
- cloudwatch:PutMetricData if you publish custom metrics

### Alerting

Publish a custom CloudWatch metric (for example, OfflineTargets) from the handler, then create an alarm that notifies the SNS topic when the value is greater than 0.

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

- [ ] Add lambda_handler.py with S3 upload and SNS publish
- [ ] Publish CloudWatch custom metrics for latency and offline count
- [ ] Generate status.svg and latency.svg from real check results
- [ ] Post results to pull requests or Slack from GitHub Actions
- [ ] Infrastructure as code (AWS SAM or Terraform) for one-command deployment

## License

MIT © [Lakshya Kurup](https://github.com/lakshyakurup)
