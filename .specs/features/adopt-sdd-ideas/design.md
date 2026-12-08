# Adopt SDD Ideas Design

**Spec**: `.specs/features/adopt-sdd-ideas/spec.md`
**Grilling Record**: `.specs/decisions/adopt-sdd-ideas.md` (Design section: D-adopt-sdd-ideas.28 to D-adopt-sdd-ideas.33)
**Status**: Draft

---

## Core

The Core is keeping Scenarios true and proven. It lives in three existing scripts under `skills/spec-driven/scripts/`: `scenarios_lib.py`, `validate_scenarios.py` and `validate_state.py`, as confirmed with the user (D-adopt-sdd-ideas.28).

## Modules

### Core modules

#### `skills/spec-driven/scripts/scenarios_lib.py`

Parses a Spec's Acceptance Criteria, Scenarios and proof types, and indexes the Scenarios of every feature.

- `parse_spec(text: str) -> dict` - unchanged shape; a Scenario's `proof` is now `"test"`, `"inspect"` or `"retired"`, and criteria under `## Unchanged Behavior` are read like those under `## Edge Cases`.
- `load_all_specs(root: str) -> dict[str, list[tuple[str, dict]]]` - for each Scenario ID, every `(feature, scenario)` that defines it. Today it returns one pair per ID.

#### `skills/spec-driven/scripts/validate_scenarios.py`

Matches tests to Scenarios and reports missing, drifted and wrongly claimed proofs.

- `run(root: str, feature: str | None, since: str | None = None, only: list[str] | None = None, check_missing: bool = True, tests: list[str] | None = None, all_features: bool = False) -> tuple[list[str], list[str], list[str]]` - errors, warnings and infos. A test proves the Scenario of its ID whose text it carries. A `retired` Scenario needs no proof, and a test carrying its text is an error. With `all_features`, the missing-test check covers the `test` Scenarios of every feature and skips `inspect` ones; with `since` as well, a missing or drifted test is an error only when a test at that commit carried the Scenario's ID and text, otherwise a warning.
- Command line: `validate_scenarios.py [feature] [--all] [--since <base>] [--only <ids>] [--no-missing] [--tests ...] [--root <dir>]`. `--all` takes no feature.

#### `skills/spec-driven/scripts/validate_state.py`

The completion gate for a feature's `validation.md`.

- `_check_feature(fdir: str, name: str) -> list[str]` - also returns an error when the report lacks the line `**Verifier**: independent sub-agent`.

### Peripheral modules

One line per module or file.

- `render-adapters.js`: writes `disallowedTools: Edit, NotebookEdit, Agent` into each Claude Code agent, and a `permissions` rule denying `subagent` into each opencode agent.
- `skills/spec-driven/scripts/prep_review.py`: `STANDARD_GLOBS` gains `.kiro/steering/*.md` and `STANDARD_SOURCES` gains `openspec/config.yaml`; `foreign_target(root: str, rel: str)` adds one intro line per capability of an `openspec/changes/<name>/` target, naming its current spec or saying it is new.
- `skills/spec-driven/references/specify.md`: the optional `## Changes to Earlier Specs` and `## Unchanged Behavior` template sections with their rules, the `retired` proof type, and the two requirement-set checks in the closure gate.
- `skills/spec-driven/references/tasks.md`, `implement.md`: one Task per changed earlier spec, one commit holding the rewrite, its `Changed` line and the test changes.
- `skills/spec-driven/references/validate.md`, `sub-agents.md`, `skills/spec-driven/SKILL.md`: the Verifier runs `--all --since <base>`; the same-agent fallback is removed and Execute stops instead.
- `skills/spec-driven/references/standards.md`: `.kiro/steering/` and `openspec/config.yaml` as Repo Standard sources; a property-based test as an allowed `test` proof.
- `skills/spec-driven/references/review.md`: a wrong reviewer summary becomes a Finding; checkable contests and `ESCALATE` in the grill step.
- `skills/spec-driven/references/finding-format.md`, `agents/spec-reviewer.md`, `agents/change-reviewer.md`: the summary sections before the dimension table; the Spec Reviewer also judges `## Changes to Earlier Specs` rows and runs the requirement-set checks.
- `skills/tdd/SKILL.md`: the property-based test rule. `skills/diagnosing-bugs/SKILL.md`: the hand-off of behaviors the fix could break.
- `README.md`: the four new rules in the workflow section.

## Components and Connectors

