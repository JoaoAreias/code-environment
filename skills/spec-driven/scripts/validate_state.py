#!/usr/bin/env python3
"""
validate_state.py - deterministic completion gate for a feature.

The skill's strongest invariant is "the Verifier is always-on, never prompted;
Execute is not done until validation.md reports PASS." That is prose the model
must remember. This turns it into a checkable pass/fail the closing step runs
automatically, so declaring a feature done without a real Verifier report fails
loudly instead of slipping through.

It does NOT merely check that validation.md exists - a report that exists but is
empty, still holds the template placeholder, or has no evidence would pass a
shallow existence check while proving nothing. This gate requires a filled
verdict line that states a pass (`**Verdict**: PASS`, or `**Overall**: ✅ Ready`
in a report written before D-fit-smaller-models.10), at least one file:line
evidence citation, the line `**Verifier**: independent sub-agent` that the
Verifier sub-agent writes, and, when the feature has a `test` Scenario, a
discrimination sensor result line. It also runs the Scenario check for the
feature and the check across every feature (validate_scenarios.py, and its
--all mode), and fails when either fails, whatever the report says.

Operates only on the .specs/ markdown artifacts (stack- and tool-agnostic). No
dependencies. Run from the project root (the dir that contains .specs), or pass
--root. Meant to be invoked by the skill as the closing gate of Execute, the
same way lessons.py is invoked at distillation - not a manual step.

Usage:
  python3 <skill-dir>/scripts/validate_state.py [feature]
  python3 <skill-dir>/scripts/validate_state.py

  Invoke from the skill directory that ships this script (not the project root).
  Pass --root when cwd is not the project that contains .specs/.

Exit codes: 0 ok, 1 a completed feature is missing a real PASS report,
            2 usage error.
"""

import argparse
import os
import re
import sys

from scenarios_lib import parse_spec
from validate_scenarios import run as scenario_check

# A file:line citation: a path with an extension, then :<line>. e.g. src/a.ts:42
EVIDENCE_RE = re.compile(r"[\w./-]+\.[A-Za-z0-9]+:\d+")
# The line the Verifier writes to say it ran as a separate sub-agent (author != verifier).
VERIFIER_LINE = "**Verifier**: independent sub-agent"


def _feature_dirs(root):
    base = os.path.join(root, ".specs", "features")
    if not os.path.isdir(base):
        return base, []
    dirs = [
        d for d in sorted(os.listdir(base))
        if os.path.isdir(os.path.join(base, d))
    ]
    return base, dirs


def _verdict(text):
    """Return 'pass', 'fail', 'unfilled', or None from a validation report.

    The verdict is the report's `**Verdict**:` line, or the `**Overall**:` line of a
    report written before D-fit-smaller-models.10. A report with neither has no verdict.
    """
    for label, passed in (("Verdict", r"\bPASS\b"), ("Overall", r"(?<!not )\bready\b")):
        m = re.search(r"^\s*\*\*" + label + r"\*\*\s*:\s*(.*)$", text, re.MULTILINE)
        if not m:
            continue
        value = m.group(1)
        if "|" in value:
            return "unfilled"  # the template placeholder "[PASS | FAIL]"
        return "pass" if re.search(passed, value, re.IGNORECASE) and not re.search(r"\bFAIL\b|not ready", value, re.IGNORECASE) else "fail"
    return None


def _has_sensor_result(text):
    """A sensor result line: `**Sensor**:`, `**Sensor result**:`, `**Sensor outcome**:`, or a `**Result**:` line that counts kills."""
    return any(re.match(r"\*\*Sensor(?: result| outcome)?\*\*\s*:", ln.strip(), re.IGNORECASE)
               or re.match(r"\*\*Result\*\*\s*:.*\bkilled\b", ln.strip(), re.IGNORECASE)
               for ln in text.splitlines())


def _has_test_scenario(fdir):
    spec = os.path.join(fdir, "spec.md")
    if not os.path.isfile(spec):
        return False
    scenarios = parse_spec(open(spec, encoding="utf-8", errors="replace").read())["scenarios"]
    return any(sc["proof"] == "test" for sc in scenarios.values())


