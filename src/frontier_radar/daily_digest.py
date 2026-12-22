"""Markdown Catalog, Daily Digest & Portfolio Summary Generator for the 200-Repo Radar."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

from frontier_radar.daily_triage import load_registry, select_daily_batch


def build_radar_summary(registry: dict[str, Any]) -> dict[str, Any]:
    """Compute per-domain rollups and top momentum metrics for dashboards/websites."""
    repos = registry.get("repos", [])
    domains: dict[str, dict[str, Any]] = {}
    for r in repos:
        d = r["domain"]
        slot = domains.setdefault(
            d,
            {
                "domain": d,
                "label": r["domain_label"],
                "total": 0,
                "contributed": 0,
                "queued": 0,
                "branches": 0,
                "total_stars": 0,
                "top_repo": r["full_name"],
                "top_stars": -1,
            },
        )
        slot["total"] += 1
        slot["total_stars"] += int(r.get("stars", 0))
        slot["branches"] += len(r.get("verified_branches", []))
        if r.get("contribution_status") == "contributed":
            slot["contributed"] += 1
        else:
            slot["queued"] += 1
        if int(r.get("stars", 0)) > slot["top_stars"]:
            slot["top_stars"] = int(r.get("stars", 0))
            slot["top_repo"] = r["full_name"]

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_repos": len(repos),
        "contributed_repos": sum(1 for r in repos if r.get("contribution_status") == "contributed"),
        "verified_branches": sum(len(r.get("verified_branches", [])) for r in repos),
        "queued_repos": sum(1 for r in repos if r.get("contribution_status") != "contributed"),
        "total_stars": sum(int(r.get("stars", 0)) for r in repos),
        "domains": list(domains.values()),
    }


def render_top_200_markdown(registry: dict[str, Any]) -> str:
    """Render the full 200-repository Frontier AI Markdown catalog grouped by domain."""
    summary = build_radar_summary(registry)
    lines = [
        "# Top 200 Frontier AI Repositories Radar (Live GitHub Verified)",
        "",
        f"- **Updated:** `{summary['generated_at'][:10]}`",
        f"- **Tracked Repositories:** **{summary['total_repos']}** (across **8** Frontier AI domains)",
        f"- **Contributed Repositories:** **{summary['contributed_repos']} / {summary['total_repos']}** (**{summary['verified_branches']}** verified DCO-signed PR branches)",
        f"- **Combined GitHub Stars:** `{summary['total_stars']:,}`",
        "",
        "## Domain Coverage Matrix",
        "",
        "| Domain | Tracked | Contributed | Verified Branches | Combined Stars | Flagship Repo |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for d in summary["domains"]:
        lines.append(
            f"| **{d['label']}** | {d['total']} | {d['contributed']} | {d['branches']} | "
            f"{d['total_stars']:,} | `{d['top_repo']}` |"
        )

    repos = registry.get("repos", [])
    by_domain: dict[str, list[dict[str, Any]]] = {}
    for r in repos:
        by_domain.setdefault(r["domain"], []).append(r)

    for d in summary["domains"]:
        key = d["domain"]
        lines.extend(["", f"## {d['label']} ({d['total']} Repos)", ""])
        lines.append("| # | Repository | Stars | Lang | Momentum | Status | Verified Branches |")
        lines.append("|---:|---|---:|---|---:|---|---|")
        for idx, r in enumerate(by_domain.get(key, []), start=1):
            status = "✅ Contributed" if r["contribution_status"] == "contributed" else "⏳ Queued"
            branches = ", ".join(f"`{b}`" for b in r.get("verified_branches", [])) or "—"
            lines.append(
                f"| {idx} | [{r['full_name']}]({r['html_url']}) | {r['stars']:,} | "
                f"{r['language']} | {r['momentum_score']:.1f} | {status} | {branches} |"
            )
    return "\n".join(lines) + "\n"


def render_daily_report(registry: dict[str, Any], date_str: str | None = None, next_batch_size: int = 8) -> str:
    """Render a daily frontier engineering digest & next-day contribution queue."""
    day = date_str or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    summary = build_radar_summary(registry)
    next_batch = select_daily_batch(registry, batch_size=next_batch_size)
    contributed = [r for r in registry["repos"] if r["contribution_status"] == "contributed"]

    lines = [
        f"# Daily Frontier AI Radar Report — {day}",
        "",
        f"- **Radar Coverage:** `{summary['total_repos']}` live-verified GitHub repositories (`{summary['total_stars']:,}` combined stars)",
        f"- **Contribution Progress:** **`{summary['contributed_repos']} / {summary['total_repos']}`** repos (**`{summary['verified_branches']}`** verified branches pushed)",
        f"- **Remaining Queue:** `{summary['queued_repos']}` repos",
        "",
        "## Domain Progress",
        "",
        "| Domain | Contributed / Total | Branches |",
        "|---|---:|---:|",
    ]
    for d in summary["domains"]:
        lines.append(f"| {d['label']} | {d['contributed']} / {d['total']} | {d['branches']} |")

    lines.extend([
        "",
        f"## Next Daily Wave Queue ({len(next_batch)} Highest-Momentum Targets)",
        "",
        "| Target Repository | Domain | Stars | Lang | Momentum |",
        "|---|---|---:|---|---:|",
    ])
    for r in next_batch:
        lines.append(
            f"| [{r['full_name']}]({r['html_url']}) | {r['domain_label']} | {r['stars']:,} | {r['language']} | {r['momentum_score']:.1f} |"
        )

    lines.extend([
        "",
        f"## Verified Contributed Repositories ({len(contributed)})",
        "",
        "| Repository | Domain | Branches | Fork |",
        "|---|---|---|---|",
    ])
    for r in sorted(contributed, key=lambda x: (x["domain"], x["full_name"].lower())):
        br = ", ".join(f"`{b}`" for b in r.get("verified_branches", []))
        fork = f"[Fork]({r['fork_url']})" if r.get("fork_url") else "—"
        lines.append(f"| [{r['full_name']}]({r['html_url']}) | {r['domain_label']} | {br} | {fork} |")

    return "\n".join(lines) + "\n"


def generate_all_artifacts(repo_root: Path, date_str: str | None = None) -> dict[str, Any]:
    """Generate TOP_200_FRONTIER_AI_REPOS.md, radar_summary.json, and reports/YYYY-MM-DD.md."""
    reg_path = repo_root / "registry" / "repos_200.json"
    registry = load_registry(reg_path)
    summary = build_radar_summary(registry)
    day = date_str or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    (repo_root / "registry" / "radar_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    (repo_root / "docs" / "TOP_200_FRONTIER_AI_REPOS.md").write_text(
        render_top_200_markdown(registry), encoding="utf-8"
    )
    (repo_root / "reports" / f"{day}.md").write_text(
        render_daily_report(registry, date_str=day), encoding="utf-8"
    )
    return summary


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    s = generate_all_artifacts(root)
    print(
        f"Generated catalog, summary, and daily report: "
        f"{s['contributed_repos']}/{s['total_repos']} repos ({s['verified_branches']} branches)"
    )
