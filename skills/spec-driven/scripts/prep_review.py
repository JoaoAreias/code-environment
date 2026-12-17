#!/usr/bin/env python3
"""
prep_review.py - deterministic preparation for a Spec Review or a Change Review.

Every precondition the review skills promise runs here, in code, so neither the
human-facing skill nor the reviewer agent has to remember it. On success it
prints a "Review context" block that the trigger pastes, verbatim, into the
reviewer's prompt. On a failed precondition it prints why and exits 1: the
trigger shows that to the human and stops. Missing evidence never degrades
silently.

Usage:
  python3 <skill-dir>/scripts/prep_review.py spec   [feature | path] [--root DIR]
  python3 <skill-dir>/scripts/prep_review.py change [feature] [--root DIR]
          [--base REF] [--no-spec] [--unverified] [--no-sonar]
  python3 <skill-dir>/scripts/prep_review.py verify feature [--root DIR] [--base REF] [--critical]

spec:   requires tasks.md at every scope and design.md at Full (or the older Medium, Large or Complex);
        commits the plan (.specs/features/<feature>/ plus .specs/decisions/,
        .specs/STATE.md, CONTEXT-MAP.md and every CONTEXT.md)
        so a reviewer's stray edit can always be undone, refusing when other
        uncommitted changes exist.
        A path to a file or folder outside .specs/features/ is a foreign plan
        (a folder is one plan made of every *.md in it): it is never written or
        committed, the validators are skipped, and the report goes to
        .specs/reviews/<slug of the path>/spec-review-<n>.md.
change: requires a clean tree, a non-empty Change, a Spec (unless --no-spec), and
        a PASS validation.md (unless --unverified). A FAIL verdict always stops.
        --no-sonar adds a line saying the SonarQube evidence is missing by the
        user's choice, so the reviewer reviews without it (D-fit-smaller-models.24).
verify: prints the Verifier's context: the feature, its plan files and record, the
        diff base, the commands to run, the report path and the number of faults to
        inject, 3, or 5 with --critical (D-fit-smaller-models.53).
spec, change: refresh the graphify graph (graphify-out/ is kept out of git through
        .git/info/exclude) and pick the next run number for the report file.

Exit codes: 0 ready, 1 precondition failed (message says what to do), 2 usage error.
"""

import argparse
import glob
import hashlib
import os
import re
import subprocess
import sys

from phase_start import (SKILL_DIR, Stop, binding_decisions, disposition_status, ensure_graphify, feature_areas,
                         feature_records, features_dir, latest, legacy_sources, must_git, refresh_graph,
                         standard_sources, unreadable_records)
from scenarios_lib import git, spec_is_native, spec_scope
from validate_tasks import FILE_HINT_RE, parse_tasks, parse_tickets

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER_HINT_RE = re.compile(r"`([\w./-]+/)`")  # a folder a Task's Where names, written as `path/`
# Shared planning files the pre-review commit protects next to the feature folder.
# Every file named CONTEXT.md is protected too (see in_plan).
SHARED_PLAN_PATHS = [".specs/decisions/", ".specs/STATE.md", "CONTEXT-MAP.md"]


def list_features(root):
    base = features_dir(root)
    if not os.path.isdir(base):
        return []
    return [d for d in sorted(os.listdir(base)) if os.path.isdir(os.path.join(base, d))]


def dirty_paths(root):
    rc, out, err = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    if rc != 0:
        raise Stop(f"`git status` failed:\n{err}")
    entries = out.split("\0")
    paths, i = [], 0
    while i < len(entries):
        e = entries[i]
        i += 1
        if len(e) < 4:
            continue
        paths.append(e[3:])
        if e[0] in "RC":
            i += 1  # skip the rename/copy source path
    return paths


