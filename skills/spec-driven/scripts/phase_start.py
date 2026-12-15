#!/usr/bin/env python3
"""
phase_start.py - the facts a phase needs.

This module holds the functions that find a phase's facts: whether graphify is
installed, the refreshed graph, the rule files, the Grilling Records of a
feature, and the state of a review file. prep_review.py imports them from here
(D-fit-smaller-models.43).
"""

import datetime as _dt
import glob
import os
import re
import shutil
import subprocess

from scenarios_lib import find_tables, git

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
STANDARD_SOURCES = [
    "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "CODING_STANDARDS.md", "STYLEGUIDE.md",
    "docs/CONTRIBUTING.md", ".editorconfig", ".github/copilot-instructions.md", "openspec/config.yaml",
]
STANDARD_GLOBS = ["docs/**/*standard*.md", "docs/**/*style*.md", "docs/**/*convention*.md",
                  "docs/**/*guideline*.md", ".cursor/rules/*", ".claude/rules/*", ".kiro/steering/*.md"]
LINT_CONFIGS = [".eslintrc*", "eslint.config.*", "biome.json*", "ruff.toml", ".ruff.toml", "pyproject.toml",
                ".golangci.y*ml", ".rubocop.yml", "detekt.yml", ".pre-commit-config.yaml", "tsconfig.json"]


class Stop(Exception):
    pass


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def must_git(root, *args):
    rc, out, err = git(root, *args)
    if rc != 0:
        raise Stop(f"`git {' '.join(args)}` failed:\n{err or out}")
    return out.strip()


def features_dir(root):
    return os.path.join(root, ".specs", "features")


def disposition_status(path):
    """Return (findings, undisposed IDs) for a review file."""
    if not path or not os.path.isfile(path):
        return 0, []
    text = open(path, encoding="utf-8", errors="replace").read()
    ids = re.findall(r"^#{2,4}\s+((?:SR|CR)\d+-F\d+)\b", text, re.MULTILINE)
    open_ids = []
    blocks = re.split(r"^(?=#{2,4}\s+(?:SR|CR)\d+-F\d+\b)", text, flags=re.MULTILINE)
    for b in blocks:
        m = re.match(r"^#{2,4}\s+((?:SR|CR)\d+-F\d+)\b", b)
        if not m:
            continue
        d = re.search(r"\*\*Disposition\*\*\s*:\s*(.*)", b)
        val = (d.group(1).strip().lower() if d else "")
        if not (val.startswith("accept") or val.startswith("reject")):
            open_ids.append(m.group(1))
    return len(ids), open_ids


def latest(fdir, prefix):
    if not os.path.isdir(fdir):
        return None
    nums = sorted(int(m.group(1)) for f in os.listdir(fdir) for m in [re.match(prefix + r"-(\d+)\.md$", f)] if m)
    return os.path.join(fdir, f"{prefix}-{nums[-1]}.md") if nums else None


def ensure_graphify(root):
    """Fail early when graphify is missing; keep graphify-out/ out of git without touching .gitignore."""
    exe = shutil.which("graphify")
    if not exe:
        raise Stop("graphify is not installed, so duplicate detection has no evidence.\n"
                   "Install it with `uv tool install graphifyy` (or re-run code-environment's install.sh), then retry.")
    exclude = os.path.join(must_git(root, "rev-parse", "--absolute-git-dir"), "info", "exclude")
    os.makedirs(os.path.dirname(exclude), exist_ok=True)
    current = open(exclude, encoding="utf-8").read() if os.path.exists(exclude) else ""
    if "graphify-out/" not in current.split():
        with open(exclude, "a", encoding="utf-8") as f:
            f.write(("" if current.endswith("\n") or not current else "\n") + "graphify-out/\n")
    return exe


def refresh_graph(root):
    exe = ensure_graphify(root)
    rc, out, err = run([exe, "update", "."], root)
    if rc != 0:
        raise Stop(f"`graphify update .` failed:\n{err or out}")
    stats = re.search(r"(\d+ nodes, \d+ edges)", out + err)
    return f"`graphify-out/graph.json` refreshed {_dt.datetime.now().strftime('%Y-%m-%d %H:%M')}" + (f" ({stats.group(1)})" if stats else "")


def standard_sources(root):
    found = [p for p in STANDARD_SOURCES if os.path.isfile(os.path.join(root, p))]
    for g in STANDARD_GLOBS:
        found += [os.path.relpath(p, root) for p in glob.glob(os.path.join(root, g), recursive=True) if os.path.isfile(p)]
    lint = [os.path.relpath(p, root) for g in LINT_CONFIGS for p in glob.glob(os.path.join(root, g))]
    return sorted(set(found)), sorted(set(lint))


def feature_records(root, feature):
    """Repo-relative paths of the Grilling Records whose summary.md row names `feature` in its Specs cell."""
    path = os.path.join(root, ".specs", "decisions", "summary.md")
    if not os.path.isfile(path):
        return []
    records = []
    for table in find_tables(open(path, encoding="utf-8", errors="replace").read().splitlines(), "File", "Specs"):
        for row in table:
            if feature not in re.findall(r"[\w.-]+", row.get("specs", "")):
                continue
            link = re.search(r"\]\(([^)]+)\)", row.get("file", ""))
            name = link.group(1) if link else row.get("file", "").strip("` ")
            records.append(os.path.normpath(os.path.join(".specs", "decisions", name)))
    return records