```mermaid
graph LR
    VS[validate_scenarios.py] --> LIB[scenarios_lib.py]
    VSPEC[validate_spec.py] --> LIB
    VT[validate_tasks.py] --> LIB
    VER[Verifier] --> VS
    VER --> VST[validate_state.py]
    VS --> GIT[(git)]
```

| Connector touching the core | Kinds of coupling | Direction | Abstraction |
| --------------------------- | ----------------- | --------- | ----------- |
| `validate_scenarios.py` → `scenarios_lib.load_all_specs` | development, semantic (the new return shape) | caller depends on the library | none |
| `validate_spec.py`, `validate_tasks.py` → `scenarios_lib.parse_spec` | development, semantic (the `retired` value) | callers depend on the library | none |
| `validate_scenarios.py` → git (the test files of the base commit) | operational | the script depends on git, as it already does for `--since` | none; the tests run a real git repository |
| Verifier → `validate_scenarios.py`, `validate_state.py` | operational (command line and exit code) | the prompt depends on the scripts | none |

`load_all_specs` has one caller, `validate_scenarios.py`, so its return shape changes without a compatibility layer. No connector reaches an outside system: Postel's law has nothing to apply to.

## Allocation

The scripts are standard-library Python run by the agent from the installed skill. Tests are `unittest` files under `tests/` that build throwaway git repositories from `tests/fixtures/`, run with `python3 -m unittest discover -s tests`. `install.sh` copies the skills and runs `render-adapters.js`; Execute does not run the installer against the user's real configuration.

## Code Reuse Analysis

### Reuse Table

| Planned module or component | Searched (terms / queries) | Nearest existing equivalent | Decision | Why |
| --- | --- | --- | --- | --- |
| `retired` proof type | `rg -n 'PROOF_RE' skills/` | `scenarios_lib.py:35` `PROOF_RE` | Extend | one more value |
| Index of every feature's Scenarios per ID | `symbols --match scenario,index,spec,load` | `scenarios_lib.py:189` `load_all_specs` | Extend | returns a list per ID |
| Matching by ID and text | `rg -n 'spec_steps' skills/` | `validate_scenarios.py:119-126` drift check | Extend | compares against every Scenario of the ID |
| `--all` missing-test check | `symbols --match drift,all,missing,proof` | `validate_scenarios.py:137-148` per-feature check | Extend | loops over features |
| Base-commit comparison | `rg -n 'def changed_lines\|def git' skills/` | `scenarios_lib.py:287` `git`, `:242` `parse_test_file` | Reuse | reads the base commit's test files through the existing helpers |
| Verifier-line check | `rg -n 'EVIDENCE_RE\|_check_feature' skills/` | `validate_state.py:95` `_check_feature` | Extend | one more condition |
| Agent tool limits | `rg -n 'frontmatter' render-adapters.js` | `render-adapters.js:41` `frontmatter` | Extend | two more pairs |
| Kiro and OpenSpec standard sources | `rg -n 'STANDARD_' skills/` | `prep_review.py:48-53` | Extend | two entries |
| OpenSpec baselines | `symbols --match foreign,baseline,openspec,capability` | `prep_review.py:333` `foreign_target` | Extend | intro lines for one folder shape |
| Test fixtures | `rg -n 'def build_repo' tests/` | `tests/fixtures.py` `build_repo` | Extend | drops a `.txt` suffix when copying, so sample tests are stored as `<name>.py.txt` and are not scanned as this repository's tests |

No row is New.

## Tech Decisions

| Decision | See |
| --- | --- |
| The Core lives in the three existing scripts | [D-adopt-sdd-ideas.28](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas28--the-core-lives-in-the-three-existing-scripts) |
| Claude Code reviewers get a `disallowedTools` line | [D-adopt-sdd-ideas.29](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas29--claude-code-reviewers-get-a-disallowedtools-line) |
| opencode reviewers are denied sub-agents only | [D-adopt-sdd-ideas.30](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas30--opencode-reviewers-are-denied-sub-agents-only) |
| `--since` decides by what the base commit held | [D-adopt-sdd-ideas.31](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas31----since-decides-by-what-the-base-commit-held) |
| OpenSpec baselines come from the change's `specs/` folders | [D-adopt-sdd-ideas.32](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas32--openspec-baselines-come-from-the-changes-specs-folders) |
| `## Unchanged Behavior` is parsed like `## Edge Cases` | [D-adopt-sdd-ideas.33](../../decisions/adopt-sdd-ideas.md#d-adopt-sdd-ideas33---unchanged-behavior-is-parsed-like--edge-cases) |