def next_run(fdir, prefix):
    nums = [int(m.group(1)) for f in os.listdir(fdir) for m in [re.match(prefix + r"-(\d+)\.md$", f)] if m] if os.path.isdir(fdir) else []
    n = max(nums) + 1 if nums else 1
    prev = os.path.join(fdir, f"{prefix}-{n - 1}.md") if nums else None
    return n, os.path.join(fdir, f"{prefix}-{n}.md"), prev


def script_summary(root, *args, keep=25):
    r = subprocess.run([sys.executable, *args], cwd=root, capture_output=True, text=True)
    rc, lines = r.returncode, (r.stdout + r.stderr).splitlines()
    body = [ln for ln in lines if ln.strip()]
    if len(body) > keep:
        body = body[:keep] + [f"... ({len(lines) - keep} more lines; re-run the command for the full list)"]
    return rc, "\n".join(body)


def in_plan(path, plan):
    return os.path.basename(path) == "CONTEXT.md" or any(path == x or path.startswith(x) for x in plan)


def pick_feature(root, feature, changed=None):
    feats = list_features(root)
    if feature:
        if feature not in feats:
            raise Stop(f"no feature `{feature}` under .specs/features/ (have: {', '.join(feats) or 'none'})")
        return feature
    if changed is not None:
        touched = sorted({p.split("/")[2] for p in changed if p.startswith(".specs/features/") and p.count("/") >= 3})
        if len(touched) == 1:
            return touched[0]
        if len(touched) > 1:
            raise Stop(f"the Change touches several features ({', '.join(touched)}); pass one explicitly")
        return None
    dirty = sorted({p.split("/")[2] for p in dirty_paths(root) if p.startswith(".specs/features/") and p.count("/") >= 3})
    if len(dirty) == 1:
        return dirty[0]
    if len(feats) == 1:
        return feats[0]
    raise Stop("cannot tell which feature to review; pass its name "
               f"(features: {', '.join(feats) or 'none'})")


def header(lines, title, root):
    lines.append(f"## Review context ({title})")
    lines.append("")
    lines.append(f"- Repository: `{root}`")
    lines.append(f"- spec-driven skill: `{SKILL_DIR}` (scripts in `scripts/`, Pieces in `pieces/`, Trigger files in `triggers/`)")


def feature_in_path(root, target):
    """Feature name for a path inside .specs/features/<f>/ (the folder or any file in it), else None."""
    if not target:
        return None
    for path in (os.path.realpath(target), os.path.realpath(os.path.join(root, target))):
        parts = os.path.relpath(path, os.path.realpath(features_dir(root))).split(os.sep)
        if parts[0] not in (".", "..") and os.path.exists(path):
            return parts[0]
    return None


def foreign_plan(root, target):
    """Repo-relative path of a foreign plan: `target` names a file or folder outside .specs/features/.

    Returns None when `target` is empty or names a feature (by name or by a path inside its folder).
    """
    if not target or target in list_features(root) or feature_in_path(root, target):
        return None
    path = next((p for p in (os.path.realpath(target), os.path.realpath(os.path.join(root, target))) if os.path.exists(p)), None)
    if path is None:
        raise Stop(f"no feature `{target}` under .specs/features/ and no file or folder at that path "
                   f"(features: {', '.join(list_features(root)) or 'none'})")
    rel = os.path.relpath(path, os.path.realpath(root))
    parts = rel.split(os.sep)
    if rel == "." or parts[0] == "..":
        raise Stop(f"`{target}` is not a plan inside this repository; pass a feature name or the path of a plan file or folder")
    if parts[:2] == [".specs", "features"] and len(parts) > 2:
        return None
    return rel.replace(os.sep, "/")


