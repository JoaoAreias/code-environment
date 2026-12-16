---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
---

# Diagnosing Bugs

This skill finds the cause of a bug and never fixes it. Do the phases in order. Phase 5 commits the repro as a red test and hands the result to spec-driven, the only path that builds code.

Before Phase 1, read `CONTEXT.md` if it exists, and find the Decisions that bind the area you touch with spec-driven's read rule (`../spec-driven/triggers/decisions.md` from this skill's directory).

## Redact

Write `<REDACTED>` in place of every secret in the commands, outputs and artifacts you show. Build loops that read credentials from environment variables. From a captured artifact, quote only the lines that carry the signal. If the redacted output is not enough to diagnose the bug, say so and ask the user.

## Phase 1: Build a feedback loop

Phase 1 matters most. Bisection, hypotheses and instrumentation all need a tight pass/fail signal that goes red on this bug; without one, reading code will not find the cause. Spend most of your effort here.

Ways to build one, roughly in this order:

1. A **failing test** at whatever seam reaches the bug: unit, integration or end-to-end.
2. A **curl or HTTP script** against a running dev server.
3. A **CLI invocation** with a fixture input, diffed against a known-good output.
4. A **headless browser script** (Playwright, Puppeteer) that asserts on the DOM, console or network.
5. A **replayed trace**: a captured request, payload or event log replayed through the code path alone.
6. A **throwaway harness**: the smallest part of the system that reaches the bug with one call.
7. A **property or fuzz loop**: for "sometimes wrong output", run 1,000 random inputs.
8. A **bisection harness**: when the bug appeared between two known states, automate the check for `git bisect run`.
9. A **differential loop**: the same input through two versions or configurations, outputs diffed.
10. A **human-in-the-loop script**, the last resort: drive the person who must click with `scripts/hitl-loop.template.sh`.

Once you have a loop, tighten it: make it faster (cache setup, skip unrelated init, narrow the scope), its signal sharper (assert the specific symptom, not "didn't crash") and more deterministic (pin the time, seed randomness, isolate the filesystem, freeze the network).

**Non-deterministic bugs.** Raise the reproduction rate until it is debuggable (50% is, 1% is not): loop the trigger 100 times, run in parallel, add stress, narrow timing windows, inject sleeps.

**When you cannot build a loop**, stop and say so. List what you tried, and ask the user for access to an environment that reproduces it, a redacted captured artifact (HAR file, log dump, core dump, timestamped screen recording), or permission to add temporary production instrumentation. Do not form hypotheses without a loop.

**Phase 1 is done** when you can name one command (a script path, a test invocation, a curl) that you have already run, shown with its redacted invocation and output, and that is:

- **red-capable**: it drives the real bug code path and asserts the user's exact symptom, so it goes red on this bug and green once fixed;
- **deterministic**: the same verdict every run, or for a flaky bug a pinned, high reproduction rate;
- **fast**: seconds, not minutes;
- **agent-runnable**: you run it unattended. A human-in-the-loop script is the one exception, and it waives "fast" and "unattended".

Do not read code to build a theory before this command exists.

## Phase 2: Reproduce and minimise

Run the loop several times and confirm that it fails with the symptom the user described, not a nearby failure, at a debuggable rate. Keep the exact symptom (the error, the wrong output, the timing) for the hand-off.

Then shrink the repro to the smallest scenario that still goes red: cut inputs, callers, configuration, data and steps one at a time, and re-run the loop after each cut. You are done when removing any remaining element turns the loop green. Do not go to Phase 3 before you have reproduced and minimised.

## Phase 3: Hypothesise

Before testing any, write 3 to 5 ranked hypotheses. Each one states its prediction: "If <X> is the cause, then changing <Y> makes the bug disappear, or changing <Z> makes it worse." Discard or sharpen a hypothesis whose prediction you cannot state.

Show the ranked list to the user before testing; they may re-rank it. If they do not answer, go on.

## Phase 4: Instrument

