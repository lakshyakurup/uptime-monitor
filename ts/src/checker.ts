/**
 * TypeScript Uptime Checker
 * ------------------------
 * Modern async version of the health checker.
 */

import * as fs from "fs";
import * as yaml from "js-yaml";
import { performance } from "perf_hooks";

export interface Target {
  name: string;
  url: string;
  expected_status?: number;
}

export interface CheckResult {
  name: string;
  url: string;
  online: boolean;
  statusCode: number | null;
  latencyMs: number | null;
  error?: string;
}

export function loadTargets(configPath = "config/targets.yaml"): Target[] {
  const raw = fs.readFileSync(configPath, "utf8");
  const data = yaml.load(raw) as { targets: Target[] };
  return data.targets ?? [];
}

export async function checkUrl(
  name: string,
  url: string,
  timeoutMs = 5000
): Promise<CheckResult> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const start = performance.now();
    const res = await fetch(url, {
      method: "GET",
      headers: {
        "User-Agent":
          "UptimeMonitor/2.0 (+https://github.com/lakshyakurup/uptime-monitor)",
      },
      signal: controller.signal,
    });
    const latency = Math.round((performance.now() - start) * 100) / 100;

    return {
      name,
      url,
      online: res.ok,
      statusCode: res.status,
      latencyMs: latency,
    };
  } catch (err: any) {
    return {
      name,
      url,
      online: false,
      statusCode: null,
      latencyMs: null,
      error: err?.message ?? String(err),
    };
  } finally {
    clearTimeout(timer);
  }
}

export async function runChecks(targets: Target[]): Promise<CheckResult[]> {
  const results: CheckResult[] = [];

  for (const t of targets) {
    const result = await checkUrl(t.name, t.url);
    results.push(result);

    const status = result.online ? "ONLINE " : "OFFLINE";
    const extra =
      result.latencyMs !== null ? `${result.latencyMs}ms` : result.error;
    console.log(`[${status}] ${result.name.padEnd(15)} ${result.url} → ${extra}`);
  }

  return results;
}

// CLI entry
if (require.main === module) {
  (async () => {
    const targets = loadTargets();
    const results = await runChecks(targets);
    if (process.argv.includes("--json")) {
      console.log(JSON.stringify(results, null, 2));
    }
  })().catch(console.error);
}
