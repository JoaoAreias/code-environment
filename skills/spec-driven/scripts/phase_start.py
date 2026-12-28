#!/usr/bin/env python3
"""
phase_start.py - print the facts a phase needs, one per line (D-fit-smaller-models.45).

Usage:
  python3 <skill-dir>/scripts/phase_start.py <specify|design|tasks|execute> [feature]
          [--paths PATH ...] [--root DIR]
  python3 <skill-dir>/scripts/phase_start.py boundaries [feature] --paths PATH ... [--root DIR]

The block names the repository, the skill's directory, graphify and the refreshed
graph, the rule files, one line for each Decision that binds the paths, the
feature's own Decisions with their Choice, the legacy decision sources that exist,
and the Piece to open. For `specify` the author passes the paths; for the other
phases they default to the Areas of the feature's Grilling Records. `boundaries`
prints only the Waiting points of the source files under the paths.

This module also holds the functions that find those facts; prep_review.py
imports them from here (D-fit-smaller-models.43).

Exit codes: 0 the block was printed, 1 a line starting with STOP: says why not.
"""

import argparse
import datetime as _dt
import glob
import os
import re
import shutil
import subprocess
import sys

from scenarios_lib import FILE_HINT_RE, find_tables, git, is_test_path

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
STANDARD_SOURCES = [
    "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "CODING_STANDARDS.md", "STYLEGUIDE.md",
    "docs/CONTRIBUTING.md", ".editorconfig", ".github/copilot-instructions.md", "openspec/config.yaml",
]
STANDARD_GLOBS = ["docs/**/*standard*.md", "docs/**/*style*.md", "docs/**/*convention*.md",
                  "docs/**/*guideline*.md", ".cursor/rules/*", ".claude/rules/*", ".kiro/steering/*.md"]
# The first Piece of each phase.
FIRST_PIECE = {
    "specify": "pieces/specify-1-start.md",
    "design": "pieces/design-1-core.md",
    "tasks": "pieces/tasks-1-plan.md",
    "execute": "pieces/execute-1-start.md",
    "task": "pieces/execute-2-task.md",
}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "graphify-out"}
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
                   "Stop here and ask the user to install it with `uv tool install graphifyy` "
                   "(or by re-running code-environment's install.sh), then retry.")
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
    found = [p for p in found if not p.startswith("docs/research/")]  # a research note is never a rule file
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


def _header_field(header, name):
    m = re.search(r"\*\*" + name + r"\*\*\s*:\s*([^·\n]*)", header)
    return m.group(1).strip() if m else None


def _areas(cell):
    return [a.strip("` ") for a in re.split(r",", cell or "") if a.strip("` ")]


def read_record(path):
    """Return (header fields, Decisions) of a Grilling Record, or None when it has no Status or Areas line.

    The fields are status, binds, areas (a list) and specs. Each Decision is (ID, title, Choice, Binds);
    a Decision without a Choice line is skipped.
    """
    text = open(path, encoding="utf-8", errors="replace").read()
    head = re.split(r"^## ", text, maxsplit=1, flags=re.MULTILINE)[0]
    status, areas = _header_field(head, "Status"), _header_field(head, "Areas")
    if status is None or areas is None:
        return None
    fields = {"status": status.lower(), "binds": (_header_field(head, "Binds") or "").lower(),
              "areas": _areas(areas), "specs": _header_field(head, "Specs") or ""}
    decisions = []
    for block in re.split(r"^(?=###\s+D-)", text, flags=re.MULTILINE):
        m = re.match(r"###\s+(D-[\w.-]+?\.\d+)\s*·\s*(.+)", block)
        choice = re.search(r"\*\*Choice\*\*\s*:\s*(.+)", block)
        if not m or not choice:
            continue
        binds = re.search(r"\*\*Binds\*\*\s*:\s*(\w+)", block)
        decisions.append((m.group(1), m.group(2).strip(), choice.group(1).strip(),
                          binds.group(1).lower() if binds else fields["binds"]))
    return fields, decisions