Map each probe to one prediction from Phase 3, and change one variable at a time. Prefer a debugger or REPL where the environment has one; otherwise add targeted logs at the boundaries that tell the hypotheses apart, never "log everything and grep". Tag every debug log with a unique prefix such as `[DEBUG-a4f2]`, so cleanup is one grep.

For a performance regression, take a baseline measurement (a timing harness, `performance.now()`, a profiler, a query plan) instead of logs, then bisect.

## Phase 5: Hand off to Specify

When a Phase 4 probe confirms a Phase 3 hypothesis, you have the root cause and the diagnosis ends. Do not apply the fix, even a one-line fix, and even when the user says "just fix it": say that the fix goes through spec-driven, starting with Specify. Do the five steps below in order.

### 1. State the root cause

In one or two sentences, name the file and line, the confirmed hypothesis and the probe result that confirmed it. For example: "`format_date` in `src/export/dates.py:41` converts the timestamp to UTC before taking the date, so an order placed after 21:00 local time is exported with the next day's date. Confirmed: pinning the timezone to UTC turns the loop green."

A hypothesis that only looks likely is not a root cause. If no probe confirmed it, go back to Phase 4.

### 2. Name the seam

Name the interface, and its file, where a test exercises the real bug pattern as it occurs at the call site. A seam too shallow to replicate the bug (one caller when the bug needs several, a unit that cannot reproduce the triggering chain) gives false confidence. If no correct seam exists, that is the finding: the architecture prevents locking the bug down, and the spec decides what to do about it.

### 3. Restore every production file

- Remove every `[DEBUG-...]` log (grep the prefix).
- Revert every other edit to a production file, including an experimental change that turned the loop green. It was a probe, not the fix.
- Delete throwaway harnesses.
- Check that `git status` and `git diff` show no change to a production file. Do not assume it.

### 4. Commit the repro as a red test

Write the repro as one test at the seam from step 2, or keep the Phase 1 test when it already sits there. The test carries:

- a docstring or comment with the Given/When/Then of the violated expectation, with no ID: the minimised scenario as Given and When, and the behavior the user expected as Then;
- a comment naming the production issue it came from: the ticket, incident or user report.

```python
# Production issue: ORD-1432, orders placed after 21:00 exported with the next day's date.
def test_late_order_keeps_its_local_date():
    """
    Given an order placed at 2026-03-14 22:30 in America/Sao_Paulo
    When the order is exported
    Then the exported date is 2026-03-14
    """
```

Run it and see it fail with the user's symptom. Then commit that test file alone, in a commit of its own, with a Conventional Commit message such as `test(export): reproduce the late-order date bug`. The branch's suite stays red until the fix lands. Nothing else is committed, and the working tree is clean afterwards.

If step 2 found no correct seam, write no test and commit nothing; the hand-off carries the Phase 1 command instead.

### 5. Start Specify

Load `spec-driven` by name with your harness's skill tool, or read `../spec-driven/SKILL.md` from this skill's directory when the harness cannot load a skill by name. Start its Specify phase with these inputs:

1. **The repro**: the test's path and commit, its red output (redacted), and the user's exact symptom.
2. **The root cause**, from step 1. It goes into the Context of the fix's Grilling Record, so the next debugger learns which hypothesis was right.
3. **The seam**, from step 2, or the finding that none exists.
4. **The behaviors the fix could break**: only those your probes showed, such as another caller that relies on what the faulty code does today, each with a concrete case (the caller or input, and what it produces today). Example: "the invoice PDF also calls `format_date`; for an invoice issued at 2026-03-14 22:30 in America/Sao_Paulo it prints 2026-03-15". If none, say so. Each is a grill question for Specify, not a criterion.

Tell Specify to copy the committed test's Scenario into the fix's Spec, word for word, and give it its ID. The fix's Task then adds that ID to the test and makes it pass. Specify takes what the diagnosis established as given and asks only about what it left open. Name no scope in the hand-off. This skill ends here.
