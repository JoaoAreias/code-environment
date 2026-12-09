#!/usr/bin/env python3
"""
validate_scenarios.py - cross-check tests against the Spec's Scenarios.

Scenarios, not tests, are the contract. Every test proves exactly one Scenario
and carries its ID plus Given/When/Then text in a comment or docstring. Scenario
IDs are local to a feature: a test proves the Scenario of its ID whose text it carries.

    def test_rejects_expired_card():
        \"\"\"
        Scenario: PAY-01.S2
          Given a card that expired last month
          When the customer pays
          Then the payment is declined with "card_expired"
        \"\"\"

What it checks (heuristic, stack-agnostic):
  ERROR  - a test names a Scenario ID that no spec defines
  ERROR  - a test's Given/When/Then text drifted from the spec (or is missing)
  ERROR  - a test claims more than one Scenario
  ERROR  - a test carries the ID and text of a Scenario marked `**Proof**: retired`
  ERROR  - a Scenario of this feature has no test proving it (skip with --no-missing);
           with --all, a `test` Scenario of any feature, named with its feature
           (a Scenario marked `**Proof**: retired` needs no test and no validation.md row)
  ERROR  - a Scenario marked `**Proof**: inspect` does not have exactly one row with
           Result PASS in the Scenario-Anchored table of the feature's validation.md
           (the table is found by its `Scenario` and `Result` headers)
  ERROR  - with --since: a test added or modified since REF claims no Scenario
           (Unclaimed Test touched by the Change; claim it or drop it)
  WARN   - several tests claim the same Scenario
  WARN   - with --all --since: a missing or drifted test of a Scenario whose ID and text
           no test carried at REF (a break that predates REF); it is an ERROR when a
           test at REF carried them
  INFO   - count of Grandfathered Tests (no Scenario, untouched)

Usage:
  python3 <skill-dir>/scripts/validate_scenarios.py [feature] [--all] [--root DIR]
          [--since REF] [--only ID[,ID...]] [--no-missing] [--tests PATH ...]

  feature       Feature name under .specs/features/ (auto-detected when only one).
  --all         Check the `test` Scenarios of every feature for a missing test; takes no
                feature and no --only. `inspect` Scenarios are not re-checked.
  --since REF   Git ref; tests touched between REF and the working tree must be claimed.
                With --all, breaks that predate REF are warnings.
  --only IDS    Limit the missing-proof check to these Scenario IDs (per-task gate).
  --no-missing  Skip the missing-proof check (e.g. before Execute).
  --tests       Explicit test files (default: git-tracked + untracked files that look like tests).

Exit codes: 0 pass, 1 errors found, 2 usage error.
"""

import argparse
import os
import re
import sys

from scenarios_lib import (SCEN_ID_RE, changed_lines, find_tables, git, is_test_path, load_all_specs,
                           parse_spec, parse_test_file, tracked_and_untracked)


def resolve_feature(root, feature):
    base = os.path.join(root, ".specs", "features")
    if feature:
        path = feature if os.path.isfile(os.path.join(feature, "spec.md")) else os.path.join(base, feature)
        return os.path.basename(os.path.normpath(path)), os.path.join(path, "spec.md")
    feats = [d for d in sorted(os.listdir(base)) if os.path.isfile(os.path.join(base, d, "spec.md"))] if os.path.isdir(base) else []
    if len(feats) == 1:
        return feats[0], os.path.join(base, feats[0], "spec.md")
    return None, None


def inspect_results(validation_path):
    """Map Scenario ID -> list of Result cells (marks stripped) from the Scenario-Anchored table.

    Returns None when validation.md or the table is missing.
    """
    if not os.path.isfile(validation_path):
        return None
    lines = open(validation_path, encoding="utf-8", errors="replace").read().splitlines()
    tables = find_tables(lines, "Scenario", "Result")
    if not tables:
        return None
    results = {}
    for row in (r for t in tables for r in t):
        m = SCEN_ID_RE.search(row.get("scenario", ""))
        if m:
            result = re.sub(r"^[^A-Za-z]+", "", re.sub(r"[*`]", "", row.get("result", ""))).strip()
            results.setdefault(m.group(0), []).append(result)
    return results


def check_inspect(sid, results):
    """Return the error for an inspect Scenario, or None when exactly one PASS row proves it."""
    if results is None:
        return f"Scenario {sid} (inspect) has no proof: validation.md has no table with Scenario and Result headers"
    rows = results.get(sid, [])
    if not rows:
        return f"Scenario {sid} (inspect) has no row in validation.md's Scenario-Anchored table"
    if len(rows) > 1:
        return f"Scenario {sid} has more than one row in validation.md's Scenario-Anchored table ({', '.join(rows)})"
    if rows[0].upper() != "PASS":
        return f"Scenario {sid} (inspect) is not proven: its validation.md Result is '{rows[0]}', not PASS"
    return None


def base_claims(root, since):
    """Return the (Scenario ID, steps) pairs that the test files of commit `since` carried."""
    carried = set()
    _, out, _ = git(root, "ls-tree", "-r", "--name-only", since)
    for rel in (f for f in out.splitlines() if is_test_path(f)):
        _, text, _ = git(root, "show", f"{since}:./{rel}")
        for t in parse_test_file(text):
            carried.update((sid, tuple(steps)) for sid, steps in t["claims"].items())
    return carried


