#!/usr/bin/env python3
"""Build data/corpus.csv from the entries in README.md.

Uses only the Python standard library and the GitHub CLI (`gh`), which must be
installed and authenticated. For each entry that links to a GitHub repository,
repository metadata is fetched with `gh api repos/OWNER/NAME`; other entries
(papers, dataset pages) get empty metadata columns.

Usage: python3 scripts/build_corpus.py [--readme README.md] [--out data/corpus.csv]
"""

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COLUMNS = [
    "section",
    "name",
    "url",
    "owner_repo",
    "stars",
    "license_spdx",
    "pushed_at",
    "archived",
    "description_from_github",
]

# Sections whose bullet lines are navigation or boilerplate, not entries.
SKIP_SECTIONS = {"Contents", "Disclosure", "Contributing", "License"}

ENTRY_RE = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
GITHUB_RE = re.compile(r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/#?]+)/?$")


def parse_entries(readme: Path):
    section = None
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section is None or section in SKIP_SECTIONS:
            continue
        match = ENTRY_RE.match(line.strip())
        if match:
            yield section, match.group("name"), match.group("url")


def github_metadata(owner_repo: str) -> dict:
    result = subprocess.run(
        ["gh", "api", f"repos/{owner_repo}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"warning: gh api failed for {owner_repo}: {result.stderr.strip()}", file=sys.stderr)
        return {}
    data = json.loads(result.stdout)
    licence = data.get("license") or {}
    return {
        "owner_repo": data.get("full_name", owner_repo),
        "stars": data.get("stargazers_count", ""),
        "license_spdx": licence.get("spdx_id") or "",
        "pushed_at": data.get("pushed_at") or "",
        "archived": str(bool(data.get("archived"))).lower(),
        "description_from_github": (data.get("description") or "").strip(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "corpus.csv")
    args = parser.parse_args()

    rows = []
    for section, name, url in parse_entries(args.readme):
        row = {column: "" for column in COLUMNS}
        row.update({"section": section, "name": name, "url": url})
        match = GITHUB_RE.match(url)
        if match:
            owner_repo = f"{match.group('owner')}/{match.group('repo')}"
            row["owner_repo"] = owner_repo
            row.update(github_metadata(owner_repo))
        rows.append(row)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} entries to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
