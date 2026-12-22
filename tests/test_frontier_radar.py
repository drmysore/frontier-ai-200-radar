"""Verification suite for the 200-Repository Frontier AI Radar & Daily Engine."""

from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import pytest

from frontier_radar import (
    ContributionEntry,
    DOMAINS,
    build_radar_summary,
    compute_momentum_score,
    load_registry,
    record_contributions,
    render_daily_report,
    render_top_200_markdown,
    select_daily_batch,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPO_ROOT / "registry" / "repos_200.json"


def test_registry_has_exactly_200_unique_repos() -> None:
    reg = load_registry(REGISTRY_PATH)
    repos = reg["repos"]
    assert reg["total_repos"] == 200
    assert len(repos) == 200
    names = [r["full_name"].lower() for r in repos]
    assert len(set(names)) == 200, "Duplicate repositories detected in 200-repo registry"


def test_all_eight_domains_balanced_at_25_each() -> None:
    reg = load_registry(REGISTRY_PATH)
    counts = reg["domain_counts"]
    assert set(counts.keys()) == set(DOMAINS.keys())
    for dom, cnt in counts.items():
        assert cnt == 25, f"Domain {dom} expected 25 repos, got {cnt}"


def test_contributed_repos_have_verified_branches_and_forks() -> None:
    reg = load_registry(REGISTRY_PATH)
    contributed = [r for r in reg["repos"] if r["contribution_status"] == "contributed"]
    assert len(contributed) >= 31
    assert reg["contributed_repos"] == len(contributed)
    for r in contributed:
        assert len(r["verified_branches"]) >= 1
        assert r["fork_url"].startswith("https://github.com/drmysore/")


def test_momentum_score_recency_and_scale_monotonicity() -> None:
    now = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
    recent = compute_momentum_score(stars=10_000, open_issues=100, pushed_at="2026-12-21T00:00:00Z", now=now)
    stale = compute_momentum_score(stars=10_000, open_issues=100, pushed_at="2025-01-01T00:00:00Z", now=now)
    small = compute_momentum_score(stars=50, open_issues=5, pushed_at="2026-12-21T00:00:00Z", now=now)
    assert recent > stale
    assert recent > small
    assert 0.0 <= stale <= 100.0 and 0.0 <= recent <= 100.0


def test_select_daily_batch_balances_domains_and_excludes_contributed() -> None:
    reg = load_registry(REGISTRY_PATH)
    batch = select_daily_batch(reg, batch_size=8)
    assert len(batch) == 8
    assert all(r["contribution_status"] == "queued" for r in batch)
    domains = [r["domain"] for r in batch]
    assert len(set(domains)) >= 6, f"Expected broad domain balance, got {domains}"
    with pytest.raises(ValueError):
        select_daily_batch(reg, batch_size=0)


def test_record_contributions_updates_registry_idempotently(tmp_path: Path) -> None:
    reg_copy = tmp_path / "repos_200.json"
    reg_copy.write_text(REGISTRY_PATH.read_text(encoding="utf-8"), encoding="utf-8")
    contribs_path = tmp_path / "contributions.json"

    reg_before = load_registry(reg_copy)
    target = select_daily_batch(reg_before, batch_size=1)[0]
    entry = ContributionEntry(
        upstream=target["full_name"],
        fork=f"drmysore/{target['full_name'].split('/')[1]}",
        base=target["default_branch"],
        branch="fix/radar-smoke-test",
        title="fix: smoke test contribution",
        domain=target["domain"],
        wave="test-wave",
        date="2026-12-22",
        verification="pytest passed",
        files_changed=["tests/test_smoke.py"],
    )

    updated = record_contributions(reg_copy, contribs_path, [entry])
    assert updated["contributed_repos"] == reg_before["contributed_repos"] + 1
    assert updated["verified_branches"] == reg_before["verified_branches"] + 1

    # Re-recording the same (upstream, branch) is strictly idempotent
    updated_again = record_contributions(reg_copy, contribs_path, [entry])
    assert updated_again["contributed_repos"] == updated["contributed_repos"]
    assert updated_again["verified_branches"] == updated["verified_branches"]


def test_summary_and_markdown_renderers() -> None:
    reg = load_registry(REGISTRY_PATH)
    summary = build_radar_summary(reg)
    assert summary["total_repos"] == 200
    assert len(summary["domains"]) == 8
    assert summary["total_stars"] > 1_000_000

    md = render_top_200_markdown(reg)
    assert "# Top 200 Frontier AI Repositories Radar" in md
    assert "JEPA, World Models & Embodied Control" in md
    assert "LLM Inference & Serving Engines" in md

    rep = render_daily_report(reg, date_str="2026-12-22", next_batch_size=6)
    assert "# Daily Frontier AI Radar Report — 2026-12-22" in rep
    assert "Next Daily Wave Queue (6 Highest-Momentum Targets)" in rep