def snapshot(root, plan, name):
    """Commit the uncommitted plan paths so a stray edit can be undone; return the Reviewed commit line."""
    dirty = dirty_paths(root)
    outside = [p for p in dirty if not in_plan(p, plan)]
    if outside:
        raise Stop("uncommitted changes outside the plan would not be protected by the pre-review commit:\n  "
                   + "\n  ".join(outside[:20]) + "\nCommit or stash them, then retry.")
    if dirty:
        must_git(root, "add", "--", *dirty)
        msg = f"docs(spec): snapshot {name} before spec review"
        rc, out, err = git(root, "commit", "-m", msg)
        if rc != 0:
            raise Stop(f"pre-review commit failed (hooks?):\n{err or out}")
        snap = "plan committed by prep (`" + msg + "`)"
    else:
        snap = "plan already committed"
    return f"- Reviewed commit: `{must_git(root, 'rev-parse', '--short', 'HEAD')}` ({snap})"


def plan_paths(root, feature):
    """The paths a feature's plan touches: the Areas of its Grilling Records and the files and folders its Tasks name."""
    path = os.path.join(features_dir(root), feature, "tasks.md")
    tasks = parse_tasks(open(path, encoding="utf-8").read().splitlines()) if os.path.isfile(path) else {}
    named = [p for t in tasks.values() for p in FILE_HINT_RE.findall(t["where"]) + FOLDER_HINT_RE.findall(t["where"])]
    return list(dict.fromkeys(feature_areas(root, feature) + named))


def decision_lines(root, paths):
    """One line per Decision that binds `paths`, and the legacy decision sources that govern them (D-fit-smaller-models.45, .51)."""
    if paths:
        lines = [f"- Binding Decision: {did} · {title} (`{rel}`)" for did, title, rel in binding_decisions(root, paths)]
        lines = lines or ["- Binding Decisions: none for the paths under review"]
    else:
        lines = ["- Binding Decisions: no paths under review to match against Areas; read `.specs/decisions/summary.md`"]
    lines += [f"- Unreadable Grilling Record: `{rel}` (no Status or Areas line)" for rel in unreadable_records(root)]
    return lines + [f"- Legacy decision source: {src}" for src in legacy_sources(root, paths)]


def feature_target(root, feature):
    """Return (name, report dir, intro lines, decision lines, structural check lines) for a feature's plan."""
    fdir = os.path.join(features_dir(root), feature)
    rel = os.path.relpath(fdir, root)
    if not os.path.isfile(os.path.join(fdir, "spec.md")):
        raise Stop(f"{rel}/spec.md does not exist; finish Specify first")
    spec_text = open(os.path.join(fdir, "spec.md"), encoding="utf-8").read()
    scope = spec_scope(spec_text) or "unknown"
    if not os.path.isfile(os.path.join(fdir, "tasks.md")):
        raise Stop(f"{rel}/tasks.md does not exist; every feature needs Tasks and Tickets before a Spec Review. Run the Tasks phase first")
    if scope in ("Full", "Medium", "Large", "Complex") and not os.path.isfile(os.path.join(fdir, "design.md")):
        raise Stop(f"{rel}/design.md does not exist; a {scope} feature needs a Design before a Spec Review. Run the Design phase first")
    present = [f for f in ("spec.md", "design.md", "tasks.md") if os.path.isfile(os.path.join(fdir, f))]
    intro = [f"- Feature: `{feature}` · scope: {scope}",
             f"- Plan files: {', '.join('`' + rel + '/' + f + '`' for f in present)}"]
    records = feature_records(root, feature)
    decisions = ["- Grilling Records: " + (", ".join(f"`{r}`" for r in records)
                                           or "none named for this feature in `.specs/decisions/summary.md`")]
    if os.path.isfile(os.path.join(fdir, "context.md")):
        decisions.append(f"- Legacy decision source: `{rel}/context.md`")
    if not spec_is_native(spec_text):
        decisions.append("- Decisions log: `.specs/STATE.md`" if os.path.isfile(os.path.join(root, ".specs", "STATE.md")) else "- Decisions log: none")
    decisions += decision_lines(root, plan_paths(root, feature))
    checks = []
    for script in ("validate_spec.py", "validate_tasks.py"):
        rc, text = script_summary(root, os.path.join(HERE, script), feature, "--root", root)
        checks += [f"`{script}` exit {rc}:", "```", text, "```"]
    return feature, fdir, intro, decisions, checks


