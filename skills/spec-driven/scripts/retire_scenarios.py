#!/usr/bin/env python3
"""Retire Scenarios in a feature's spec.md: set `**Proof**: retired`, keep the text, add a `**Changed**` line.

Usage: python3 <skill-dir>/scripts/retire_scenarios.py <owning feature> --by <feature> --reason "<why>" [--ids A-01.S1,B-02.S1 | --unproven] [--root .]

`--unproven` retires only the `test` Scenarios of the owning feature whose one fault is that no test proves them.
A Scenario that shares one Proof line with others gets a Proof line of its own, and a note that follows it
stays apart after a blank line.
"""
import argparse, datetime, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCEN = re.compile(r"^\s*Scenario:\s*([A-Z][A-Z0-9]*-\d+\.S\d+)\b")


def unproven(root, feature):
    """The `test` Scenarios the Scenario check fails only because no test proves them; its other messages are left alone."""
    out = subprocess.run([sys.executable, os.path.join(HERE, "validate_scenarios.py"), feature, "--root", root],
                         capture_output=True, text=True).stdout
    return set(re.findall(r"(?m)^\s*ERROR Scenario ([A-Z][A-Z0-9]*-\d+\.S\d+) has no test proving it$", out))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("feature"); p.add_argument("--by", required=True); p.add_argument("--reason", required=True)
    p.add_argument("--ids", default=""); p.add_argument("--unproven", action="store_true"); p.add_argument("--root", default=".")
    a = p.parse_args()
    path = os.path.join(a.root, ".specs", "features", a.feature, "spec.md")
    ids = {i.strip() for i in a.ids.split(",") if i.strip()} | (unproven(a.root, a.feature) if a.unproven else set())
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = f"**Changed**: {datetime.date.today().isoformat()} by {a.by}: retired; {a.reason}"
    out, done, i = [], [], 0
    while i < len(lines):
        m = SCEN.match(lines[i])
        if not (m and m.group(1) in ids):
            out.append(lines[i]); i += 1; continue
        sid, indent = m.group(1), re.match(r"\s*", lines[i]).group(0)
        j = i
        while j < len(lines) and not lines[j].strip().startswith("```"):   # to the end of the gherkin block
            j += 1
        k = j + 1
        while k < len(lines) and not lines[k].strip():
            k += 1
        out += lines[i:j + 1] + ["", f"{indent}**Proof**: retired", "", f"{indent}{changed}"]
        if k < len(lines) and lines[k].strip().startswith("**Proof**:"):
            k += 1   # replace its own Proof line
        if k < len(lines) and lines[k].strip():
            out.append("")   # a note, or the next Scenario that shared the Proof line, stays apart
        i = k; done.append(sid)
    open(path, "w", encoding="utf-8").write("\n".join(out))
    missing = sorted(ids - set(done))
    print(f"retired {len(done)} Scenario(s) in {path}" + (f"; not found: {', '.join(missing)}" if missing else ""))
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