def run(root, feature, since=None, only=None, check_missing=True, tests=None, all_features=False):
    errors, warnings, infos = [], [], []
    index = load_all_specs(root)
    if not all_features:
        name, spec_path = resolve_feature(root, feature)
        if not spec_path or not os.path.isfile(spec_path):
            raise SystemExit("validate_scenarios: could not locate the feature spec; pass the feature name")
        own = parse_spec(open(spec_path, encoding="utf-8", errors="replace").read())["scenarios"]

    files = tests if tests else [f for f in tracked_and_untracked(root) if is_test_path(f)]
    touched = changed_lines(root, since, files) if since else {}
    claimed_by = {}      # (feature, Scenario ID) -> tests carrying that Scenario's ID and text
    drifted = []         # (Scenario ID, message) per test whose text matches no Scenario of that ID
    grandfathered = 0
    for rel in files:
        path = os.path.join(root, rel)
        if not os.path.isfile(path):
            continue
        for t in parse_test_file(open(path, encoding="utf-8", errors="replace").read()):
            where = f"{rel}:{t['line']} {t['name']}"
            claims = t["claims"]
            if len(claims) > 1:
                errors.append(f"{where}: claims {len(claims)} Scenarios ({', '.join(sorted(claims))}); a test proves exactly one")
            for sid, steps in claims.items():
                if sid not in index:
                    errors.append(f"{where}: Scenario {sid} is not defined in any spec")
                    continue
                match = next(((feat, sc) for feat, sc in index[sid] if sc["steps"] == steps), None)
                if not steps:
                    drifted.append((sid, f"{where}: Scenario {sid} has no Given/When/Then text; copy it from the spec"))
                elif match is None:
                    specs = "".join(f"      spec ({feat}): {' | '.join(sc['steps'])}\n" for feat, sc in index[sid])
                    drifted.append((sid, f"{where}: Scenario {sid} text drifted from the spec\n{specs}"
                                         f"      test: {' | '.join(steps)}"))
                else:
                    claimed_by.setdefault((match[0], sid), []).append(where)
                    if match[1]["proof"] == "retired":
                        errors.append(f"{where}: Scenario {sid} is retired; remove the test or the claim")
            if not claims:
                lines = touched.get(rel, set())
                if since and any(t["start"] <= ln <= t["end"] for ln in lines):
                    errors.append(f"{where}: Unclaimed Test touched since {since}; back-fill a Scenario in the spec or drop the test")
                else:
                    grandfathered += 1

    unmatched = {sid for sid, _ in drifted}
    if all_features:
        carried = base_claims(root, since) if since else set()
        checked = sorted((feat, sid, tuple(sc["steps"]))
                         for sid, defs in index.items() for feat, sc in defs if sc["proof"] == "test")
        unproven = [c for c in checked if c[:2] not in claimed_by]
        # A break predates the base when no test at the base carried the Scenario's ID and text.
        old = {c for c in unproven if since and c[1:] not in carried}
        problems = []
        for sid, msg in drifted:
            mine = [c for c in unproven if c[1] == sid]
            problems.append((msg, bool(mine) and all(c in old for c in mine)))
        problems += [(f"Scenario {c[1]} of feature {c[0]} has no test proving it", c in old)
                     for c in unproven if check_missing and c[1] not in unmatched]
        for msg, predates in problems:
            if predates:
                warnings.append(f"pre-existing (no test carried it at {since}): {msg}")
            else:
                errors.append(msg)
        infos.append(f"{len(checked)} test Scenario(s) in every feature; {len(checked) - len(unproven)} proven; "
                     f"{grandfathered} test(s) without a Scenario left untouched (Grandfathered or outside --since)")
        return errors, warnings, infos

    errors += [msg for _, msg in drifted]
    wanted = set(own) if not only else {s for s in only if s in own}
    for sid in sorted(set(only or ()) - set(own)):
        errors.append(f"--only names {sid}, which {name}'s spec does not define")
    proven = {s for s in own if (name, s) in claimed_by and own[s]["proof"] == "test"}
    if check_missing:
        results = inspect_results(os.path.join(os.path.dirname(spec_path), "validation.md"))
        for sid in sorted(wanted):
            if own[sid]["proof"] == "retired":
                continue
            if own[sid]["proof"] == "inspect":
                error = check_inspect(sid, results)
                if error:
                    errors.append(error)
                else:
                    proven.add(sid)
            elif (name, sid) not in claimed_by and sid not in unmatched:
                errors.append(f"Scenario {sid} has no test proving it")
    for (feat, sid), where in sorted(claimed_by.items()):
        if len(where) > 1 and feat == name:
            warnings.append(f"Scenario {sid} is claimed by {len(where)} tests: {', '.join(where)}")
    infos.append(f"{len(own)} Scenario(s) in {name}; {len(proven)} proven; "
                 f"{grandfathered} test(s) without a Scenario left untouched (Grandfathered or outside --since)")
    return errors, warnings, infos


def main(argv=None):
    p = argparse.ArgumentParser(prog="validate_scenarios.py", description="Cross-check tests against spec Scenarios.")
    p.add_argument("feature", nargs="?", default=None)
    p.add_argument("--all", action="store_true", dest="all_features")
    p.add_argument("--root", default=".")
    p.add_argument("--since", default=None)
    p.add_argument("--only", default="")
    p.add_argument("--no-missing", action="store_true")
    p.add_argument("--tests", nargs="*", default=None)
    args = p.parse_args(argv)
    root = os.path.abspath(args.root)
    only = [s.strip() for s in args.only.split(",") if s.strip()] or None
    if args.all_features and (args.feature or only):
        p.error("--all checks every feature: it takes no feature and no --only")
    errors, warnings, infos = run(root, args.feature, args.since, only, not args.no_missing, args.tests,
                                  args.all_features)
    for i in infos:
        print(f"  INFO  {i}")
    for w in warnings:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  ERROR {e}")
    print(f"\nvalidate_scenarios: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