def report_slug(root, rel, slug):
    """Report folder slug for a foreign plan. Each folder records its plan in `source.txt`; when the folder
    already belongs to a different plan path, append a short hash of `rel` so two plans never share history.
    Writes `source.txt` for the folder it returns when the file is missing."""
    def owner(name):
        src = os.path.join(root, ".specs", "reviews", name, "source.txt")
        return open(src, encoding="utf-8").read().strip() if os.path.isfile(src) else None
    taken = owner(slug)
    if taken is not None and taken != rel:
        slug = f"{slug}-{hashlib.sha1(rel.encode('utf-8')).hexdigest()[:8]}"
    if owner(slug) is None:
        folder = os.path.join(root, ".specs", "reviews", slug)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "source.txt"), "w", encoding="utf-8") as f:
            f.write(rel + "\n")
    return slug


def foreign_target(root, rel):
    """Return the same tuple as feature_target for a foreign plan. The plan is only read, never written or committed.

    For an OpenSpec change (`openspec/changes/<name>/`), the intro also names, per `specs/<capability>/` folder in it,
    the current spec `openspec/specs/<capability>/spec.md`, or says the capability is new when that file is missing.
    """
    path = os.path.join(root, rel)
    if os.path.isdir(path):
        files = sorted(os.path.relpath(p, root).replace(os.sep, "/")
                       for p in glob.glob(os.path.join(glob.escape(path), "**", "*.md"), recursive=True) if os.path.isfile(p))
        if not files:
            raise Stop(f"`{rel}` holds no markdown files, so there is no plan to review")
        stem = rel
    else:
        files, stem = [rel], os.path.splitext(rel)[0]
    dirty = [p for p in dirty_paths(root) if p in files]
    if dirty:
        raise Stop("the foreign plan has uncommitted changes, and prep never commits a plan it does not own:\n  "
                   + "\n  ".join(dirty) + "\nCommit or stash them, then retry.")
    slug = report_slug(root, rel, re.sub(r"[^A-Za-z0-9]+", "-", stem).strip("-"))
    intro = [f"- Plan: `{rel}` · foreign (not written by spec-driven): review it as it is and never edit it",
             f"- Plan files: {', '.join('`' + f + '`' for f in files)}"]
    parts = rel.split("/")
    if parts[:2] == ["openspec", "changes"] and len(parts) == 3:  # an OpenSpec change: name each capability's current spec
        for cap in sorted(os.path.basename(d) for d in glob.glob(os.path.join(glob.escape(path), "specs", "*")) if os.path.isdir(d)):
            current = f"openspec/specs/{cap}/spec.md"
            intro.append(f"- Current spec for `{cap}`: `{current}`" if os.path.isfile(os.path.join(root, current))
                         else f"- New capability `{cap}`: no current spec")
    checks = ["Skipped: the plan is foreign (not written by spec-driven), so `validate_spec.py` and `validate_tasks.py`, "
              "which check spec-driven's own file format, do not apply."]
    return slug, os.path.join(root, ".specs", "reviews", slug), intro, decision_lines(root, files), checks


def prep_spec(args, root):
    foreign = foreign_plan(root, args.feature)
    name, rdir, intro, decisions, checks = (foreign_target(root, foreign) if foreign
                                            else feature_target(root, pick_feature(root, feature_in_path(root, args.feature) or args.feature)))
    reviewed = snapshot(root, [os.path.relpath(rdir, root) + "/", *SHARED_PLAN_PATHS], name)
    graph = refresh_graph(root)
    n, report, prev = next_run(rdir, "spec-review")
    standards, lint = standard_sources(root)

    out = []
    header(out, "Spec Review", root)
    out += [
        *intro,
        reviewed,
        f"- Run: SR{n} · write the report to `{os.path.relpath(report, root)}` · Finding IDs `SR{n}-F1`, `SR{n}-F2`, ...",
        f"- Previous run: `{os.path.relpath(prev, root)}`" if prev else "- Previous run: none",
        *decisions,
        f"- Repo Standard sources: {', '.join('`' + s + '`' for s in standards) or 'none found'}",
        f"- Lint/format configs: {', '.join('`' + s + '`' for s in lint) or 'none found'}",
        f"- Graph: {graph}",
        "",
        "### Structural checks",
        "",
        *checks,
    ]
    return "\n".join(out)


