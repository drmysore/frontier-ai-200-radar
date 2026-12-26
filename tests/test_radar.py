"""Validation tests for the Frontier AI 200 Radar dataset, README, and builder."""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import py_compile
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
RADAR_PATH = REPO_ROOT / "data" / "radar.json"
README_PATH = REPO_ROOT / "README.md"
BUILD_SCRIPT = REPO_ROOT / "scripts" / "build_radar.py"

EXPECTED_TOP_LEVEL_KEYS = {"fetched_at", "total_repos", "categories", "repos"}
EXPECTED_REPO_KEYS = {
    "name",
    "url",
    "stars",
    "created_at",
    "pushed_at",
    "category",
    "description",
    "seeded_from_local_fork",
}
EXPECTED_CATEGORY_COUNT = 8
EXPECTED_REPOS_PER_CATEGORY = 25
EXPECTED_TOTAL_REPOS = EXPECTED_CATEGORY_COUNT * EXPECTED_REPOS_PER_CATEGORY

EXCLUDED_REPOS = {
    "gogs/gogs",
    "asgeirtj/system_prompts_leaks",
    "dazzleml/comfyui-triton-and-sageattention-installer",
}


@pytest.fixture(scope="module")
def radar_data() -> dict:
    assert RADAR_PATH.is_file(), f"Missing dataset: {RADAR_PATH}"
    return json.loads(RADAR_PATH.read_text(encoding="utf-8"))


def test_schema_and_top_level_fields(radar_data: dict) -> None:
    assert isinstance(radar_data, dict)
    assert EXPECTED_TOP_LEVEL_KEYS.issubset(radar_data.keys())

    fetched_at = radar_data["fetched_at"]
    assert isinstance(fetched_at, str) and fetched_at.endswith("Z")
    parsed = dt.datetime.fromisoformat(fetched_at.replace("Z", "+00:00"))
    assert parsed.tzinfo is not None

    assert radar_data["total_repos"] == EXPECTED_TOTAL_REPOS
    assert isinstance(radar_data["categories"], list)
    assert isinstance(radar_data["repos"], list)
    assert len(radar_data["repos"]) == radar_data["total_repos"]


def test_categories_and_counts(radar_data: dict) -> None:
    categories = radar_data["categories"]
    assert len(categories) == EXPECTED_CATEGORY_COUNT
    assert len(set(categories)) == EXPECTED_CATEGORY_COUNT
    assert all(isinstance(cat, str) and cat.strip() for cat in categories)

    counts = Counter(repo["category"] for repo in radar_data["repos"])
    assert set(counts.keys()) == set(categories)
    for cat in categories:
        assert counts[cat] == EXPECTED_REPOS_PER_CATEGORY, (
            f"Expected {EXPECTED_REPOS_PER_CATEGORY} repos in {cat!r}, got {counts[cat]}"
        )


def test_unique_repos_and_required_fields(radar_data: dict) -> None:
    repos = radar_data["repos"]
    assert len(repos) == EXPECTED_TOTAL_REPOS

    names = [repo["name"] for repo in repos]
    lower_names = [name.lower() for name in names]
    assert len(set(names)) == EXPECTED_TOTAL_REPOS, "Duplicate repo names found"
    assert len(set(lower_names)) == EXPECTED_TOTAL_REPOS, "Case-insensitive duplicate repo names found"

    for repo in repos:
        assert EXPECTED_REPO_KEYS.issubset(repo.keys()), f"Missing keys in {repo.get('name')}"
        assert isinstance(repo["name"], str) and "/" in repo["name"]

        stars = repo["stars"]
        assert isinstance(stars, int) and not isinstance(stars, bool) and stars >= 0, (
            f"Invalid stars for {repo['name']}: {stars!r}"
        )

        url = repo["url"]
        assert isinstance(url, str) and url.startswith("https://github.com/"), (
            f"Invalid GitHub URL for {repo['name']}: {url!r}"
        )
        parsed = urlparse(url)
        assert parsed.scheme == "https" and parsed.netloc == "github.com"
        path_parts = [part for part in parsed.path.split("/") if part]
        assert len(path_parts) == 2, f"Expected owner/repo GitHub URL for {repo['name']}: {url!r}"


def test_no_excluded_repos(radar_data: dict) -> None:
    present = {repo["name"].lower() for repo in radar_data["repos"]}
    found = sorted(present & EXCLUDED_REPOS)
    assert not found, f"Excluded repositories present in radar.json: {found}"


def test_readme_contains_categories_and_top_repos(radar_data: dict) -> None:
    assert README_PATH.is_file(), f"Missing README: {README_PATH}"
    readme = README_PATH.read_text(encoding="utf-8")

    by_category: dict[str, list[dict]] = {cat: [] for cat in radar_data["categories"]}
    for repo in radar_data["repos"]:
        by_category[repo["category"]].append(repo)

    for cat in radar_data["categories"]:
        assert cat in readme, f"Category {cat!r} missing from README.md"
        top_repo = sorted(by_category[cat], key=lambda r: (-r["stars"], r["name"].lower()))[0]
        assert top_repo["name"] in readme, (
            f"Top repo {top_repo['name']!r} for category {cat!r} missing from README.md"
        )


def test_build_script_compiles(tmp_path: Path) -> None:
    assert BUILD_SCRIPT.is_file(), f"Missing build script: {BUILD_SCRIPT}"
    out_pyc = tmp_path / "build_radar.pyc"
    compiled = py_compile.compile(str(BUILD_SCRIPT), cfile=str(out_pyc), doraise=True)
    assert compiled is not None


