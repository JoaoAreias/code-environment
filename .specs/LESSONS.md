# LESSONS - auto-maintained by scripts/lessons.py

> Machine-owned. Do NOT hand-edit. Changes are overwritten on the next `lessons.py` write.
> Canonical state lives in `.specs/lessons.json`. Edit lessons only via the script.
> promote_threshold=2 distinct features · window_days=45 · quarantine_threshold=2

## Confirmed (author lessons load at Specify/Design; reviewer lessons load at each review)

Corroborated across multiple features. Safe to apply as guidance.

_none_

## Candidates (under observation - do NOT load as guidance yet)

Seen once or not yet corroborated. Tracked, not trusted.

### L-001 - Name shared per-feature files under .specs so two branches cannot pick the same name silently
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `.specs` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-1.md SR1-F3 (.specs) (+1 more)
- last seen: 2026-11-14T17:26:43Z

### L-002 - Make every write to an external tracker resumable and never create the same item twice
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `trackers` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-1.md SR1-F4 (trackers)
- last seen: 2026-11-14T14:16:40Z

### L-003 - When a validator makes a field required for every task, cover the fix tasks that reviews and the Verifier append
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `scripts` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-1.md SR1-F6 (scripts)
- last seen: 2026-11-14T14:16:40Z

### L-004 - Validators read markdown table cells by header name, never by position
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `scripts` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-1.md SR1-F8 (scripts) (+1 more)
- last seen: 2026-11-14T17:26:43Z

### L-005 - Do not ask for a graphify stub in tests; this repo requires the real graphify on purpose
- audience: reviewer · signal: `review_rejection` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-1.md SR1-F9 (tests)
- last seen: 2026-11-14T14:16:40Z

### L-006 - Delete from a shared directory only what this repo put there, never by name alone
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `install` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-2.md SR2-F7 (install)
- last seen: 2026-11-14T17:26:43Z

### L-007 - Keep fixture specs as md files under tests/fixtures, never as text inside a test function
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/spec-review-2.md SR2-F3 (tests)
- last seen: 2026-11-14T17:26:43Z

### L-008 - Name shared per-feature files under .specs so two branches cannot pick the same name silently
- audience: author · signal: `change_review_finding` · recurrence: 1 feature(s) · scope: `.specs` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/change-review-1.md CR1-F2 (.specs)
- last seen: 2026-11-16T20:11:16Z

### L-009 - Validators read markdown table cells by header name, never by position
- audience: author · signal: `change_review_finding` · recurrence: 1 feature(s) · scope: `scripts` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/change-review-1.md CR1-F5 (scripts)
- last seen: 2026-11-16T20:11:16Z

### L-010 - Do not raise behaviour the Change did not introduce or alter as a Finding of that Change; name it as a separate feature instead
- audience: reviewer · signal: `review_rejection` · recurrence: 1 feature(s) · scope: `install.sh` · harmful: 0
- features: integrate-skills
- evidence: .specs/features/integrate-skills/change-review-1.md CR1-F4 (install.sh)
- last seen: 2026-11-16T20:11:16Z

### L-011 - When a new Decision contradicts an active Decision in another Grilling Record, plan the rewrite of that Decision in its own record with a Changed line.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `.specs/decisions` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-1.md SR1-F1 (.specs/decisions)
- last seen: 2026-11-29T20:45:48Z

### L-012 - When changing a rule in a shared skill, read every file that restates or extends that rule and change them in the same plan.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `skills` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-1.md SR1-F3 (skills)
- last seen: 2026-11-29T20:45:48Z

### L-013 - When a plan removes or narrows a duty, find every reviewer check and rubric entry that still enforces it before writing Tasks.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `agents` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-1.md SR1-F4 (agents)
- last seen: 2026-11-29T20:45:48Z

### L-014 - Before claiming a sibling skill inherits a rule, check how it is loaded; a skill loaded beside another does not inherit its rules.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `skills` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-2.md SR2-F1 (skills)
- last seen: 2026-11-29T21:58:12Z

### L-015 - State test-double rules by what the Scenario covers, not by where the double sits; fake everything outside the behaviour under test.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `skills/tdd` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-2.md SR2-F2 (skills/tdd)
- last seen: 2026-11-29T21:58:12Z

### L-016 - When a rule changes, update its restatements in always-read files (SKILL.md Execution contract, coding-principles.md) as well as the reference that owns it.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `skills/spec-driven` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-2.md SR2-F5 (skills/spec-driven)
- last seen: 2026-11-29T21:58:12Z

### L-017 - When a user's answer is ambiguous, restate it and ask how it fits the existing rules before recording a Decision.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `.specs/decisions` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-3.md SR3-F1 (.specs/decisions)
- last seen: 2026-11-29T23:25:45Z

### L-018 - When auditing where a rule is restated, include CONTEXT.md and the legacy ADRs, not only skill and agent files.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `CONTEXT.md` · harmful: 0
- features: prevent-overengineering
- evidence: .specs/features/prevent-overengineering/spec-review-3.md SR3-F3 (CONTEXT.md)
- last seen: 2026-11-29T23:25:45Z

### L-019 - Take each gate command from implement.md instead of composing one; --no-missing switches off the check --only narrows.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `tasks` · harmful: 0
- features: adopt-sdd-ideas
- evidence: spec-review-1.md SR1-F2 (tasks)
- last seen: 2026-12-08T17:49:34Z

### L-020 - After writing a Design Decision, re-read the user Decisions it implements and check that every case they name is kept.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `design` · harmful: 0
- features: adopt-sdd-ideas
- evidence: spec-review-1.md SR1-F3 (design)
- last seen: 2026-12-08T17:49:34Z

### L-021 - A sample test stored under tests/ is scanned as a real test; store it under a name is_test_path rejects.
- audience: author · signal: `spec_review_finding` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: adopt-sdd-ideas
- evidence: spec-review-1.md SR1-F1 (tests)
- last seen: 2026-12-08T17:49:34Z

### L-022 - When a rule needs a comparison against an earlier commit to sort failures, first offer the version that fails on every break.
- audience: author · signal: `change_review_finding` · recurrence: 1 feature(s) · scope: `design` · harmful: 0
- features: adopt-sdd-ideas
- evidence: change-review-1.md CR1-F1 CR1-F3 (design)
- last seen: 2026-12-10T17:08:06Z

### L-023 - When a new mode reuses a rule proven for another mode, give the new mode its own Scenario for that rule.
- audience: author · signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: adopt-sdd-ideas
- evidence: validation.md round 2, validate_scenarios.py:149 (tests)
- last seen: 2026-12-10T17:21:42Z

### L-024 - After a surviving mutant shows one rule unproven in a mode, check every rule of that mode before the next Verifier round.
- audience: author · signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: adopt-sdd-ideas
- evidence: validation.md round 3, validate_scenarios.py:150 (tests)
- last seen: 2026-12-10T17:42:27Z

### L-025 - Give each script mode a fixture with more than one Scenario per feature, and test the accepting case of every new check as well as the failing one.
- audience: author · signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tests` · harmful: 0
- features: adopt-sdd-ideas
- evidence: validation.md round 4 (tests)
- last seen: 2026-12-11T12:44:21Z

## Quarantined (failed when applied - ignore)

A confirmed lesson that recurred alongside failure. Kept for the maintainer to review.

_none_