def _appears_complete(fdir):
    """Conservative completeness heuristic for the cross-check mode.

    A feature 'appears complete' if it already has a validation.md, or if it has
    a tasks.md with at least one task and no unchecked '- [ ]' boxes left. When
    the signal is ambiguous (no tasks.md, Tasks phase skipped), returns False so
    an in-flight feature is never falsely flagged.
    """
    if os.path.exists(os.path.join(fdir, "validation.md")):
        return True
    tasks = os.path.join(fdir, "tasks.md")
    if not os.path.exists(tasks):
        return False
    body = open(tasks, encoding="utf-8", errors="replace").read()
    if not re.search(r"^#{2,4}\s+T\d+\s*:", body, re.MULTILINE):
        return False
    if re.search(r"^\s*-\s*\[\s\]", body, re.MULTILINE):
        return False  # unchecked box remains -> still in progress
    return True


def _check_feature(fdir, name):
    """Return list of error strings for one feature (empty = pass)."""
    errors = []
    vpath = os.path.join(fdir, "validation.md")
    if not os.path.exists(vpath):
        errors.append(
            f"{name}: no validation.md - Execute is not done until the Verifier "
            f"writes it (author != verifier). Dispatch validation before marking done."
        )
        return errors
    text = open(vpath, encoding="utf-8", errors="replace").read()
    verdict = _verdict(text)
    if verdict is None:
        errors.append(f"{name}: validation.md has no '**Verdict**:' line (or the '**Overall**:' line of an older report)")
    elif verdict == "unfilled":
        errors.append(f"{name}: validation.md verdict is still the template placeholder '[PASS | FAIL]' - not filled")
    elif verdict == "fail":
        errors.append(f"{name}: the report's verdict is not a pass - route the ranked gaps to fix tasks, then re-verify (feature is not done)")
    if verdict == "pass" and not EVIDENCE_RE.search(text):
        errors.append(f"{name}: validation.md is PASS but cites no file:line evidence - evidence-or-zero not satisfied")
    if _has_test_scenario(fdir) and not _has_sensor_result(text):
        errors.append(f"{name}: the sensor result is missing - a feature with a test Scenario needs the discrimination sensor's result line")
    if not any(ln.strip().startswith(VERIFIER_LINE) for ln in text.splitlines()):
        errors.append(f"{name}: validation.md lacks the line '{VERIFIER_LINE}' - only a separate "
                      f"Verifier sub-agent passes a feature (author != verifier)")
    return errors


def _scenario_errors(root, fdir, name):
    """The errors of the Scenario check for the feature and of the check across every feature (D-fit-smaller-models.9)."""
    own = []
    if os.path.isfile(os.path.join(fdir, "spec.md")):  # without a spec the feature has no Scenario to check
        own, _, _ = scenario_check(root, fdir, None, None, True, None, False)
        own = [f"{name}: Scenario check: {e}" for e in own]
    every, _, _ = scenario_check(root, None, None, None, True, None, True)
    return own + [f"Scenario check across every feature: {e}" for e in every]


def _resolve(root, feature):
    base, dirs = _feature_dirs(root)
    if not os.path.isdir(base):
        print(f"validate_state: no {base} directory - nothing to check.")
        return []
    if feature:
        fdir = feature if os.path.isdir(feature) else os.path.join(base, feature)
        if not os.path.isdir(fdir):
            print(f"validate_state: feature not found: {feature}", file=sys.stderr)
            raise SystemExit(2)
        return [(fdir, os.path.basename(fdir.rstrip("/")))]
    if len(dirs) == 1:
        return [(os.path.join(base, dirs[0]), dirs[0])]
    if not dirs:
        print("validate_state: no features under .specs/features/ - nothing to check.")
        return []
    # Cross-check mode: only features that appear complete.
    picked = [(os.path.join(base, d), d) for d in dirs if _appears_complete(os.path.join(base, d))]
    if not picked:
        print("validate_state: no completed feature detected (all in progress) - nothing to gate.")
    return picked


def main(argv=None):
    p = argparse.ArgumentParser(prog="validate_state.py", description="Deterministic completion gate: a done feature must have a real PASS validation report.")
    p.add_argument("feature", nargs="?", default=None, help="Feature dir or name (default: sole feature, else cross-check all completed)")
    p.add_argument("--root", default=".", help="Project root containing .specs/ (default: current dir)")
    args = p.parse_args(argv)
    root = os.path.abspath(args.root)

    targets = _resolve(root, args.feature)
    all_errors = []
    for fdir, name in targets:
        all_errors += _check_feature(fdir, name)
        all_errors += [e for e in _scenario_errors(root, fdir, name) if e not in all_errors]

    for e in all_errors:
        print(f"  ERROR {e}")
    n = len(all_errors)
    checked = ", ".join(name for _, name in targets) or "(none)"
    print(f"\nvalidate_state: {n} error(s) across [{checked}]")
    return 1 if n else 0


if __name__ == "__main__":
    raise SystemExit(main())
