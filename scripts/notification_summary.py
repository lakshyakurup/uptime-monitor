#!/usr/bin/env python3
import argparse
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description="Write a notification summary file")
    p.add_argument("--output", required=True, help="Path to write the summary")
    p.add_argument("--title", default="Uptime Check", help="Summary title")
    p.add_argument("--message", default="Automation completed", help="Message body")
    p.add_argument("--status", default="OK", help="Status label")
    args = p.parse_args()

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    content = f"""Title: {args.title}
Status: {args.status}
Message: {args.message}
"""
    out.write_text(content, encoding="utf-8")
    print(f"Summary written to {out.resolve()}")

if __name__ == "__main__":
    main()
