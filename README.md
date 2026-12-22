# Frontier AI 200-Repository Radar & Daily Contribution Engine

[![CI](https://github.com/drmysore/frontier-ai-200-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/drmysore/frontier-ai-200-radar/actions/workflows/ci.yml)

A live-verified **200-repository Frontier AI engineering radar**, daily issue-triage queue, and incremental open-source contribution tracker spanning **8 frontier domains** (25 active repositories per domain):

1. **LLM Inference & Serving Engines (25)** — `vLLM`, `SGLang`, `Dynamo`, `llm-d`, `Mooncake`, `LMCache`, `NIXL`, `TensorRT-LLM`, `llama.cpp`, `MLC-LLM`, `mistral.rs`, `ktransformers`, etc.
2. **GPU Kernels, Compilers & Quantization (25)** — `Triton`, `FlashInfer`, `FlashMLA`, `FlashAttention`, `CUTLASS`, `TileLang`, `ThunderKittens`, `AITER`, `Liger-Kernel`, `DeepGEMM`, `DeepEP`, `TorchAO`, `Unsloth`, etc.
3. **Speculative Decoding, Long-Context & Edge/On-Device (25)** — `DFlash`, `SpecForge`, `EAGLE`, `oMLX`, `mlx-lm`, `whisper.cpp`, `llamafile`, `Strata`, `colibri`, `DeepInfer`, `BitNet`, `candle`, `ExecuTorch`, etc.
4. **JEPA, World Models & Embodied Control (25)** — `le-wm`, `LeVJEPA`, `lejepa`, `vjepa2`, `jepa`, `dinov2`, `dinov3`, `lerobot`, `IsaacLab`, `Cosmos`, `Genesis`, `MuJoCo`, `dreamerv3`, `tdmpc2`, `openpi`, `diamond`, etc.
5. **Post-Training, RLVR, Reasoning & Distributed Training (25)** — `verl`, `OpenRLHF`, `TRL`, `open-r1`, `SkyRL`, `DeepSpeed`, `Megatron-LM`, `torchtitan`, `LlamaFactory`, `axolotl`, `peft`, etc.
6. **Frontier Model Families, SSMs, Linear Attention & Diffusion (25)** — `flash-linear-attention`, `mamba`, `RWKV-LM`, `DeepSeek-V3/R1`, `Qwen3`, `Gemma`, `Kimi-K2`, `OLMo`, `LLaDA`, `titans-pytorch`, `ttt-lm-pytorch`, etc.
7. **Coding Agents, Orchestration & MCP Infrastructure (25)** — `OpenHands`, `SWE-agent`, `aider`, `cline`, `opencode`, `codex`, `claude-code`, `gemini-cli`, `langgraph`, `MCP SDKs`, `dspy`, `pydantic-ai`, etc.
8. **Evaluation, Benchmarking, Observability & Cluster Systems (25)** — `lm-evaluation-harness`, `evalplus`, `SWE-bench`, `LiveCodeBench`, `inspect_ai`, `opencompass`, `phoenix`, `langfuse`, `ray`, `skypilot`, `xgrammar`, etc.

## Repository Layout

- [`registry/repos_200.json`](registry/repos_200.json) — Live GitHub-verified 200-repo registry (exact stars, language, license, `pushed_at`, Frontier Momentum Score, and verified branch links).
- [`registry/contributions.json`](registry/contributions.json) — Cumulative ledger of DCO-signed, CPU-verified contribution branches pushed across tracked repositories.
- [`registry/radar_summary.json`](registry/radar_summary.json) — Machine-readable domain rollup powering [`drmysore.github.io`](https://drmysore.github.io).
- [`docs/TOP_200_FRONTIER_AI_REPOS.md`](docs/TOP_200_FRONTIER_AI_REPOS.md) — Full 200-repository Markdown catalog grouped across all 8 domains.
- [`queue/daily_queue.json`](queue/daily_queue.json) — Domain-balanced next-day contribution queue ranked by Frontier Momentum Score.
- [`reports/`](reports/) — Daily engineering digests (`YYYY-MM-DD.md`).
- [`src/frontier_radar/`](src/frontier_radar/) — Live GitHub harvester (`discover.py`), daily queue & ledger updater (`daily_triage.py`), and catalog/report generator (`daily_digest.py`).

## Quickstart

```bash
pip install -e ".[dev]"
PYTHONPATH=src pytest -v
bash scripts/run_daily_radar.sh
```