def _records(root):
    folder = os.path.join(root, ".specs", "decisions")
    if not os.path.isdir(folder):
        return []
    return [os.path.join(".specs", "decisions", f) for f in sorted(os.listdir(folder))
            if f.endswith(".md") and f != "summary.md"]


def _overlaps(areas, paths):
    def norm(p):
        p = p.strip()
        return (p[2:] if p.startswith("./") else p).rstrip("/")
    for area in areas:
        if area == "*":
            return True
        for path in paths:
            a, p = norm(area), norm(path)
            if a == p or p.startswith(a + "/") or a.startswith(p + "/"):
                return True
    return False


def binding_decisions(root, paths):
    """(ID, title, record path) of every Decision that binds the project in an active record whose Areas overlap `paths`."""
    found = []
    for rel in _records(root):
        record = read_record(os.path.join(root, rel))
        if record is None:
            continue
        fields, decisions = record
        if fields["status"] != "active" or fields["binds"] != "project" or not _overlaps(fields["areas"], paths):
            continue
        found += [(did, title, rel) for did, title, _, binds in decisions if binds == "project"]
    return found


def unreadable_records(root):
    return [rel for rel in _records(root) if read_record(os.path.join(root, rel)) is None]


def own_decisions(root, feature):
    """(ID, title, Choice) of every Decision in the feature's own Grilling Records."""
    found = []
    for rel in feature_records(root, feature):
        path = os.path.join(root, rel)
        record = read_record(path) if os.path.isfile(path) else None
        if record:
            found += [(did, title, choice) for did, title, choice, _ in record[1]]
    return found


def draft_records(root, feature):
    """Repo-relative paths of the draft Grilling Records whose header names `feature` in Specs. A draft has no summary.md row."""
    found = []
    for rel in _records(root):
        record = read_record(os.path.join(root, rel))
        if record and record[0]["status"] == "draft" and feature in re.findall(r"[\w.-]+", record[0]["specs"]):
            found.append(rel)
    return found


def feature_areas(root, feature):
    areas = []
    for rel in feature_records(root, feature):
        path = os.path.join(root, rel)
        record = read_record(path) if os.path.isfile(path) else None
        if record:
            areas += [a for a in record[0]["areas"] if a not in areas]
    return areas


def legacy_sources(root, paths=()):
    """The legacy decision sources that govern `paths`.

    They are the root docs/adr/, a nested docs/adr/ whose parent folder overlaps one of `paths`
    (src/billing/docs/adr/ governs src/billing/total.py), and a ## Decisions section in .specs/STATE.md.
    """
    found = []
    for folder, dirs, _ in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        rel = os.path.relpath(folder, root).replace(os.sep, "/")
        if rel == "docs/adr" or (rel.endswith("/docs/adr") and _overlaps([rel[:-len("/docs/adr")]], paths)):
            found.append(rel + "/")
    state = os.path.join(root, ".specs", "STATE.md")
    if os.path.isfile(state) and re.search(r"^## Decisions\b", open(state, encoding="utf-8", errors="replace").read(), re.MULTILINE):
        found.append("`.specs/STATE.md` section `## Decisions`")
    return [f if f.startswith("`") else f"`{f}`" for f in found]


def review_line(root, feature):
    """For execute: no Spec Review yet, or the latest one with its pending Findings, or every Finding decided."""
    review = latest(os.path.join(features_dir(root), feature), "spec-review")
    if not review:
        return f"- Spec Review: none yet for `{feature}`"
    total, pending = disposition_status(review)
    state = f"pending: {', '.join(pending)}" if pending else "every Finding has a Disposition"
    return f"- Spec Review: `{os.path.relpath(review, root)}` · {total} Finding(s) · {state}"