def resolve_base(root, base, fdir=None):
    if base:
        return must_git(root, "rev-parse", "--verify", base + "^{commit}"), base
    for ref in ("origin/HEAD", "origin/main", "origin/master", "main", "master"):
        rc, out, _ = git(root, "rev-parse", "--verify", "--quiet", ref + "^{commit}")
        if rc == 0:
            rc, mb, _ = git(root, "merge-base", "HEAD", ref)
            if rc == 0 and mb.strip():
                return mb.strip(), f"merge-base with {ref}"
    if fdir:  # no default branch: the Change starts after the latest Spec Review report was committed
        rc, out, _ = git(root, "log", "-1", "--format=%H", "--", os.path.join(os.path.relpath(fdir, root), "spec-review-*.md"))
        if rc == 0 and out.strip():
            return out.strip(), "the commit of the latest Spec Review report"
    raise Stop("cannot find a base for the Change; pass --base <ref>")


def outside_tasks(root, feature, changed):
    """The changed files that no Task's Where names (D-fit-smaller-models.56).

    Files under .specs/ are left out, and a file under a folder that a Where names counts as named.
    """
    path = os.path.join(features_dir(root), feature, "tasks.md")
    tasks = parse_tasks(open(path, encoding="utf-8").read().splitlines()) if os.path.isfile(path) else {}
    wheres = [t["where"] for t in tasks.values()]
    files = {f for w in wheres for f in FILE_HINT_RE.findall(w)}
    folders = {d for w in wheres for d in FOLDER_HINT_RE.findall(w)}
    return [p for p in changed
            if not p.startswith(".specs/") and p not in files and not any(p.startswith(d) for d in folders)]


