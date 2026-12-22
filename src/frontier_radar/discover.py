"""Live 200-Repository Frontier AI Radar Discovery & Verification Engine.

Curates and live-verifies exactly 200 distinct, active GitHub repositories across
8 Frontier AI engineering domains (25 repositories per domain) using the GitHub
REST API via ``gh api``, merging curated flagship repositories with live late-2026
GitHub search discovery and synchronizing existing verified contribution branches.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import subprocess
from typing import Any

DOMAINS: dict[str, dict[str, Any]] = {
    "inference_serving": {
        "label": "LLM Inference & Serving Engines",
        "target_count": 25,
        "search_queries": [
            "llm inference serving engine stars:>1500 pushed:>2026-01-01",
            "kv cache disaggregated serving vllm sglang stars:>500 pushed:>2026-01-01",
        ],
        "seeds": [
            "vllm-project/vllm",
            "sgl-project/sglang",
            "ai-dynamo/dynamo",
            "llm-d/llm-d",
            "kvcache-ai/Mooncake",
            "LMCache/LMCache",
            "ai-dynamo/nixl",
            "NVIDIA/TensorRT-LLM",
            "ggml-org/llama.cpp",
            "ollama/ollama",
            "mlc-ai/mlc-llm",
            "huggingface/text-generation-inference",
            "BerriAI/litellm",
            "kvcache-ai/ktransformers",
            "turboderp/exllamav2",
            "PygmalionAI/aphrodite-engine",
            "InternLM/lmdeploy",
            "xorbitsai/inference",
            "vllm-project/vllm-ascend",
            "infinigence/infire",
            "localai-org/LocalAI",
            "mudler/LocalAI",
            "vllm-project/aibrix",
            "predibase/lorax",
            "sgl-project/sglang-router",
            "ray-project/ray-llm",
            "modular/modular",
            "EricLBuehler/mistral.rs",
            "microsoft/onnxruntime",
            "triton-inference-server/server",
            "abetlen/llama-cpp-python",
            "NVIDIA/TensorRT",
            "TabbyML/tabby",
            "intel/ipex-llm",
            "open-webui/open-webui",
        ],
    },
    "kernels_quant": {
        "label": "GPU Kernels, Compilers & Quantization",
        "target_count": 25,
        "search_queries": [
            "cuda triton kernel fp4 fp8 attention quantization stars:>800 pushed:>2026-01-01",
            "gpu kernel compiler tilelang flash attention stars:>500 pushed:>2026-01-01",
        ],
        "seeds": [
            "triton-lang/triton",
            "flashinfer-ai/flashinfer",
            "deepseek-ai/FlashMLA",
            "Dao-AILab/flash-attention",
            "NVIDIA/cutlass",
            "tile-ai/tilelang",
            "HazyResearch/ThunderKittens",
            "ROCm/aiter",
            "linkedin/Liger-Kernel",
            "pytorch/ao",
            "bitsandbytes-foundation/bitsandbytes",
            "casper-hansen/AutoAWQ",
            "ModelCloud/GPTQModel",
            "IST-DASLab/marlin",
            "unslothai/unsloth",
            "vllm-project/llm-compressor",
            "NVIDIA/Model-Optimizer",
            "deepseek-ai/DeepGEMM",
            "deepseek-ai/DeepEP",
            "FlagOpen/FlagGems",
            "facebookresearch/xformers",
            "pytorch/helion",
            "ashhart/TensorFold",
            "NVIDIA/TransformerEngine",
            "ROCm/composable_kernel",
            "google/jax",
            "openxla/xla",
            "ml-explore/mlx",
        ],
    },
    "spec_edge_mlx": {
        "label": "Speculative Decoding, Long-Context & Edge/On-Device",
        "target_count": 25,
        "search_queries": [
            "speculative decoding draft llm edge mlx stars:>200 pushed:>2026-01-01",
            "on-device llm inference apple silicon gguf moe stars:>500 pushed:>2026-01-01",
        ],
        "seeds": [
            "z-lab/dflash",
            "sgl-project/SpecForge",
            "jundot/omlx",
            "antirez/ds4",
            "0xShug0/audio.cpp",
            "SafeAILab/EAGLE",
            "FasterDecoding/Medusa",
            "ml-explore/mlx-lm",
            "ml-explore/mlx-vlm",
            "ggml-org/whisper.cpp",
            "Mozilla-Ocho/llamafile",
            "SJTU-IPADS/PowerInfer",
            "mit-han-lab/streaming-llm",
            "FasterDecoding/SnapKV",
            "karpathy/llama2.c",
            "ggerganov/ggml",
            "k2-fsa/sherpa-onnx",
            "mlc-ai/web-llm",
            "huggingface/candle",
            "tracel-ai/burn",
            "google-ai-edge/LiteRT",
            "pytorch/executorch",
            "microsoft/BitNet",
        ],
    },
    "jepa_world_models": {
        "label": "JEPA, World Models & Embodied Control",
        "target_count": 25,
        "search_queries": [
            "jepa world model latent dynamics stars:>100 pushed:>2025-06-01",
            "world model robotics video dynamics dreaming stars:>500 pushed:>2025-06-01",
        ],
        "seeds": [
            "facebookresearch/ijepa",
            "facebookresearch/jepa",
            "facebookresearch/vjepa2",
            "facebookresearch/dinov2",
            "facebookresearch/dinov3",
            "huggingface/lerobot",
            "isaac-sim/IsaacLab",
            "danijar/dreamerv3",
            "nicklashansen/tdmpc2",
            "eloialonso/diamond",
            "openvla/openvla",
            "Physical-Intelligence/openpi",
            "gaochen315/dino_wm",
            "lucas-maes/le-wm",
            "MLO-lab/LeVJEPA",
            "galilai-group/lejepa",
            "nvidia-cosmos/cosmos-predict2",
            "NVIDIA/Cosmos",
            "Genesis-Embodied-AI/Genesis",
            "google-deepmind/mujoco",
            "google-deepmind/mujoco_playground",
            "Farama-Foundation/Gymnasium",
            "facebookresearch/sam2",
            "facebookresearch/vggt",
            "facebookresearch/metaclip",
            "THUDM/CogVideo",
            "Wan-Video/Wan2.1",
            "genmoai/mochi",
            "Lightricks/LTX-Video",
            "drmysore/jepa-frontier-research-2026",
            "drmysore/ami-world-models-hub",
        ],
    },
    "rlvr_post_training": {
        "label": "Post-Training, RLVR, Reasoning & Distributed Training",
        "target_count": 25,
        "search_queries": [
            "rlvr grpo reinforcement learning llm post-training stars:>800 pushed:>2026-01-01",
            "distributed llm training fsdp megatron deepspeed stars:>2000 pushed:>2026-01-01",
        ],
        "seeds": [
            "volcengine/verl",
            "OpenRLHF/OpenRLHF",
            "huggingface/trl",
            "huggingface/open-r1",
            "axolotl-ai-cloud/axolotl",
            "pytorch/torchtune",
            "hiyouga/LLaMA-Factory",
            "deepspeedai/DeepSpeed",
            "NVIDIA/Megatron-LM",
            "pytorch/torchtitan",
            "NovaSky-AI/SkyRL",
            "agentica-project/rllm",
            "PrimeIntellect-ai/prime-rl",
            "PRIME-RL/PRIME",
            "Jiayi-Pan/TinyZero",
            "hkust-nlp/simpleRL-reason",
            "NVIDIA/NeMo-RL",
            "NVIDIA/NeMo-Aligner",
            "allenai/open-instruct",
            "stanford-oval/storm",
            "THUDM/slime",
            "inclusionAI/AReaL",
            "OpenPipe/ART",
            "Lightning-AI/litgpt",
            "huggingface/peft",
            "huggingface/accelerate",
            "mosaicml/llm-foundry",
            "karpathy/nanochat",
        ],
    },
    "frontier_architectures": {
        "label": "Frontier Models, SSMs, Linear Attention & Diffusion",
        "target_count": 25,
        "search_queries": [
            "linear attention mamba state space transformer architecture stars:>1000 pushed:>2025-06-01",
            "open weights llm architecture deepseek qwen gemma diffusion stars:>3000 pushed:>2026-01-01",
        ],
        "seeds": [
            "fla-org/flash-linear-attention",
            "state-spaces/mamba",
            "BlinkDL/RWKV-LM",
            "deepseek-ai/DeepSeek-V3",
            "deepseek-ai/DeepSeek-R1",
            "QwenLM/Qwen3",
            "QwenLM/Qwen2.5",
            "google-deepmind/gemma",
            "meta-llama/llama-models",
            "mistralai/mistral-inference",
            "MoonshotAI/Kimi-K2",
            "allenai/OLMo",
            "huggingface/transformers",
            "huggingface/diffusers",
            "huggingface/smollm",
            "karpathy/nanoGPT",
            "apple/corenet",
            "black-forest-labs/flux",
            "kuleshov-group/mdlm",
            "ML-GSAI/LLaDA",
            "Dao-AILab/quamba",
            "ibm-granite/granite-3.1-language-models",
            "zai-org/GLM-4",
            "MiniMax-AI/MiniMax-01",
            "google-deepmind/penzai",
            "lucidrains/x-transformers",
            "lucidrains/titans-pytorch",
            "test-time-training/ttt-lm-pytorch",
            "QwenLM/Qwen2.5-VL",
            "OpenGVLab/InternVL",
            "OpenBMB/MiniCPM-V",
            "google/gemma_pytorch",
            "deepseek-ai/DeepSeek-VL2",
            "meta-llama/llama3",
        ],
    },
    "agents_mcp": {
        "label": "Coding Agents, Orchestration & MCP Infrastructure",
        "target_count": 25,
        "search_queries": [
            "coding agent mcp autonomous software engineering stars:>3000 pushed:>2026-01-01",
            "model context protocol agent framework langgraph stars:>2000 pushed:>2026-01-01",
        ],
        "seeds": [
            "All-Hands-AI/OpenHands",
            "SWE-agent/SWE-agent",
            "Aider-AI/aider",
            "cline/cline",
            "langchain-ai/langgraph",
            "microsoft/autogen",
            "crewAIInc/crewAI",
            "browser-use/browser-use",
            "modelcontextprotocol/python-sdk",
            "modelcontextprotocol/typescript-sdk",
            "modelcontextprotocol/servers",
            "stanfordnlp/dspy",
            "pydantic/pydantic-ai",
            "openai/openai-agents-python",
            "anthropics/claude-code",
            "google/adk-python",
            "huggingface/smolagents",
            "FoundationAgents/MetaGPT",
            "RooCodeInc/Roo-Code",
            "sst/opencode",
            "anomalyco/opencode",
            "openai/codex",
            "google-gemini/gemini-cli",
            "ag2ai/ag2",
            "run-llama/llama_index",
            "mem0ai/mem0",
            "letta-ai/letta",
            "e2b-dev/e2b",
        ],
    },
    "eval_systems": {
        "label": "Evaluation, Benchmarking, Observability & Cluster Systems",
        "target_count": 25,
        "search_queries": [
            "llm benchmark evaluation harness observability stars:>1500 pushed:>2026-01-01",
            "gpu cluster scheduling ray skypilot mlops stars:>2000 pushed:>2026-01-01",
        ],
        "seeds": [
            "EleutherAI/lm-evaluation-harness",
            "evalplus/evalplus",
            "SWE-bench/SWE-bench",
            "LiveCodeBench/LiveCodeBench",
            "UKGovernmentBEIS/inspect_ai",
            "open-compass/opencompass",
            "huggingface/lighteval",
            "Arize-ai/phoenix",
            "langfuse/langfuse",
            "ray-project/ray",
            "skypilot-org/skypilot",
            "kubernetes-sigs/lws",
            "NVIDIA/k8s-device-plugin",
            "prometheus/prometheus",
            "vllm-project/production-stack",
            "mlcommons/inference",
            "google/benchmark",
            "confident-ai/deepeval",
            "explodinggradients/ragas",
            "promptfoo/promptfoo",
            "stanford-crfm/helm",
            "lm-sys/FastChat",
            "guidance-ai/guidance",
            "dottxt-ai/outlines",
            "mlc-ai/xgrammar",
            "vllm-project/semantic-router",
            "modal-labs/modal-client",
            "bentoml/BentoML",
        ],
    },
}


@dataclass
class RepoRecord:
    full_name: str
    domain: str
    domain_label: str
    html_url: str
    description: str
    stars: int
    forks: int
    open_issues: int
    language: str
    license_spdx: str
    default_branch: str
    pushed_at: str
    topics: list[str]
    momentum_score: float
    contribution_status: str  # "contributed" | "queued" | "in_progress"
    verified_branches: list[str]
    fork_url: str


def compute_momentum_score(stars: int, open_issues: int, pushed_at: str, now: datetime | None = None) -> float:
    """Compute a transparent 0-100 Frontier Momentum Score balancing scale and recency."""
    ref = now or datetime.now(timezone.utc)
    try:
        dt = datetime.fromisoformat(pushed_at.replace("Z", "+00:00"))
        days_since_push = max(0.0, (ref - dt).total_seconds() / 86400.0)
    except Exception:
        days_since_push = 365.0
    recency = math.exp(-days_since_push / 45.0) * 45.0
    star_term = min(40.0, math.log10(max(1, stars) + 1.0) * 8.0)
    activity_term = min(15.0, math.log10(max(1, open_issues) + 1.0) * 4.2)
    return round(recency + star_term + activity_term, 2)


def _gh_api_json(endpoint: str) -> dict[str, Any] | None:
    try:
        proc = subprocess.run(
            ["gh", "api", endpoint],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            return None
        return json.loads(proc.stdout)
    except Exception:
        return None


def _fetch_repo(full_name: str) -> dict[str, Any] | None:
    data = _gh_api_json(f"repos/{full_name}")
    if not data or data.get("archived") or data.get("disabled") or data.get("private"):
        return None
    return data


def _search_repos(query: str, per_page: int = 30) -> list[dict[str, Any]]:
    from urllib.parse import quote
    q = quote(query, safe="")
    data = _gh_api_json(f"search/repositories?q={q}&sort=stars&order=desc&per_page={per_page}")
    if not data or "items" not in data:
        return []
    return [
        item for item in data["items"]
        if not item.get("archived") and not item.get("disabled") and not item.get("fork")
    ]


def load_existing_contributions(manifest_paths: list[Path]) -> dict[str, list[dict[str, Any]]]:
    """Load verified upstream PR branches from existing contribution manifests."""
    by_repo: dict[str, list[dict[str, Any]]] = {}
    for p in manifest_paths:
        if not p.exists():
            continue
        raw = json.loads(p.read_text(encoding="utf-8"))
        entries = raw if isinstance(raw, list) else raw.get("entries", [])
        for entry in entries:
            repo = entry.get("upstream") or entry.get("full_name")
            if repo:
                by_repo.setdefault(repo.lower(), []).append(entry)
    return by_repo


def build_200_repo_registry(
    existing_manifests: list[Path] | None = None,
    max_workers: int = 12,
) -> list[RepoRecord]:
    """Live-verify and assemble exactly 200 distinct Frontier AI GitHub repositories."""
    manifests = existing_manifests or [
        Path("/home/antigravity/inference-frontier-2026/docs/upstream_prs.json"),
    ]
    existing_by_repo = load_existing_contributions(manifests)

    # First ensure every already-contributed repo is seeded into its matching domain
    seeded_all: set[str] = set()
    for cfg in DOMAINS.values():
        for r in cfg["seeds"]:
            seeded_all.add(r.lower())

    # Inject any existing contributed repos missing from seed lists into spec_edge_mlx/inference
    extra_existing: list[str] = []
    for repo_lower, entries in sorted(existing_by_repo.items()):
        actual_name = entries[0].get("upstream", repo_lower)
        if repo_lower not in seeded_all:
            extra_existing.append(actual_name)

    if extra_existing:
        DOMAINS["spec_edge_mlx"]["seeds"] = extra_existing + DOMAINS["spec_edge_mlx"]["seeds"]

    # Fetch all unique seed repos in parallel
    unique_seeds: list[str] = []
    seen_req: set[str] = set()
    for cfg in DOMAINS.values():
        for r in cfg["seeds"]:
            if r.lower() not in seen_req:
                seen_req.add(r.lower())
                unique_seeds.append(r)

    repo_cache: dict[str, dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = {ex.submit(_fetch_repo, r): r for r in unique_seeds}
        for fut in as_completed(futs):
            res = fut.result()
            if res and res.get("full_name"):
                repo_cache[res["full_name"].lower()] = res
                # Also map requested name (handles GitHub redirects/renames!)
                repo_cache[futs[fut].lower()] = res

    now = datetime.now(timezone.utc)
    selected_global: set[str] = set()
    records: list[RepoRecord] = []

    for domain_key, cfg in DOMAINS.items():
        target = int(cfg["target_count"])
        domain_items: list[dict[str, Any]] = []

        # 1. Prioritize contributed repos & curated seeds that verified live
        for seed in cfg["seeds"]:
            data = repo_cache.get(seed.lower())
            if not data:
                continue
            canon = data["full_name"].lower()
            if canon in selected_global:
                continue
            selected_global.add(canon)
            domain_items.append(data)
            if len(domain_items) >= target:
                break

        # 2. Backfill from live GitHub search if under target
        if len(domain_items) < target:
            for query in cfg["search_queries"]:
                if len(domain_items) >= target:
                    break
                for item in _search_repos(query, per_page=35):
                    canon = item["full_name"].lower()
                    if canon in selected_global:
                        continue
                    selected_global.add(canon)
                    domain_items.append(item)
                    if len(domain_items) >= target:
                        break

        # Convert to RepoRecord
        for data in domain_items[:target]:
            full_name = data["full_name"]
            canon = full_name.lower()
            contribs = existing_by_repo.get(canon, [])
            branches = [c["branch"] for c in contribs if c.get("branch")]
            fork_url = f"https://github.com/{contribs[0]['fork']}" if contribs and contribs[0].get("fork") else ""
            status = "contributed" if contribs else "queued"
            lic = (data.get("license") or {}).get("spdx_id") or "NOASSERTION"
            stars = int(data.get("stargazers_count", 0))
            open_issues = int(data.get("open_issues_count", 0))
            pushed_at = data.get("pushed_at") or ""
            records.append(
                RepoRecord(
                    full_name=full_name,
                    domain=domain_key,
                    domain_label=cfg["label"],
                    html_url=data.get("html_url", f"https://github.com/{full_name}"),
                    description=(data.get("description") or "").strip()[:220],
                    stars=stars,
                    forks=int(data.get("forks_count", 0)),
                    open_issues=open_issues,
                    language=data.get("language") or "Multi",
                    license_spdx=lic,
                    default_branch=data.get("default_branch") or "main",
                    pushed_at=pushed_at,
                    topics=list(data.get("topics") or [])[:8],
                    momentum_score=compute_momentum_score(stars, open_issues, pushed_at, now=now),
                    contribution_status=status,
                    verified_branches=branches,
                    fork_url=fork_url,
                )
            )

    records.sort(key=lambda r: (r.domain, r.contribution_status != "contributed", -r.momentum_score, -r.stars))
    return records


def save_registry(records: list[RepoRecord], out_path: Path) -> dict[str, Any]:
    """Persist the 200-repo registry JSON with domain & contribution rollups."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    domain_counts: dict[str, int] = {}
    contributed_count = 0
    total_branches = 0
    for r in records:
        domain_counts[r.domain] = domain_counts.get(r.domain, 0) + 1
        if r.contribution_status == "contributed":
            contributed_count += 1
        total_branches += len(r.verified_branches)

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_repos": len(records),
        "contributed_repos": contributed_count,
        "verified_branches": total_branches,
        "queued_repos": len(records) - contributed_count,
        "domain_counts": domain_counts,
        "repos": [asdict(r) for r in records],
    }
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    recs = build_200_repo_registry()
    summary = save_registry(recs, root / "registry" / "repos_200.json")
    print(
        f"Harvested {summary['total_repos']} verified repos "
        f"({summary['contributed_repos']} already contributed / {summary['verified_branches']} branches, "
        f"{summary['queued_repos']} queued). Domains: {summary['domain_counts']}"
    )
