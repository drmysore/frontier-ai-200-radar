"""Generate 1-click GitHub compare URLs and gh CLI commands for all radar contributions."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import quote


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    contribs = json.loads((root / "registry" / "contributions.json").read_text(encoding="utf-8"))
    lines = [
        "# Verified Upstream Contribution Branches — 1-Click PR Links",
        "",
        f"Total verified DCO-signed branches: **{len(contribs)}** across **{len({c['upstream'].lower() for c in contribs})}** repositories.",
        "",
        "| # | Upstream Repository | Domain | Wave | Branch | Verification | Open PR |",
        "|---:|---|---|---|---|---|---|",
    ]
    for i, c in enumerate(contribs, start=1):
        up = c["upstream"]
        owner_fork = c["fork"].split("/")[0]
        base = c.get("base", "main")
        br = c["branch"]
        title = quote(c.get("title", br), safe="")
        compare_url = f"https://github.com/{up}/compare/{base}...{owner_fork}:{br}?expand=1&title={title}"
        ver = (c.get("verification") or "").replace("|", "/")[:80]
        lines.append(
            f"| {i} | [`{up}`](https://github.com/{up}) | `{c.get('domain','')}` | "
            f"`{c.get('wave','')}` | `{br}` | {ver} | [Open PR ↗]({compare_url}) |"
        )
    out = root / "docs" / "ALL_PR_LINKS.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(contribs)} 1-click PR links to {out}")


if __name__ == "__main__":
    main()