def prep_change(args, root):
    if dirty_paths(root):
        raise Stop("the working tree has uncommitted changes. A Change Review reads committed history only;\n"
                   "commit (or stash) them, then retry. Recovery from a reviewer's stray edit relies on a clean start.")
    base_sha, base_label = resolve_base(root, args.base)
    head = must_git(root, "rev-parse", "HEAD")
    if base_sha == head:
        raise Stop(f"the Change is empty: HEAD equals the base ({base_label})")
    changed = [p for p in must_git(root, "diff", "--name-only", "--no-ext-diff", f"{base_sha}...HEAD").splitlines() if p]
    if not changed:
        raise Stop(f"the Change is empty against {base_label}")

    feature, fdir = None, None
    if not args.no_spec:
        feature = pick_feature(root, args.feature, changed=changed)
        if not feature:
            raise Stop("no feature Spec found for this Change (no `.specs/features/<feature>/` touched).\n"
                       "Pass the feature name, or re-run with `--no-spec`: Spec-dependent checks are then marked "
                       "\"not assessable\" and the PR description and commits serve as Claims.")
        fdir = os.path.join(features_dir(root), feature)
        if not os.path.isfile(os.path.join(fdir, "spec.md")):
            raise Stop(f".specs/features/{feature}/spec.md does not exist; pass the right feature or use --no-spec")

    verifier = "not applicable (--no-spec)"
    if fdir:
        vpath = os.path.join(fdir, "validation.md")
        if not os.path.isfile(vpath):
            if not args.unverified:
                raise Stop("no validation.md: the Verifier never ran for this feature. Choose one:\n"
                           "  1. run the Verifier first (spec-driven Execute step 9), then retry; or\n"
                           "  2. re-run with `--unverified`: Functional Correctness and Verification are marked \"unverified\".")
            verifier = "MISSING - reviewing with --unverified: mark Functional Correctness and Verification \"unverified\""
        else:
            sys.path.insert(0, HERE)
            from validate_state import _verdict  # noqa: E402
            v = _verdict(open(vpath, encoding="utf-8", errors="replace").read())
            if v == "fail":
                raise Stop("validation.md says FAIL. Fix the Verifier's ranked gaps first; reviewing a Change known to be broken wastes the review.")
            if v != "pass":
                raise Stop("validation.md has no filled PASS verdict; complete the Verifier run first (or use --unverified).")
            verifier = f"PASS (`{os.path.relpath(vpath, root)}`)"

    graph = refresh_graph(root)
    if fdir:
        rdir = fdir
    else:
        branch = re.sub(r"[^A-Za-z0-9._-]+", "-", must_git(root, "rev-parse", "--abbrev-ref", "HEAD")) or "detached"
        rdir = os.path.join(must_git(root, "rev-parse", "--absolute-git-dir"), "spec-driven", "reviews", branch)
        os.makedirs(rdir, exist_ok=True)
    n, report, prev = next_run(rdir, "change-review")
    standards, lint = standard_sources(root)
    commits = must_git(root, "log", "--oneline", "--no-decorate", f"{base_sha}..HEAD")
    stat = must_git(root, "diff", "--shortstat", f"{base_sha}...HEAD")

    out = []
    header(out, "Change Review", root)
    out += [
        f"- Feature: `{feature}` (`.specs/features/{feature}/`)" if feature else "- Feature: none (`--no-spec`): Spec-dependent checks are \"not assessable\"; use the PR description and commit messages as Claims",
        f"- Base: `{base_sha[:12]}` ({base_label}) · Head: `{head[:12]}` · {stat}",
        f"- Diff: `git diff {base_sha[:12]}...HEAD`",
        f"- Verifier: {verifier}",
        *decision_lines(root, changed),
    ]
    if args.no_sonar:
        out.append("- SonarQube: the evidence is missing by the user's choice; review without it and say so in the report")
    if fdir:
        sr = latest(fdir, "spec-review")
        if not sr:
            out.append("- Spec Review: NONE ran for this feature - flag it under Truthful Reporting; it does not block")
        else:
            total, open_ids = disposition_status(sr)
            out.append(f"- Spec Review: `{os.path.relpath(sr, root)}` · {total} Finding(s)"
                       + (f" · WITHOUT Disposition: {', '.join(open_ids)} (flag it)" if open_ids else " · all have Dispositions"))
        outside = outside_tasks(root, feature, changed)
        out.append("- Changed outside every Task: " + (", ".join(f"`{p}`" for p in outside) or "none"))
    out += [
        f"- Run: CR{n} · write the report to `{report if not fdir else os.path.relpath(report, root)}` · Finding IDs `CR{n}-F1`, ...",
        f"- Previous run: `{prev if not fdir else os.path.relpath(prev, root)}`" if prev else "- Previous run: none",
        f"- Repo Standard sources: {', '.join('`' + s + '`' for s in standards) or 'none found'}",
        f"- Lint/format configs: {', '.join('`' + s + '`' for s in lint) or 'none found'}",
        f"- Graph: {graph}",
        "",
        "### Commits",
        "",
        "```",
        commits,
        "```",
    ]
    if feature:
        rc, text = script_summary(root, os.path.join(HERE, "validate_scenarios.py"), feature, "--root", root, "--since", base_sha)
        out += ["", "### Scenario check", "", f"`validate_scenarios.py {feature} --since {base_sha[:12]}` exit {rc}:", "```", text, "```"]
    return "\n".join(out)


