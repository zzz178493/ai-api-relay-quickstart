#!/usr/bin/env python3
"""Zero-dependency streaming TTFT & tok/s benchmark for OpenAI-compatible AI API relays.

Default endpoint: https://chaoapi.com/v1
Supports both /v1/chat/completions (--mode chat) and /v1/responses (--mode responses).
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request


def run_benchmark(base_url: str, api_key: str, model: str, mode: str, prompt: str, max_tokens: int) -> dict:
    base = base_url.rstrip("/")
    if not base.endswith("/v1"):
        base += "/v1"

    if mode == "responses":
        url = f"{base}/responses"
        payload = {
            "model": model,
            "input": prompt,
            "max_output_tokens": max_tokens,
            "stream": True,
            "reasoning": {"effort": "low"},
        }
    else:
        url = f"{base}/chat/completions"
        payload = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "stream": True,
            "stream_options": {"include_usage": True},
        }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "text/event-stream",
            "User-Agent": "ChaoAPI-Bench/1.0",
        },
    )

    t0 = time.perf_counter()
    ttft = None
    chars = 0
    out_tokens = None

    with urllib.request.urlopen(req, timeout=45) as resp:
        status = resp.status
        for raw_line in resp:
            now = time.perf_counter()
            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            data_str = line[5:].strip()
            if not data_str or data_str == "[DONE]":
                continue
            try:
                ev = json.loads(data_str)
            except json.JSONDecodeError:
                continue

            if mode == "responses":
                et = ev.get("type", "")
                if et in ("response.output_text.delta", "response.text.delta") and ev.get("delta"):
                    if ttft is None:
                        ttft = now - t0
                    chars += len(ev["delta"])
                elif et == "response.completed":
                    out_tokens = ((ev.get("response") or {}).get("usage") or {}).get("output_tokens")
            else:
                usage = ev.get("usage") or {}
                if usage.get("completion_tokens"):
                    out_tokens = usage["completion_tokens"]
                choices = ev.get("choices") or []
                if choices:
                    delta = choices[0].get("delta") or {}
                    text = delta.get("content") or delta.get("reasoning_content") or ""
                    if text:
                        if ttft is None:
                            ttft = now - t0
                        chars += len(text)

    total_s = time.perf_counter() - t0
    gen_s = (total_s - ttft) if (ttft is not None and total_s > ttft + 0.05) else total_s
    tok_count = out_tokens if out_tokens is not None else max(1, int(chars * 0.65))
    tps = round(tok_count / gen_s, 1) if gen_s > 0.05 else 0.0

    return {
        "status": status,
        "model": model,
        "mode": mode,
        "ttft_s": round(ttft, 2) if ttft is not None else None,
        "total_s": round(total_s, 2),
        "output_tokens": tok_count,
        "tokens_per_sec": tps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Benchmark streaming TTFT and tok/s on OpenAI-compatible APIs.")
    parser.add_argument("--base-url", default=os.environ.get("CHAOAPI_BASE_URL", "https://chaoapi.com/v1"))
    parser.add_argument("--api-key", default=os.environ.get("CHAOAPI_API_KEY", ""))
    parser.add_argument("--model", default="deepseek-v4.1-flash")
    parser.add_argument("--mode", choices=["chat", "responses"], default="chat")
    parser.add_argument("--max-tokens", type=int, default=200)
    parser.add_argument("--prompt", default="请用中文简明列出 HTTP/2 相比 HTTP/1.1 的 4 个核心改进，约120字。")
    args = parser.parse_args()

    if not args.api_key:
        print("Error: pass --api-key or set CHAOAPI_API_KEY (get one at https://chaoapi.com/keys)", file=sys.stderr)
        return 2

    try:
        result = run_benchmark(args.base_url, args.api_key, args.model, args.mode, args.prompt, args.max_tokens)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode('utf-8', errors='replace')[:300]}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