TASK_RULES = """### Rules for this Task

1. Read first: the rule files and the nearest tests named above, and the code beside the file you change. What you write follows their layout, naming and style.
2. State in chat, before you write: Assumptions, Files (only the ones `Where` names), Success (the `Done when` checks and the gate).
3. A business rule goes into the module that holds it, apart from the interface it is reached through (a route, a command line, a database client). State changes only when the call it depends on has succeeded, or is undone when that call fails.
4. Tests first, through the `tdd` skill: one Scenario at a time, red, then green. Each test carries its Scenario's ID and text, reaches the code through the public interface of the module that holds the rule, and asserts the outcome: never a fake's calls, a configuration value, a declared shape or private state.
5. Run the Task's gate from `## Gate Check Commands`. For its `test` Scenarios also run `validate_scenarios.py {feature} --only <IDs> --since HEAD`.
6. Tick the Task's `Done when` boxes. Then make one commit with the Task's `**Commit**` line, checked with `check_commit.py`: the Task's files and `tasks.md`, and `spec.md` when you reworded a Given; nothing else. Its body holds `Searched: <command> -> <result>` only for a search you ran in this Task; otherwise `Reuse: <the design's reuse row>`. Never claim a search or a read you did not do.
7. Run this command again for the next Task."""


WHERE_RE = re.compile(r"(?m)^\*\*Where\*\*:\s*(.*)$")


def glossary_lines(root, paths):
    """One line naming the terms, and one per Relationship and Rule, of each `CONTEXT.md` that governs `paths`."""
    found = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        if "CONTEXT.md" in files:
            rel = os.path.relpath(dirpath, root)
            if rel == "." or not paths or _overlaps([rel], paths):
                found.append(os.path.join(dirpath, "CONTEXT.md"))
    lines = []
    for path in sorted(found):
        text = open(path, encoding="utf-8").read()
        rel = os.path.relpath(path, root)
        tag = f" (`{rel}`)" if len(found) > 1 else ""
        terms = re.findall(r"(?m)^\*\*([^*\n]+)\*\*:\s*$", text)
        if terms:
            lines.append(f"- Glossary terms{tag}: {', '.join(terms)}")
        for head, label in (("Relationships", "Relationship"), ("Rules", "Rule")):
            m = re.search(rf"(?ms)^## {head}\s*\n(.*?)(?=^## |\Z)", text)
            for item in re.findall(r"(?m)^- (.+)$", m.group(1)) if m else []:
                lines.append(f"- Glossary {label}{tag}: {item.strip()}")
    return lines or ["- Glossary: none found"]


SOURCE_EXTENSIONS = (".py", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".go")
# The web, command-line, client and database libraries whose import marks an Interface file (D-fit-smaller-models.95).
INTERFACE_LIBRARIES = (
    "fastapi", "flask", "django", "starlette", "aiohttp", "click", "typer", "argparse", "requests", "httpx",
    "sqlalchemy", "psycopg", "psycopg2", "pymongo", "redis", "boto3", "pika",  # Python
    "express", "fastify", "koa", "axios", "mongoose", "kafkajs",  # JavaScript and TypeScript
    "net/http", "database/sql",  # Go
)
IMPORT_LINE_RE = re.compile(r"^\s*(?:from\s+\S+\s+import\b|import\b|.*\brequire\(|.*\bfrom\s+['\"])")
INTERFACE_RE = re.compile(r"(?<![\w.-])(" + "|".join(re.escape(lib) for lib in INTERFACE_LIBRARIES) + r")(?![\w-])")
# A line inside a Go import block: a quoted path, with or without an alias before it.
GO_BLOCK_IMPORT_RE = re.compile(r'^\s*(?:[\w.]+\s+)?"[^"]+"\s*$')
# The lines where the code waits for something else, so that another action can overlap (D-fit-smaller-models.106).
WAITING_RE = re.compile(r"\bawait\b|\.then\(|new EventSource|setTimeout\(|setInterval\(|create_task\(|BackgroundTasks"
                        r"|Thread\(|\bgo func\b")


