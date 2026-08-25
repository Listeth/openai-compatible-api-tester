#!/usr/bin/env python3
"""Test an OpenAI-compatible API endpoint."""
import argparse, time, statistics
from openai import OpenAI

def main():
    ap = argparse.ArgumentParser(description="Test OpenAI-compatible API")
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--api-key", required=True)
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--requests", type=int, default=5)
    args = ap.parse_args()

    client = OpenAI(base_url=args.base_url, api_key=args.api_key)
    latencies, tok_rates = [], []
    errors = 0

    for i in range(args.requests):
        t0 = time.time()
        try:
            resp = client.chat.completions.create(
                model=args.model,
                messages=[{"role": "user", "content": "Reply with OK"}],
                max_tokens=10,
            )
            dt = time.time() - t0
            latencies.append(dt)
            usage = resp.usage
            if usage and usage.completion_tokens and dt > 0:
                tok_rates.append(usage.completion_tokens / dt)
        except Exception as e:
            errors += 1
            print(f"req {i+1} FAILED: {e}")

    if latencies:
        print(f"\nResults ({len(latencies)} ok / {args.requests} total, {errors} errors)")
        print(f"  latency p50: {statistics.median(latencies)*1000:.0f} ms")
        print(f"  latency p95: {sorted(latencies)[int(len(latencies)*0.95)-1]*1000:.0f} ms")
        if tok_rates:
            print(f"  throughput: {statistics.mean(tok_rates):.1f} tok/s")

if __name__ == "__main__":
    main()