def refix_lines(fdir, rel):
    """The lines of a re-verification round: the feature has a report and its last Ticket is a fix Ticket (D-fit-smaller-models.59)."""
    tpath, report = os.path.join(fdir, "tasks.md"), os.path.join(fdir, "validation.md")
    if not (os.path.isfile(tpath) and os.path.isfile(report)):
        return []
    lines = open(tpath, encoding="utf-8").read().splitlines()
    tasks, tickets = parse_tasks(lines), parse_tickets(lines)
    if not tickets:
        return []
    kid, ticket = tickets[-1]
    fixing = [tasks[t] for t in ticket["tasks"] if t in tasks]
    if not fixing or not all(t.get("fixes") for t in fixing):
        return []
    out = [f"- Round: re-verification of fix Ticket {kid}, starting from the report at `{rel}/validation.md`"]
    for tid in ticket["tasks"]:
        t = tasks[tid]
        out.append(f"- Fix Task: {tid} · fixes {t['fixes']} · Scenarios: {', '.join(sorted(t['scenarios'] or [])) or 'none'}")
    return out


def prep_verify(args, root):
    """The Verifier's context, so the author never writes the Verifier's prompt (D-fit-smaller-models.8)."""
    feature = pick_feature(root, args.feature)
    fdir = os.path.join(features_dir(root), feature)
    rel = os.path.relpath(fdir, root)
    present = [f for f in ("spec.md", "design.md", "tasks.md") if os.path.isfile(os.path.join(fdir, f))]
    if "spec.md" not in present:
        raise Stop(f"{rel}/spec.md does not exist; there is nothing to verify against")
    records = feature_records(root, feature)
    base_sha, base_label = resolve_base(root, args.base, fdir)
    script = os.path.join(SKILL_DIR, "scripts")
    refix = refix_lines(fdir, rel)
    out = []
    header(out, "Verification", root)
    out += [
        f"- Feature: `{feature}`",
        f"- Plan files: {', '.join('`' + rel + '/' + f + '`' for f in present)}",
        "- Grilling Records: " + (", ".join(f"`{r}`" for r in records)
                                  or "none named for this feature in `.specs/decisions/summary.md`"),
        f"- Base: `{base_sha[:12]}` ({base_label}) · Head: `{must_git(root, 'rev-parse', '--short=12', 'HEAD')}`",
        f"- Diff: `git diff {base_sha[:12]}...HEAD`",
        f"- Report: write `{rel}/validation.md` and no other file",
        *decision_lines(root, plan_paths(root, feature)),
        *refix,
        "",
        "### Commands",
        "",
        "- The gate commands in the `## Gate Check Commands` section of `tasks.md`",
        f"- `python3 {script}/validate_scenarios.py {feature} --root {root} --since {base_sha[:12]}`",
        f"- `python3 {script}/validate_scenarios.py --all --root {root}`",
        f"- `python3 {script}/validate_state.py {feature} --root {root}`, after the report is written",
        "",
        ("Faults to inject: no new fault; re-plant only a surviving fault that the report lists as a failed item" if refix
         else f"Faults to inject: {5 if args.critical else 3}"),
    ]
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(prog="prep_review.py", description="Preconditions and context for a review run.")
    p.add_argument("mode", choices=["spec", "change", "verify"])
    p.add_argument("feature", nargs="?", default=None)
    p.add_argument("--root", default=".")
    p.add_argument("--base", default=None)
    p.add_argument("--no-spec", action="store_true")
    p.add_argument("--unverified", action="store_true")
    p.add_argument("--no-sonar", action="store_true")
    p.add_argument("--critical", action="store_true")
    args = p.parse_args(argv)
    root = os.path.abspath(args.root)
    rc, top, _ = git(root, "rev-parse", "--show-toplevel")
    if rc != 0:
        print("STOP: not inside a git repository.", file=sys.stderr)
        return 1
    root = top.strip()
    try:
        ensure_graphify(root)
        text = {"spec": prep_spec, "change": prep_change, "verify": prep_verify}[args.mode](args, root)
    except Stop as e:
        print(f"STOP: {e}")
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
