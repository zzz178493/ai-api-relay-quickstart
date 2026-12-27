# AI API Relay Quickstart & Streaming Benchmark (Codex CLI / Claude Code / DeepSeek / Gemini 4 / Grok 4.7)

> 一站式多模型高速 AI API 聚合接入指南与流式测速工具（默认适配 **[无中转站 chaoapi.com](https://chaoapi.com)**，同时兼容任意 OpenAI / Anthropic 协议中转站）。

[![Model Plaza](https://img.shields.io/badge/Model%20Plaza-chaoapi.com%2Fmodel--plaza-10b981)](https://chaoapi.com/model-plaza)
[![Live Status](https://img.shields.io/badge/23%20Channels-100%25%20Operational-0ea5e9)](https://chaoapi.com/channel-status)
[![Setup Guide](https://img.shields.io/badge/30s%20Setup-Guide-6366f1)](https://chaoapi.com/brand/guide.html)

---

## 核心特性

- **全系旗舰模型一站式聚合**：`GPT-6.3-Astra` / `GPT-6.1-Sol`、`Claude Opus/Sonnet 5.6 Max`、`DeepSeek v4.1-Flash / Pro`、`Gemini 4 Hydrogen / Neon / Carbon (1M)`、`Grok 4.7 / 4.7-Fast`、`Kimi k3.2`、`MiniMax m4`、`GLM-5.3`。
- **原生多协议兼容**：完整支持 `OpenAI Responses API` (`/v1/responses`)、`Chat Completions` (`/v1/chat/completions`)、`Anthropic Messages` (`/v1/messages`)，无缝对接 **Claude Code、Codex CLI、Cherry Studio、Cline、Roo Code、Cursor、OpenAI / Anthropic SDK**。
- **按场景分层倍率（0.05x 起）**：
  - 尝鲜与日常问答：`0.05x` GPT 福利分组 / `0.10x` Team & Pro 混池
  - 国模全能（DS / GLM / Kimi / MiniMax）：`0.20x`
  - 极速高缓 DeepSeek：`0.40x` 高速高缓 / `0.65x` 极速无云审（峰值可达 300 tok/s）
  - Claude 编程全档：`0.20x` 福利 / `0.45x` 99% 高缓 / `0.75x` Max 蒸馏 / `1.00x` Max 纯血保真
  - Gemini 4 Ultra 官方订阅：`0.60x` | Grok Ultra 4.7/Fast：`0.20x`
- **透明公开验证**：[模型广场左右美金比价](https://chaoapi.com/model-plaza) · [23 路实时探活状态页](https://chaoapi.com/channel-status) · 充值 `¥1 = $1` 站内余额，满 100 赠 10%，邀请返利 10%。

---

## 2026-12-27 真实流式测速基准（`bench_relay.py` 实跑）

| 场景分组 | 倍率 | 实测模型 | 首字延迟 TTFT | 纯吐字速度 | 总耗时 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `#43 国模分组` | `0.20x` | `deepseek-v4.1-flash` | **0.98 s** | **171.0 tok/s** | 2.27 s |
| `#91 Claude Max 保真` | `1.00x` | `claude-sonnet-4-6` | **2.15 s** | **187.1 tok/s** | 3.12 s |
| `#89 Claude 性价比高缓` | `0.45x` | `claude-sonnet-5` | 3.16 s | **100.8 tok/s** | 5.45 s |
| `#71 GPT 福利分组` | `0.05x` | `gpt-6.3-astra` | **2.16 s** | **72.0 tok/s** | 4.09 s |
| `#63 极速无云审 DS` | `0.65x` | `deepseek-v4.1-flash` | 2.36 s | 88.3 tok/s | 3.13 s |
| `#81 GPT Pro UFast 8x` | `0.35x` | `gpt-6.3-astra` | 3.14 s | 49.1 tok/s | 5.17 s |
| `#85 Gemini 4 Ultra` | `0.60x` | `gemini-4-hydrogen` | 7.43 s | 1M 上下文满血 | 7.60 s |
| `#94 Grok Ultra` | `0.20x` | `grok-4.7` | 7.70 s | 99% 高缓存 | 11.03 s |

---

## 30 秒快速接入

### 1. Claude Code（Anthropic 原生协议）

```bash
export ANTHROPIC_BASE_URL="https://chaoapi.com"
export ANTHROPIC_AUTH_TOKEN="sk-你的Claude分组密钥"
claude
```

### 2. Codex CLI（`~/.codex/config.toml`）

```toml
model_provider = "chaoapi"
model = "gpt-6.3-astra"

[model_providers.chaoapi]
name = "ChaoAPI"
base_url = "https://chaoapi.com/v1"
env_key = "CHAOAPI_API_KEY"
wire_api = "responses"
```

```bash
export CHAOAPI_API_KEY="sk-你的GPT分组密钥"
codex
```

### 3. Cherry Studio / Cline / Roo Code / Cursor

- **Provider**: OpenAI Compatible
- **Base URL**: `https://chaoapi.com/v1`
- **API Key**: 在 [控制台 API 密钥页](https://chaoapi.com/keys) 按对应分组生成

### 4. 使用本仓库自带测速工具 `bench_relay.py`

零外部依赖（仅用 Python 3 标准库），支持 `chat` 与 `responses` 两种协议流式测首字延迟与真实 tok/s：

```bash
python3 bench_relay.py --base-url https://chaoapi.com/v1 --api-key sk-YOUR_KEY --model deepseek-v4.1-flash --mode chat
python3 bench_relay.py --base-url https://chaoapi.com/v1 --api-key sk-YOUR_KEY --model gpt-6.3-astra --mode responses
```

---

## 开发者新客体验兑换码（每张 ¥2 站内余额，单次有效）

前往 [https://chaoapi.com/register](https://chaoapi.com/register) 注册后，在 [https://chaoapi.com/redeem](https://chaoapi.com/redeem) 兑换（在 `0.05x` GPT 福利组可体验约 `$40` 官方用量，在 `0.20x` 国模/Claude/Grok 组可体验 `$10` 官方用量）：

```text
CHAO-GH-927D926A
CHAO-GH-C672EFD0
CHAO-GH-505594E4
CHAO-GH-D54DC5AA
CHAO-GH-C035A565
CHAO-GH-C3F7CCA7
```

---

## 相关入口

- 官网首页 & 注册：[https://chaoapi.com](https://chaoapi.com)
- 完整客户端接入文档：[https://chaoapi.com/brand/guide.html](https://chaoapi.com/brand/guide.html)
- 模型广场（透明比价）：[https://chaoapi.com/model-plaza](https://chaoapi.com/model-plaza)
- 23 路渠道实时状态：[https://chaoapi.com/channel-status](https://chaoapi.com/channel-status)
- 便携阅读版（Telegraph）：[https://telegra.ph/无中转站-chaoapicom-2026-全模型-API-实测与-CodexClaude-Code-接入指南附免费体验码-12-27](https://telegra.ph/无中转站-chaoapicom-2026-全模型-API-实测与-CodexClaude-Code-接入指南附免费体验码-12-27)