def _load_build_radar():
    spec = importlib.util.spec_from_file_location("build_radar", BUILD_SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_carry_forward_when_local_root_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load_build_radar()
    carry_path = tmp_path / "radar.json"
    carry_payload = {
        "fetched_at": "2026-12-20T00:00:00Z",
        "total_repos": 3,
        "categories": mod.CATEGORIES,
        "repos": [
            {
                "name": "example-org/live-seed",
                "url": "https://github.com/example-org/live-seed",
                "stars": 100,
                "created_at": "2025-01-01",
                "pushed_at": "2026-11-01",
                "category": "GPU Kernels",
                "description": "Old description",
                "seeded_from_local_fork": True,
            },
            {
                "name": "example-org/offline-seed",
                "url": "https://github.com/example-org/offline-seed",
                "stars": 250,
                "created_at": "2025-02-01",
                "pushed_at": "2026-10-15",
                "category": "LLM Inference",
                "description": "Kept on API error",
                "seeded_from_local_fork": True,
            },
            {
                "name": "example-org/search-only",
                "url": "https://github.com/example-org/search-only",
                "stars": 9999,
                "created_at": "2026-03-01",
                "pushed_at": "2026-12-01",
                "category": "LLM Inference",
                "description": "Should not be carried forward",
                "seeded_from_local_fork": False,
            },
        ],
    }
    carry_path.write_text(json.dumps(carry_payload), encoding="utf-8")

    monkeypatch.setattr(mod, "check_rate_limit", lambda: {})
    monkeypatch.setattr(mod, "wait_for_search_budget", lambda *a, **kw: None)
    monkeypatch.setattr(mod, "search_repositories", lambda *a, **kw: [])
    monkeypatch.setattr(mod.time, "sleep", lambda _s: None)

    def fail_discover(*_a, **_kw):
        raise AssertionError("discover_local_fork_upstreams must not be called when local_root is missing")

    monkeypatch.setattr(mod, "discover_local_fork_upstreams", fail_discover)

    api_calls: list[str] = []

    def fake_gh_api(endpoint: str, **_kw):
        api_calls.append(endpoint)
        if endpoint == "repos/example-org/live-seed":
            return {
                "full_name": "example-org/live-seed",
                "html_url": "https://github.com/example-org/live-seed",
                "stargazers_count": 420,
                "created_at": "2025-01-01T00:00:00Z",
                "pushed_at": "2026-12-25T12:00:00Z",
                "description": "Refreshed live description",
            }
        raise RuntimeError("simulated network error")

    monkeypatch.setattr(mod, "run_gh_api", fake_gh_api)

    dataset, notes = mod.build_dataset(
        tmp_path / "nonexistent-local-root",
        target_per_cat=2,
        carry_forward_from=carry_path,
    )
    by_name = {repo["name"]: repo for repo in dataset["repos"]}

    assert set(api_calls) == {"repos/example-org/live-seed", "repos/example-org/offline-seed"}
    assert "example-org/search-only" not in by_name

    live = by_name["example-org/live-seed"]
    assert live["category"] == "GPU Kernels"
    assert live["stars"] == 420
    assert live["pushed_at"] == "2026-12-25"
    assert live["description"] == "Refreshed live description"
    assert live["seeded_from_local_fork"] is True

    offline = by_name["example-org/offline-seed"]
    assert offline["category"] == "LLM Inference"
    assert offline["stars"] == 250
    assert offline["pushed_at"] == "2026-10-15"
    assert offline["description"] == "Kept on API error"
    assert offline["seeded_from_local_fork"] is True

    assert any("example-org/offline-seed" in note for note in notes)


def test_carry_forward_missing_file_is_graceful(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load_build_radar()
    monkeypatch.setattr(mod, "check_rate_limit", lambda: {})
    monkeypatch.setattr(mod, "wait_for_search_budget", lambda *a, **kw: None)
    monkeypatch.setattr(mod, "search_repositories", lambda *a, **kw: [])
    monkeypatch.setattr(mod.time, "sleep", lambda _s: None)
    monkeypatch.setattr(
        mod,
        "run_gh_api",
        lambda *_a, **_kw: (_ for _ in ()).throw(AssertionError("unexpected gh api call")),
    )

    missing_carry = tmp_path / "absent.json"
    dataset, notes = mod.build_dataset(
        tmp_path / "nonexistent-local-root",
        target_per_cat=1,
        carry_forward_from=missing_carry,
    )

    assert dataset["total_repos"] == 0
    assert dataset["repos"] == []
    assert any(str(missing_carry) in note for note in notes)


def test_existing_local_root_skips_carry_forward(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    mod = _load_build_radar()
    local_root = tmp_path / "local_root"
    local_root.mkdir()

    monkeypatch.setattr(mod, "check_rate_limit", lambda: {})
    monkeypatch.setattr(mod, "wait_for_search_budget", lambda *a, **kw: None)
    monkeypatch.setattr(mod, "search_repositories", lambda *a, **kw: [])
    monkeypatch.setattr(mod.time, "sleep", lambda _s: None)

    def fail_carry(*_a, **_kw):
        raise AssertionError("carry_forward_seeded_repos must not be called when local_root exists")

    monkeypatch.setattr(mod, "carry_forward_seeded_repos", fail_carry)
    monkeypatch.setattr(
        mod,
        "discover_local_fork_upstreams",
        lambda *_a, **_kw: [
            {
                "name": "example-org/from-local",
                "url": "https://github.com/example-org/from-local",
                "stars": 77,
                "created_at": "2026-01-02",
                "pushed_at": "2026-12-20",
                "category": "Evaluation",
                "description": "Local fork seed",
                "seeded_from_local_fork": True,
            }
        ],
    )

    dataset, notes = mod.build_dataset(
        local_root,
        target_per_cat=1,
        carry_forward_from=tmp_path / "unused.json",
    )
    assert notes == []
    assert [repo["name"] for repo in dataset["repos"]] == ["example-org/from-local"]
