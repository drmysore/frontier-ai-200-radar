#!/usr/bin/env python3
"""Build a live 200-repository Frontier AI Radar using GitHub API via `gh`.

Seeds from the upstream parent repositories of local forks under
`/home/antigravity/drmysore/` (read-only) and supplements each of 8 categories
using `gh api search/repositories` sorted by stars for repos active in 2026.

Outputs:
  - data/radar.json
  - README.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

CATEGORIES: list[str] = [
    "LLM Inference",
    "GPU Kernels",
    "Speculative/Edge",
    "JEPA & World Models",
    "RLVR/Reasoning",
    "Frontier Architectures",
    "AI Agents",
    "Evaluation",
]

TARGET_PER_CATEGORY = 25
DEFAULT_LOCAL_ROOT = Path("/home/antigravity/drmysore")
DEFAULT_OWNER = "drmysore"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CARRY_FORWARD_PATH = REPO_ROOT / "data" / "radar.json"

SKIP_LOCAL_REPOS: set[str] = {
    "ami-world-models-hub",
    "drmysore.github.io",
    "frontier-ai-200-radar",
    "inference-frontier-2026",
    "jepa-frontier-research-2026",
}

# Explicit category assignment for the upstream parents of local forks.
LOCAL_FORK_CATEGORIES: dict[str, str] = {
    # LLM Inference
    "deepseek-ai/DeepInfer": "LLM Inference",
    "LMCache/LMCache": "LLM Inference",
    "kvcache-ai/Mooncake": "LLM Inference",
    "llm-d/llm-d": "LLM Inference",
    "ai-dynamo/nixl": "LLM Inference",
    "lightseekorg/tokenspeed": "LLM Inference",
    "Covex-Code/covex-neuron": "LLM Inference",
    "cloudflareresearch/infire": "LLM Inference",
    "FlashML-org/FreeToken": "LLM Inference",
    # GPU Kernels
    "Dao-AILab/flash-attention": "GPU Kernels",
    "deepseek-ai/FlashMLA": "GPU Kernels",
    "flashinfer-ai/flashinfer": "GPU Kernels",
    "tile-ai/tilelang": "GPU Kernels",
    # Speculative/Edge
    "sgl-project/SpecForge": "Speculative/Edge",
    "z-lab/dflash": "Speculative/Edge",
    "ggml-org/llama.cpp": "Speculative/Edge",
    "ml-explore/mlx-lm": "Speculative/Edge",
    "jundot/omlx": "Speculative/Edge",
    "incoai/splash": "Speculative/Edge",
    "drumih/turbo-fieldfare": "Speculative/Edge",
    "mizorewww/laya-mlx": "Speculative/Edge",
    "Niko1221/Strata": "Speculative/Edge",
    "JustVugg/colibri": "Speculative/Edge",
    "magnitudedev/magnitude": "Speculative/Edge",
    "jesdga95/basalt": "Speculative/Edge",
    "ashhart/TensorFold": "Speculative/Edge",
    "antirez/ds4": "Speculative/Edge",
    "FareedKhan-dev/kimi-k3-in-c": "Speculative/Edge",
    "0xShug0/audio.cpp": "Speculative/Edge",
    "FlashML-org/FreeVideo": "Speculative/Edge",
    # JEPA & World Models
    "facebookresearch/vjepa2": "JEPA & World Models",
    "MLO-lab/LeVJEPA": "JEPA & World Models",
    "lucas-maes/le-wm": "JEPA & World Models",
    "galilai-group/lejepa": "JEPA & World Models",
    "nicklashansen/tdmpc2": "JEPA & World Models",
    # RLVR/Reasoning
    "verl-project/verl": "RLVR/Reasoning",
    "huggingface/trl": "RLVR/Reasoning",
    "Farama-Foundation/Gymnasium": "RLVR/Reasoning",
    # Frontier Architectures
    "fla-org/flash-linear-attention": "Frontier Architectures",
    "lucidrains/titans-pytorch": "Frontier Architectures",
    "google-deepmind/gemma": "Frontier Architectures",
    # AI Agents
    "modelcontextprotocol/python-sdk": "AI Agents",
    # Evaluation
    "EleutherAI/lm-evaluation-harness": "Evaluation",
}

# Search queries per category (27 total queries <= 30/min GitHub search limit).
CATEGORY_SEARCH_QUERIES: dict[str, list[str]] = {
    "LLM Inference": [
        "topic:llm-inference pushed:>=2026-06-01 archived:false fork:false",
        'llm "inference and serving" pushed:>=2026-06-01 archived:false fork:false',
        'llm "inference engine" pushed:>=2026-06-01 archived:false fork:false',
    ],
    "GPU Kernels": [
        "topic:cuda-kernels pushed:>=2026-06-01 archived:false fork:false",
        'gpu "kernel library" pushed:>=2026-06-01 archived:false fork:false',
        "cutlass OR deepgemm OR thunderkittens OR sageattention OR liger-kernel pushed:>=2026-06-01 archived:false fork:false",
        '"language and compiler" gpu triton pushed:>=2026-01-01 archived:false fork:false',
    ],
    "Speculative/Edge": [
        '"speculative decoding" pushed:>=2026-06-01 archived:false fork:false',
        "topic:speculative-decoding pushed:>=2026-01-01 archived:false fork:false",
        '"on-device" llm inference pushed:>=2026-06-01 archived:false fork:false',
    ],
    "JEPA & World Models": [
        "jepa pushed:>=2026-01-01 archived:false fork:false",
        '"world model" pushed:>=2026-06-01 archived:false fork:false',
        "topic:world-model pushed:>=2026-01-01 archived:false fork:false",
    ],
    "RLVR/Reasoning": [
        "grpo OR rlvr pushed:>=2026-01-01 archived:false fork:false",
        '"post-training" llm rl pushed:>=2026-06-01 archived:false fork:false',
        "topic:rlhf pushed:>=2026-01-01 archived:false fork:false",
    ],
    "Frontier Architectures": [
        'mamba "state space" pushed:>=2026-01-01 archived:false fork:false',
        '"linear attention" pushed:>=2026-06-01 archived:false fork:false',
        '"diffusion language model" pushed:>=2026-06-01 archived:false fork:false',
        'rwkv OR "mixture-of-experts" pushed:>=2026-06-01 archived:false fork:false',
    ],
    "AI Agents": [
        "topic:ai-agents pushed:>=2026-06-01 archived:false fork:false",
        '"agent framework" llm pushed:>=2026-06-01 archived:false fork:false',
        "topic:mcp server pushed:>=2026-06-01 archived:false fork:false",
        "topic:agentic-ai pushed:>=2026-06-01 archived:false fork:false",
    ],
    "Evaluation": [
        "topic:llm-evaluation pushed:>=2026-06-01 archived:false fork:false",
        '"evaluation harness" llm pushed:>=2026-06-01 archived:false fork:false',
        '"llm evaluation" benchmark pushed:>=2026-06-01 archived:false fork:false',
    ],
}

# Filter out non-implementation lists, books, courses, unrelated hits, and model-weight dumps.
EXCLUDED_NAME_SUBSTRINGS = (
    "awesome",
    "roadmap",
    "course",
    "tutorial",
    "handbook",
    "cheatsheet",
    "interview",
    "uncensored",
    "abliterat",
    "survey",
    "reading-list",
    "prompts.chat",
    "papers-with",
    "guide",
    "book",
    "-skill",
    "tiny-flash",
    "diy-llm",
    "hands-on-",
    "agent_learning",
)

EXCLUDED_EXACT_REPOS: set[str] = {
    # Non-ML / wrong-topic keyword collisions
    "mamba-org/mamba",
    "aldostools/webman-mod",
    "gitleaks/gitleaks",
    "nocompiler-dev/h5i",
    "snailclimb/javaguide",
    "d4vinci/scrapling",
    "ruvnet/ruview",
    "morluto/rea",
    "heygen-com/hyperframes",
    "hemansnation/ai-engineer-headquarters",
    "algorithmicsuperintelligence/openevolve",
    "katanemo/plano",
    "bentoml/bentoml",
    "ray-project/ray",
    "vllm-project/vllm-omni",  # inference framework matched world-model query
    # Lists, guides, books, skills, tutorials
    "f/prompts.chat",
    "skyzh/tiny-llm",
    "patchy631/time-to-first-token",
    "sybil-solutions/inference-optimisation-skill",
    "xbtlin/ai-berkshire",
    "mukul975/anthropic-cybersecurity-skills",
    "dietrichgebert/ponytail",
    "affaan-m/ecc",
    "youyve/awesome-kernel-agent",
    "kcxain/awesome-llm4kernel",
    "liguodongiot/llm-action",
    "bojieli/ai-infra-book",
    "xlite-dev/leetcuda",
    "bbuf/how-to-optim-algorithm-in-cuda",
    "66ring/tiny-flash-attention",
    "adongwanai/agentguide",
    "walkinglabs/hands-on-modern-rl",
    "datawhalechina/diy-llm",
    "haozhe-xing/agent_learning",
    "leonxlnx/taste-skill",
    "juliusbrussee/caveman",
    "garrytan/gstack",
    "graphify-labs/graphify",
    "panniantong/agent-reach",
    # Belong in a different category or are non-eval tools
    "judgmentlabs/judgeval",
    "q00/ouroboros",
    "gepa-ai/gepa",
    "nousresearch/hermes-agent-self-evolution",
    "swe-agent/mini-swe-agent",
    "shibing624/medicalgpt",
    # Minor outliers spotted during manual table review
    "ruvnet/ruvector",
    "wildminder/ai-windows-whl",
    "arthurinruc/cutlass-notes",
    "ymcui/chinese-llama-alpaca-2",
    "docta-ai/docta",
    "exorust/torchleet",
    "datawhalechina/llms-from-scratch-cn",
    "smtorg/smt",
    "pangu-immortal/magicwx",
    "ebony-vinyl/dsh-our-free-model",
    "koala73/worldmonitor",
    "rohitg00/ai-engineering-from-scratch",
    "microsoft/ai-agents-for-beginners",
    "ai-job-search-dev/ai-job-search",
    "shanraisshan/claude-code-best-practice",
    "minglink/dsh-jailbreak-workflow",
    "mikutyan4/p-accept",
    "o2eg/prompt-and-agent-engineering",
    "gogs/gogs",
    "asgeirtj/system_prompts_leaks",
    "dazzleml/comfyui-triton-and-sageattention-installer",
}

EXCLUDED_DESC_PATTERNS = re.compile(
    r"("
    r"\bawesome list\b|\bcurated list\b|\bsurvey paper\b|\breading list\b|\broadmap\b|"
    r"\bagent skills?\b|\bskills for\b|\babliteration\b|\buncensored\b|"
    r"\bps3 console\b|\bpackage manager\b|\bstudy guide\b|\bpractical guide\b|"
    r"\b10-week\b|\bcheat ?sheet\b|\bleetcode\b|\binterview problems\b|"
    r"\binterview questions\b|\bpaper list\b|\bcollection of papers\b|"
    r"\blearning notes\b|\bopen-source book\b|\bcurriculum\b|\btutorial\b|"
    r"\breverse engineer\b|\bweb scraping\b|\bwifi signals\b|\bfind secrets\b|"
    r"\bfrom scratch\b|\bbest practice|\bfor beginners\b|\b18 lessons\b|"
    r"面试题|开源书稿|开发指南|学习笔记|教程|技术原理以及实战经验|破甲"
    r")",
    re.IGNORECASE,
)


def run_gh_api(
    endpoint: str,
    *,
    method: str = "GET",
    fields: dict[str, str] | None = None,
    max_retries: int = 5,
    rate_limit_skips: list[str] | None = None,
) -> dict:
    cmd = ["gh", "api", endpoint]
    if method != "GET":
        cmd.extend(["-X", method])
    if fields:
        for k, v in fields.items():
            cmd.extend(["-f", f"{k}={v}"])

    delay = 3.0
    for attempt in range(1, max_retries + 1):
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode == 0:
            return json.loads(proc.stdout)

        stderr = (proc.stderr or "").strip()
        stdout = (proc.stdout or "").strip()
        combined = f"{stderr} {stdout}".lower()
        is_rate_limit = any(
            tok in combined
            for tok in ("rate limit", "secondary rate limit", "429", "403", "abuse detection")
        )
        if is_rate_limit and attempt < max_retries:
            wait_s = min(delay * (2 ** (attempt - 1)), 65.0)
            msg = f"Rate limit on {endpoint} (attempt {attempt}/{max_retries}); sleeping {wait_s:.0f}s"
            print(f"[warn] {msg}", file=sys.stderr, flush=True)
            if rate_limit_skips is not None:
                rate_limit_skips.append(msg)
            time.sleep(wait_s)
            continue

        raise RuntimeError(f"gh api failed ({proc.returncode}) for {endpoint}: {stderr or stdout}")

    raise RuntimeError(f"Exhausted retries for {endpoint}")


def check_rate_limit() -> dict:
    rl = run_gh_api("rate_limit")
    core = rl["resources"]["core"]
    search = rl["resources"]["search"]
    graphql = rl["resources"]["graphql"]
    print(
        f"[rate_limit] core={core['remaining']}/{core['limit']}, "
        f"search={search['remaining']}/{search['limit']} (reset={search['reset']}), "
        f"graphql={graphql['remaining']}/{graphql['limit']}",
        flush=True,
    )
    return rl


def wait_for_search_budget(min_remaining: int = 2, rate_limit_skips: list[str] | None = None) -> None:
    rl = run_gh_api("rate_limit")
    search = rl["resources"]["search"]
    if search["remaining"] < min_remaining:
        now = int(time.time())
        wait_s = max(5, int(search["reset"]) - now + 2)
        msg = f"Search budget low ({search['remaining']} left); waiting {wait_s}s for reset"
        print(f"[wait] {msg}", file=sys.stderr, flush=True)
        if rate_limit_skips is not None:
            rate_limit_skips.append(msg)
        time.sleep(wait_s)


def clean_description(desc: str | None, max_len: int = 180) -> str:
    if not desc:
        return ""
    one_line = " ".join(desc.replace("\r", " ").replace("\n", " ").split())
    if len(one_line) > max_len:
        cut = one_line[: max_len - 3].rsplit(" ", 1)[0]
        return f"{cut}..."
    return one_line


def is_active_2026(created_at: str, pushed_at: str) -> bool:
    return (pushed_at >= "2026-01-01") or (created_at >= "2026-01-01")


def is_high_signal_candidate(item: dict) -> bool:
    full_name = item.get("full_name") or ""
    if not full_name or "/" not in full_name:
        return False
    lower_name = full_name.lower()
    if lower_name in EXCLUDED_EXACT_REPOS:
        return False
    owner, repo = lower_name.split("/", 1)
    if owner == DEFAULT_OWNER.lower():
        return False
    if any(tok in repo for tok in EXCLUDED_NAME_SUBSTRINGS):
        return False
    if item.get("archived") or item.get("fork") or item.get("disabled"):
        return False
    desc = clean_description(item.get("description"))
    if not desc:
        return False
    if EXCLUDED_DESC_PATTERNS.search(desc):
        return False
    created = (item.get("created_at") or "")[:10]
    pushed = (item.get("pushed_at") or "")[:10]
    if not is_active_2026(created, pushed):
        return False
    if int(item.get("stargazers_count") or 0) < 50:
        return False
    return True


def discover_local_fork_upstreams(local_root: Path, owner: str, rate_limit_skips: list[str]) -> list[dict]:
    if not local_root.is_dir():
        print(f"[warn] Local root {local_root} not found; skipping fork seeding", file=sys.stderr)
        return []

    repo_dirs = sorted(
        d
        for d in os.listdir(local_root)
        if os.path.isdir(local_root / d) and d not in SKIP_LOCAL_REPOS and not d.startswith(".")
    )
    if not repo_dirs:
        return []

    seeded: list[dict] = []
    batch_size = 40
    for start in range(0, len(repo_dirs), batch_size):
        batch = repo_dirs[start : start + batch_size]
        aliases = []
        for idx, name in enumerate(batch):
            safe_name = name.replace('"', "")
            aliases.append(
                f'r{idx}: repository(owner: "{owner}", name: "{safe_name}") {{ '
                "name isFork "
                "parent { nameWithOwner url stargazerCount createdAt pushedAt description isArchived } "
                "}"
            )
        query = "{ " + " ".join(aliases) + " }"
        resp = run_gh_api("graphql", method="POST", fields={"query": query}, rate_limit_skips=rate_limit_skips)
        data = resp.get("data") or {}
        for idx, name in enumerate(batch):
            node = data.get(f"r{idx}")
            if not node or not node.get("isFork") or not node.get("parent"):
                continue
            parent = node["parent"]
            if parent.get("isArchived"):
                continue
            full_name = parent["nameWithOwner"]
            created = (parent.get("createdAt") or "")[:10]
            pushed = (parent.get("pushedAt") or "")[:10]
            if not is_active_2026(created, pushed):
                print(f"[skip] local fork upstream inactive before 2026: {full_name}", flush=True)
                continue
            category = LOCAL_FORK_CATEGORIES.get(full_name)
            if not category:
                category = infer_category(full_name, parent.get("description") or "")
            seeded.append(
                {
                    "name": full_name,
                    "url": parent["url"],
                    "stars": int(parent["stargazerCount"]),
                    "created_at": created,
                    "pushed_at": pushed,
                    "category": category,
                    "description": clean_description(parent.get("description")),
                    "seeded_from_local_fork": True,
                }
            )
    return seeded


def infer_category(full_name: str, desc: str) -> str:
    text = f"{full_name} {desc}".lower()
    if any(k in text for k in ("jepa", "world model", "td-mpc", "dreamer")):
        return "JEPA & World Models"
    if any(k in text for k in ("speculat", "dflash", "mlx", "ggml", "llama.cpp", "edge", "on-device")):
        return "Speculative/Edge"
    if any(k in text for k in ("kernel", "flashmla", "flash-attention", "flashinfer", "tilelang", "triton", "cutlass")):
        return "GPU Kernels"
    if any(k in text for k in ("verl", "rlvr", "grpo", "trl", "reinforcement learning")):
        return "RLVR/Reasoning"
    if any(k in text for k in ("eval", "benchmark", "harness")):
        return "Evaluation"
    if any(k in text for k in ("mcp", "agent")):
        return "AI Agents"
    if any(k in text for k in ("mamba", "linear attention", "titans", "gemma", "rwkv", "moe")):
        return "Frontier Architectures"
    return "LLM Inference"


def search_repositories(
    query: str,
    *,
    per_page: int = 30,
    rate_limit_skips: list[str],
) -> list[dict]:
    encoded = urllib.parse.quote(query, safe="")
    endpoint = f"search/repositories?q={encoded}&sort=stars&order=desc&per_page={per_page}"
    resp = run_gh_api(endpoint, rate_limit_skips=rate_limit_skips)
    return resp.get("items") or []


def carry_forward_seeded_repos(
    carry_forward_path: Path,
    rate_limit_skips: list[str],
    notes: list[str],
) -> list[dict]:
    if not carry_forward_path.is_file():
        msg = f"Carry-forward file {carry_forward_path} not found; no seeded repos carried forward"
        print(f"[warn] {msg}", file=sys.stderr, flush=True)
        notes.append(msg)
        return []

    try:
        payload = json.loads(carry_forward_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        msg = f"Failed to read carry-forward file {carry_forward_path}: {exc}"
        print(f"[warn] {msg}", file=sys.stderr, flush=True)
        notes.append(msg)
        return []

    repos = payload.get("repos") if isinstance(payload, dict) else None
    if not isinstance(repos, list):
        msg = f"Invalid carry-forward file {carry_forward_path}: missing 'repos' list"
        print(f"[warn] {msg}", file=sys.stderr, flush=True)
        notes.append(msg)
        return []

    carried: list[dict] = []
    for entry in repos:
        if not isinstance(entry, dict) or entry.get("seeded_from_local_fork") is not True:
            continue
        full_name = entry.get("name") or ""
        if not isinstance(full_name, str) or "/" not in full_name:
            continue
        category = entry.get("category")
        if category not in CATEGORIES:
            category = LOCAL_FORK_CATEGORIES.get(full_name) or infer_category(
                full_name, entry.get("description") or ""
            )

        fallback_entry = {
            "name": full_name,
            "url": entry.get("url") or f"https://github.com/{full_name}",
            "stars": int(entry.get("stars") or 0),
            "created_at": (entry.get("created_at") or "")[:10],
            "pushed_at": (entry.get("pushed_at") or "")[:10],
            "category": category,
            "description": clean_description(entry.get("description")),
            "seeded_from_local_fork": True,
        }

        endpoint = f"repos/{urllib.parse.quote(full_name, safe='/')}"
        try:
            live = run_gh_api(endpoint, rate_limit_skips=rate_limit_skips)
            if not isinstance(live, dict):
                raise ValueError("Unexpected non-dict API response")
            refreshed_name = live.get("full_name") or full_name
            stars = (
                int(live["stargazers_count"])
                if live.get("stargazers_count") is not None
                else fallback_entry["stars"]
            )
            description = (
                clean_description(live["description"])
                if "description" in live
                else fallback_entry["description"]
            )
            carried.append(
                {
                    "name": refreshed_name,
                    "url": live.get("html_url") or fallback_entry["url"],
                    "stars": stars,
                    "created_at": (live.get("created_at") or fallback_entry["created_at"])[:10],
                    "pushed_at": (live.get("pushed_at") or fallback_entry["pushed_at"])[:10],
                    "category": category,
                    "description": description,
                    "seeded_from_local_fork": True,
                }
            )
        except Exception as exc:
            msg = f"Carry-forward refresh failed for {full_name}: {exc}; keeping existing entry"
            print(f"[warn] {msg}", file=sys.stderr, flush=True)
            notes.append(msg)
            carried.append(fallback_entry)

    return carried


def build_dataset(
    local_root: Path,
    target_per_cat: int,
    carry_forward_from: Path | None = DEFAULT_CARRY_FORWARD_PATH,
) -> tuple[dict, list[str]]:
    rate_limit_skips: list[str] = []
    errors: list[str] = []

    check_rate_limit()
    if local_root.is_dir():
        seeded = discover_local_fork_upstreams(local_root, DEFAULT_OWNER, rate_limit_skips)
        print(f"[seed] Discovered {len(seeded)} active upstream repos from local forks", flush=True)
    elif carry_forward_from is not None:
        print(
            f"[warn] Local root {local_root} not found; carrying forward seeded repos from {carry_forward_from}",
            file=sys.stderr,
        )
        seeded = carry_forward_seeded_repos(carry_forward_from, rate_limit_skips, errors)
        print(f"[seed] Carried forward {len(seeded)} seeded repos from {carry_forward_from}", flush=True)
    else:
        print(f"[warn] Local root {local_root} not found; skipping fork seeding", file=sys.stderr)
        seeded = []
        print("[seed] Discovered 0 active upstream repos from local forks", flush=True)

    seen: set[str] = set()
    by_category: dict[str, list[dict]] = {cat: [] for cat in CATEGORIES}

    for entry in sorted(seeded, key=lambda r: r["stars"], reverse=True):
        key = entry["name"].lower()
        if key in seen:
            continue
        seen.add(key)
        by_category[entry["category"]].append(entry)

    search_calls = 0
    for cat in CATEGORIES:
        needed = target_per_cat - len(by_category[cat])
        if needed <= 0:
            print(f"[cat] {cat}: already has {len(by_category[cat])} seeded repos", flush=True)
            continue

        queries = CATEGORY_SEARCH_QUERIES[cat]
        candidates: dict[str, dict] = {}
        for q in queries:
            if search_calls > 0 and search_calls % 24 == 0:
                wait_for_search_budget(min_remaining=6, rate_limit_skips=rate_limit_skips)
            try:
                items = search_repositories(q, per_page=30, rate_limit_skips=rate_limit_skips)
                search_calls += 1
                time.sleep(2.1)
            except Exception as exc:
                msg = f"Search error for [{cat}] query={q!r}: {exc}"
                print(f"[error] {msg}", file=sys.stderr, flush=True)
                errors.append(msg)
                continue

            for item in items:
                full_name = item.get("full_name") or ""
                key = full_name.lower()
                if key in seen or key in candidates:
                    continue
                if not is_high_signal_candidate(item):
                    continue
                candidates[key] = {
                    "name": full_name,
                    "url": item["html_url"],
                    "stars": int(item["stargazers_count"]),
                    "created_at": (item.get("created_at") or "")[:10],
                    "pushed_at": (item.get("pushed_at") or "")[:10],
                    "category": cat,
                    "description": clean_description(item.get("description")),
                    "seeded_from_local_fork": False,
                }

        ranked = sorted(candidates.values(), key=lambda r: r["stars"], reverse=True)
        added = 0
        for entry in ranked:
            if len(by_category[cat]) >= target_per_cat:
                break
            key = entry["name"].lower()
            if key in seen:
                continue
            seen.add(key)
            by_category[cat].append(entry)
            added += 1

        print(
            f"[cat] {cat}: +{added} from search -> total {len(by_category[cat])} "
            f"(pool={len(candidates)})",
            flush=True,
        )

    repos: list[dict] = []
    for cat in CATEGORIES:
        cat_repos = sorted(by_category[cat], key=lambda r: (-r["stars"], r["name"].lower()))
        repos.extend(cat_repos)

    fetched_at = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    dataset = {
        "fetched_at": fetched_at,
        "total_repos": len(repos),
        "categories": CATEGORIES,
        "repos": repos,
    }
    return dataset, rate_limit_skips + errors


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def render_readme(dataset: dict) -> str:
    fetched_at = dataset["fetched_at"]
    fetch_date = fetched_at[:10]
    repos = dataset["repos"]
    total = dataset["total_repos"]
    seeded_total = sum(1 for r in repos if r["seeded_from_local_fork"])

    by_cat: dict[str, list[dict]] = {cat: [] for cat in dataset["categories"]}
    for r in repos:
        by_cat[r["category"]].append(r)

    lines: list[str] = [
        "# frontier-ai-200-radar",
        "",
        "Live 200-repository Frontier AI Radar tracking active 2026 repositories across 8 domains. "
        "Seeded from the upstream parents of local forks under `drmysore/*` and supplemented live "
        "via the GitHub Search API sorted by stars.",
        "",
        f"- **Last fetched:** `{fetched_at}` ({fetch_date})",
        f"- **Total unique repositories:** `{total}` (`{seeded_total}` seeded from local forks, `{total - seeded_total}` from live GitHub search)",
        "- **Dataset:** [`data/radar.json`](data/radar.json)",
        "- **Generator:** [`scripts/build_radar.py`](scripts/build_radar.py)",
        "",
        "## Category Summary",
        "",
        "| Category | Total | Local Fork Seeds | Top Repo (Stars) |",
        "| --- | ---: | ---: | --- |",
    ]

    for cat in dataset["categories"]:
        items = sorted(by_cat[cat], key=lambda r: (-r["stars"], r["name"].lower()))
        seeds = sum(1 for r in items if r["seeded_from_local_fork"])
        if items:
            top = items[0]
            top_cell = f"[{top['name']}]({top['url']}) ({top['stars']:,})"
        else:
            top_cell = "—"
        anchor = re.sub(r"[^a-z0-9\- ]", "", cat.lower()).replace(" ", "-")
        lines.append(f"| [{cat}](#{anchor}) | {len(items)} | {seeds} | {top_cell} |")

    lines.append("")

    for cat in dataset["categories"]:
        items = sorted(by_cat[cat], key=lambda r: (-r["stars"], r["name"].lower()))
        lines.extend(
            [
                f"## {cat}",
                "",
                "| # | Repository | Stars | Created | Pushed | Source | Description |",
                "| ---: | --- | ---: | :---: | :---: | :---: | --- |",
            ]
        )
        for idx, r in enumerate(items, start=1):
            src = "local fork" if r["seeded_from_local_fork"] else "search"
            desc = escape_md(r["description"]) if r["description"] else "—"
            lines.append(
                f"| {idx} | [{r['name']}]({r['url']}) | {r['stars']:,} | "
                f"{r['created_at']} | {r['pushed_at']} | {src} | {desc} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build live Frontier AI 200 Radar")
    parser.add_argument("--local-root", type=Path, default=DEFAULT_LOCAL_ROOT)
    parser.add_argument("--target-per-category", type=int, default=TARGET_PER_CATEGORY)
    parser.add_argument("--carry-forward-from", type=Path, default=DEFAULT_CARRY_FORWARD_PATH)
    args = parser.parse_args()

    t0 = time.monotonic()
    dataset, notes = build_dataset(
        args.local_root,
        args.target_per_category,
        carry_forward_from=args.carry_forward_from,
    )

    data_dir = REPO_ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    radar_path = data_dir / "radar.json"
    readme_path = REPO_ROOT / "README.md"

    radar_path.write_text(json.dumps(dataset, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    readme_path.write_text(render_readme(dataset), encoding="utf-8")

    elapsed = time.monotonic() - t0
    print(f"[done] Wrote {radar_path} and {readme_path} ({dataset['total_repos']} repos) in {elapsed:.1f}s")
    if notes:
        print(f"[notes] {len(notes)} rate-limit/error note(s):", file=sys.stderr)
        for n in notes:
            print(f"  - {n}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
