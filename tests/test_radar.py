"""Validation tests for the Frontier AI 200 Radar dataset, README, and builder."""

from __future__ import annotations

import datetime as dt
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
