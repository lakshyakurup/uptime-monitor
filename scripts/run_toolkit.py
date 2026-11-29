#!/usr/bin/env python3
import argparse
import subprocess
from pathlib import Path

def run_cmd(cmd):
    print(f"\n[RUN] {' '.join(cmd)}")
    return subprocess.call(cmd)

def main():
    p = argparse.ArgumentParser(description="Automation Toolkit Runner")
    p.add_argument("--targets", default="targets.txt")
    p.add_argument("--workdir", default="./workspace")
    args = p.parse_args()

    workdir = Path(args.workdir).resolve()
    notify_dir = workdir / "notifications"
    organized_dir = workdir / "organized"
    notify_dir.mkdir(parents=True, exist_ok=True)
    organized_dir.mkdir(parents=True, exist_ok=True)

    # 1) Uptime check
    run_cmd(["python3", "scripts/uptime_checker.py"])

    # 2) Notification summary
    notify_out = notify_dir / "notification_summary.txt"
    run_cmd([
        "python3", "scripts/notification_summary.py",
        "--output", str(notify_out),
        "--title", "Uptime Check",
        "--message", "Toolkit run completed",
        "--status", "OK",
    ])

    # 3) Organize
    run_cmd([
        "python3", "scripts/organize_files.py",
        str(workdir),
        "--destination", str(organized_dir),
    ])

    print("\n✅ Toolkit run complete!")
    print(f"Notification: {notify_out}")

if __name__ == "__main__":
    main()
