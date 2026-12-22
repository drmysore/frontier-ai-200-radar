#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="${PYTHON_BIN:-python3}"
if [[ -x "/home/antigravity/inference-frontier-2026/.venv/bin/python" ]]; then
  PYTHON_BIN="/home/antigravity/inference-frontier-2026/.venv/bin/python"
fi

DATE_STR="$(date -u +%Y-%m-%d)"
echo "[frontier-ai-200-radar] Running daily radar sync for ${DATE_STR}..."

cd "${ROOT_DIR}"
PYTHONPATH=src "${PYTHON_BIN}" -m frontier_radar.discover
PYTHONPATH=src "${PYTHON_BIN}" -m frontier_radar.daily_digest
PYTHONPATH=src "${PYTHON_BIN}" - <<'PYEOF'
from pathlib import Path
from frontier_radar.daily_triage import save_daily_queue

root = Path(".")
q = save_daily_queue(
    root / "registry" / "repos_200.json",
    root / "queue" / "daily_queue.json",
    batch_size=8,
)
print(
    f"[frontier-ai-200-radar] Daily queue written ({q['batch_size']} targets; "
    f"{q['contributed_repos']}/200 contributed, {q['verified_branches']} verified branches)"
)
PYEOF
PYTHONPATH=src "${PYTHON_BIN}" -m pytest -q
echo "[frontier-ai-200-radar] Daily radar sync complete!"