def source_files(root, paths):
    """The source files under `paths` (files or folders), repo-relative and sorted, test files left out."""
    found = []
    for path in paths:
        full = os.path.join(root, path)
        if os.path.isfile(full):
            found.append(os.path.relpath(full, root))
        for dirpath, dirs, files in os.walk(full):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            found += [os.path.relpath(os.path.join(dirpath, f), root) for f in files]
    return sorted({f for f in found if f.endswith(SOURCE_EXTENSIONS) and not is_test_path(f)})


def interface_libraries(root, path):
    """The libraries of INTERFACE_LIBRARIES that the file imports, in the order found."""
    try:
        lines = open(os.path.join(root, path), encoding="utf-8").read().splitlines()
    except (OSError, UnicodeDecodeError):
        return []
    go = path.endswith(".go")
    found = [lib for line in lines if IMPORT_LINE_RE.match(line) or (go and GO_BLOCK_IMPORT_RE.match(line))
             for lib in INTERFACE_RE.findall(line)]
    return list(dict.fromkeys(found))  # one line may name a library twice: import express from "express"


def interface_lines(root, paths):
    lines = [f"- Interface file (a business rule never lives in one, and keeping one there is never offered as an option): `{rel}` ({', '.join(libs)})"
             for rel in source_files(root, paths) for libs in [interface_libraries(root, rel)] if libs]
    return lines or ["- Interface files: none found in the paths"]


