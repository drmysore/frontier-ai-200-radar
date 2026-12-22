"""Daily Contribution Queue, Issue Triage & Wave Tracker for the 200-Repo Radar.

Deterministically selects balanced daily batches across domains (prioritizing
highest Frontier Momentum Score among queued repositories), fetches live
candidate issues via ``gh api``, and records verified DCO-signed contribution
branches into ``registry/contributions.json`` and ``registry/repos_200.json``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
from typing import Any


@dataclass
class ContributionEntry:
    upstream: str
    fork: str
    base: str
    branch: str
    title: str
    domain: str
    wave: str
    date: str
    verification: str
    files_changed: list[str]
    issue: str = ""
    body: str = ""


def load_registry(registry_path: Path) -> dict[str, Any]:
    return json.loads(registry_path.read_text(encoding="utf-8"))


def select_daily_batch(
    registry: dict[str, Any],
    batch_size: int = 6,
    preferred_domains: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Select a domain-balanced batch of highest-momentum queued repositories.

    Uses round-robin selection across domains ordered by highest-momentum queued
    repo so every daily wave spans Inference, JEPA/World Models, Kernels, RLVR,
    and Agents rather than saturating a single category.
    """
    if batch_size <= 0:
        raise ValueError("batch_size must be positive")

    queued = [r for r in registry.get("repos", []) if r.get("contribution_status") == "queued"]
    by_domain: dict[str, list[dict[str, Any]]] = {}
    for r in queued:
        by_domain.setdefault(r["domain"], []).append(r)
    for dom in by_domain:
        by_domain[dom].sort(key=lambda r: (-float(r.get("momentum_score", 0.0)), -int(r.get("stars", 0))))

    if preferred_domains:
        domain_order = [d for d in preferred_domains if d in by_domain] + [
            d for d in sorted(by_domain) if d not in preferred_domains
        ]
    else:
        domain_order = sorted(
            by_domain.keys(),
            key=lambda d: -float(by_domain[d][0].get("momentum_score", 0.0)),
        )

    selected: list[dict[str, Any]] = []
    idx = 0
    while len(selected) < batch_size and any(by_domain.values()):
        dom = domain_order[idx % len(domain_order)]
        idx += 1
        if by_domain[dom]:
            selected.append(by_domain[dom].pop(0))
        if idx > batch_size * max(1, len(domain_order)) + 20:
            break
    return selected


def record_contributions(
    registry_path: Path,
    contributions_path: Path,
    new_entries: list[ContributionEntry],
) -> dict[str, Any]:
    """Merge new verified contributions into contributions.json and update repos_200.json."""
    existing: list[dict[str, Any]] = []
    if contributions_path.exists():
        raw = json.loads(contributions_path.read_text(encoding="utf-8"))
        existing = raw if isinstance(raw, list) else raw.get("entries", [])

    seen_keys = {(e["upstream"].lower(), e["branch"]) for e in existing}
    for entry in new_entries:
        key = (entry.upstream.lower(), entry.branch)
        if key not in seen_keys:
            existing.append(asdict(entry))
            seen_keys.add(key)

    contributions_path.parent.mkdir(parents=True, exist_ok=True)
    contributions_path.write_text(json.dumps(existing, indent=2) + "\n", encoding="utf-8")

    # Sync registry status
    registry = load_registry(registry_path)
    by_repo: dict[str, list[dict[str, Any]]] = {}
    for e in existing:
        by_repo.setdefault(e["upstream"].lower(), []).append(e)

    contributed = 0
    total_branches = 0
    for r in registry["repos"]:
        matches = by_repo.get(r["full_name"].lower(), [])
        branches = list(dict.fromkeys(list(r.get("verified_branches", [])) + [m["branch"] for m in matches]))
        if branches:
            r["contribution_status"] = "contributed"
            r["verified_branches"] = branches
            if not r.get("fork_url") and matches:
                r["fork_url"] = f"https://github.com/{matches[0]['fork']}"
        if r["contribution_status"] == "contributed":
            contributed += 1
        total_branches += len(r.get("verified_branches", []))

    registry["updated_at"] = datetime.now(timezone.utc).isoformat()
    registry["contributed_repos"] = contributed
    registry["verified_branches"] = total_branches
    registry["queued_repos"] = len(registry["repos"]) - contributed
    registry_path.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
    return registry


def fetch_candidate_issues(full_name: str, limit: int = 5) -> list[dict[str, Any]]:
    """Query recent non-PR open issues for a target repository via gh api."""
    try:
        proc = subprocess.run(
            ["gh", "api", f"repos/{full_name}/issues?state=open&per_page={limit * 2}&sort=updated"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            return []
        raw = json.loads(proc.stdout)
        issues = [i for i in raw if "pull_request" not in i][:limit]
        return [
            {
                "number": i["number"],
                "title": i["title"],
                "html_url": i["html_url"],
                "labels": [lb["name"] for lb in i.get("labels", [])],
                "updated_at": i.get("updated_at", ""),
            }
            for i in issues
        ]
    except Exception:
        return []


def save_daily_queue(
    registry_path: Path,
    queue_path: Path,
    batch_size: int = 6,
    day_label: str | None = None,
    preferred_domains: list[str] | None = None,
) -> dict[str, Any]:
    """Generate and persist the next daily contribution queue."""
    reg = load_registry(registry_path)
    batch = select_daily_batch(reg, batch_size=batch_size, preferred_domains=preferred_domains)
    date_str = day_label or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    payload = {
        "date": date_str,
        "batch_size": len(batch),
        "remaining_queued": reg.get("queued_repos", 0),
        "contributed_repos": reg.get("contributed_repos", 0),
        "verified_branches": reg.get("verified_branches", 0),
        "targets": [
            {
                "full_name": r["full_name"],
                "domain": r["domain"],
                "domain_label": r["domain_label"],
                "stars": r["stars"],
                "language": r["language"],
                "momentum_score": r["momentum_score"],
                "default_branch": r["default_branch"],
                "html_url": r["html_url"],
            }
            for r in batch
        ],
    }
    queue_path.parent.mkdir(parents=True, exist_ok=True)
    queue_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload
