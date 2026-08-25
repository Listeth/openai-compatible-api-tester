# OpenAI-Compatible API Tester

A lightweight CLI tool to test any OpenAI-compatible API endpoint — latency, throughput, model availability. Works with any provider that exposes `/v1/chat/completions`, including [Safa API](https://aisafa.xyz).

## Usage

```bash
python3 tester.py --base-url https://aisafa.xyz/v1 --api-key YOUR_KEY --model claude-opus-4-8 --requests 10
```

## Output

- Latency p50 / p95 / p99
- Tokens per second
- Error rate

## Install

```bash
pip install openai
python3 tester.py --help
```

Test against [Safa API](https://aisafa.xyz) (Claude/GPT/Gemini relay) or any compatible endpoint.