def waiting_lines(root, paths, limit=30):
    """One line for each Waiting point of the source files under `paths`, the first `limit` of them."""
    hits = []
    for rel in source_files(root, paths):
        try:
            text = open(os.path.join(root, rel), encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        hits += [f"- Waiting point: `{rel}:{n}` {line.strip()[:100]}"
                 for n, line in enumerate(text.splitlines(), start=1) if WAITING_RE.search(line)]
    more = [f"- Waiting points: {len(hits) - limit} more not shown"] if len(hits) > limit else []
    return hits[:limit] + more or ["- Waiting points: none found in the paths"]


def nearest_tests(root, where, limit=3, words=()):
    """Up to `limit` existing tests nearest to the files a Task's `Where` names."""
    named = set(where)
    tests = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for f in files:
            rel = os.path.relpath(os.path.join(dirpath, f), root)
            if rel not in named and is_test_path(rel):
                tests.append(rel)
    test_dirs = {os.path.dirname(w) for w in where if is_test_path(w)}
    code = [w for w in where if not is_test_path(w)]

    def score(rel):
        s = 1000 if os.path.dirname(rel) in test_dirs else 0
        s += 20 * sum(1 for w in words if w in os.path.basename(rel).lower())
        parts = set(rel.split("/")[:-1])
        for c in code:
            s += 10 * len(parts & set(c.split("/")[:-1]))
            stem = os.path.splitext(os.path.basename(c))[0]
            try:
                s += min(open(os.path.join(root, rel), encoding="utf-8", errors="ignore").read().count(stem), 9)
            except OSError:
                pass
        return s

    ranked = sorted(tests, key=lambda r: (-score(r), r))
    return [r for r in ranked if score(r) > 0][:limit] or ranked[:limit]


def task_block(root, feature):
    """The next unticked Task of `feature` and the per-Task rules in short, so each Task starts from them."""
    path = os.path.join(features_dir(root), feature or "", "tasks.md")
    if not feature or not os.path.isfile(path):
        raise Stop("no tasks.md for that feature; the Tasks phase comes first")
    text = open(path, encoding="utf-8").read()
    for block in re.split(r"(?m)^(?=#### T\d+:)", text)[1:]:
        block = re.split(r"(?m)^(?:---|###? )", block)[0].rstrip()
        if "- [ ]" in block:
            m = WHERE_RE.search(block)
            where = [w for w in FILE_HINT_RE.findall(m.group(1) if m else "")]
            standards, _ = standard_sources(root)
            words = {w.lower() for w in re.findall(r"[A-Za-z]{5,}", block.split("**Where**")[0])}
            near = nearest_tests(root, where, words=words)
            read = [f"- Rule files: {', '.join('`' + s + '`' for s in standards) or 'none found'}",
                    f"- Nearest tests: {', '.join('`' + s + '`' for s in near) or 'none found'}"]
            return [f"## Next Task ({feature})", "", block, "", *read, "", TASK_RULES.format(feature=feature)]
    return [f"## Next Task ({feature})", "", "Every Task is ticked.", f"- Open next: `{SKILL_DIR}/pieces/execute-3-verify.md`"]


def phase_block(root, phase, feature, paths):
    if phase == "task":
        return task_block(root, feature)
    if phase == "boundaries":
        return [f"## Boundaries ({feature or 'no feature'})", ""] + waiting_lines(root, paths)
    graph = refresh_graph(root)
    standards, lint = standard_sources(root)
    if not paths and feature:
        paths = feature_areas(root, feature)
    lines = [f"## Phase start ({phase}{' · ' + feature if feature else ''})", "",
             f"- Repository: `{root}`",
             f"- spec-driven skill: `{SKILL_DIR}`",
             f"- graphify: installed; {graph}",
             f"- Rule files: {', '.join('`' + s + '`' for s in standards) or 'none found'}",
             f"- Lint/format configs: {', '.join('`' + s + '`' for s in lint) or 'none found'}",
             f"- Paths: {', '.join('`' + p + '`' for p in paths) or 'none given'}"]
    if phase == "specify":
        lines += glossary_lines(root, paths)
    if phase in ("specify", "design") and paths:
        lines += interface_lines(root, paths)
    own = feature_records(root, feature) if feature else []
    binding = [d for d in binding_decisions(root, paths) if d[2] not in own]  # its own record is printed in full below
    lines += [f"- Binding Decision: {did} · {title} (`{rel}`)" for did, title, rel in binding] or ["- Binding Decisions: none"]
    lines += [f"- Unreadable Grilling Record: `{rel}` (no Status or Areas line)" for rel in unreadable_records(root)]
    if feature:
        records = feature_records(root, feature)
        named = ['`' + r + '`' for r in records]
        named += [f"`{r}` (a draft: resume it)" for r in draft_records(root, feature) if r not in records]
        lines.append(f"- Feature record: {', '.join(named) or 'none named for this feature in `.specs/decisions/summary.md`, and no draft'}")
        lines += [f"- {did} · {title}: {choice}" for did, title, choice in own_decisions(root, feature)]
    legacy = legacy_sources(root, paths)
    if feature and os.path.isfile(os.path.join(features_dir(root), feature, "context.md")):
        legacy.append(f"`.specs/features/{feature}/context.md`")
    lines += [f"- Legacy decision source: {src}" for src in legacy] or ["- Legacy decision sources: none"]
    if phase == "execute" and feature:
        lines.append(review_line(root, feature))
    lines.append(f"- Open next: `{SKILL_DIR}/{FIRST_PIECE[phase]}`")
    return lines


def main(argv=None):
    p = argparse.ArgumentParser(prog="phase_start.py", description="Print the facts a phase needs.")
    p.add_argument("phase", choices=sorted(FIRST_PIECE) + ["boundaries"])
    p.add_argument("feature", nargs="?", default=None)
    p.add_argument("--paths", nargs="*", action="extend", default=[])  # the flag may be repeated
    p.add_argument("--root", default=".")
    args = p.parse_args(argv)
    rc, top, _ = git(os.path.abspath(args.root), "rev-parse", "--show-toplevel")
    if rc != 0:
        print("STOP: not inside a git repository.")
        return 1
    try:
        lines = phase_block(top.strip(), args.phase, args.feature, args.paths)
    except Stop as e:
        print(f"STOP: {e}")
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
