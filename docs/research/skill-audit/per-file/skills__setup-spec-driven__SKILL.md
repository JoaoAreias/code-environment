# Audit of `skills/setup-spec-driven/SKILL.md`

- **Words**: 812 · **Lines**: 99
- **What the file is for**: a human-triggered, once-per-repo setup that records which issue tracker "publish tickets" writes to (`docs/agents/issue-tracker.md`) and installs the domain-docs reading rules (`docs/agents/domain.md`) plus a pointer block in `CLAUDE.md`/`AGENTS.md`.
- **Files read completely besides this one**: `skills/setup-spec-driven/domain.md`, `skills/setup-spec-driven/issue-tracker-github.md`, `skills/setup-spec-driven/issue-tracker-gitlab.md`, `skills/setup-spec-driven/issue-tracker-local.md`, `skills/setup-spec-driven/agents/openai.yaml`, `skills/spec-driven/references/tickets.md`, `skills/domain-modeling/SKILL.md`, `skills/domain-modeling/CONTEXT-FORMAT.md`

## Summary

The issue-tracker half is sound and has a real reader (`tickets.md` L112 reads `docs/agents/issue-tracker.md`). The domain-docs half is the problem: Section B asks the user to choose single- or multi-context and records the answer, yet no skill reads that choice. Every consumer infers the layout from whether `CONTEXT-MAP.md` exists, and this skill never creates that file. The choice, the monorepo probing that feeds it, and the closing claim that "every skill … will read the domain docs" can all go or be corrected. Smaller issues: an intro that says "GitHub by default" against a remote-based rule, a four-sentence "one-line explainer", and two repeats inside the file. The file could lose about 295 words (812 to ~517).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L9-L14 | 72 | 35 | "Scaffold the per-repo configuration that spec-driven and the skills around it read: … This is a prompt-driven skill, not a deterministic script." | Scaffold the per-repo configuration spec-driven reads: the **issue tracker** its Tickets are published to, and the **domain docs** rules for reading `CONTEXT.md` and `.specs/decisions/`. Explore, present what you found, confirm with the user, then write. *(The tracker list "GitHub by default; GitLab and local markdown…" repeats L40-L45 and conflicts with it, see §2. "Prompt-driven, not a deterministic script" carries no instruction.)* |
| L38 | 63 | 28 | "Explainer: The "issue tracker" is where the product team follows this repo's work. When you say "publish tickets"…" | > Explainer: on "publish tickets", spec-driven creates one issue per Ticket of a reviewed plan in this tracker. Pick the place where you actually track this repo's work. *(L34 asks for a "one-line explainer"; this one is four sentences. The `gh issue create` / `.scratch/` detail is repeated by the options list right below it.)* |
| L97-L99 | 59 | 29 | "Tell the user the setup is complete: spec-driven will publish Tickets to the configured tracker … restart from scratch." | Tell the user setup is done: "publish tickets" now publishes to the configured tracker. They can edit `docs/agents/*.md` directly; re-run this skill only to switch trackers or start over. *(This also drops the inaccurate domain-docs claim, see §2.)* |
| L64-L68, L72 | 62 | 40 | "**Pick the file to edit:** - If `CLAUDE.md` exists, edit it. - Else if `AGENTS.md` exists…" | **Pick the file to edit:** `CLAUDE.md` if it exists, else `AGENTS.md`; if neither exists, ask the user which to create. If it already has an `## Agent skills` block, update that block in place and leave the other sections alone. *(L70 is counted in §3.)* |
| L32-L34 | 54 | 36 | "Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next…" | Summarise what's present and missing. Then ask the sections in order, one answer per section, each led by the recommended answer. Add a one-line explainer only when the choice branches; skip a section exploration already settled. *(The 6-word parenthetical "(Section B when there's no monorepo)" is counted in §4.)* |

Smaller passages: 2 (L22 "is this a GitHub or GitLab repo? Which one?"; L40, which could read "Propose the host the `git remote` points at (GitHub, or GitLab on gitlab.com or self-hosted). Otherwise, or if the user prefers, offer:"). Together they would save ~15 words.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L49-L51 | "Offer **multi-context** … only when exploration found monorepo signals. Then confirm which layout they want." | `skills/domain-modeling/CONTEXT-FORMAT.md` L67-L71; also `skills/setup-spec-driven/domain.md` L27 | "The skill infers which structure applies: - If `CONTEXT-MAP.md` exists, read it to find contexts - If only a root `CONTEXT.md` exists, single context" / "Multi-context repo (presence of `CONTEXT-MAP.md` at the root)" | Here the layout is something the user chooses and setup records. Everywhere else the layout follows from whether `CONTEXT-MAP.md` exists, and setup never creates that file. If the user picks "multi-context" in a repo with no map, the `## Agent skills` block (L85) says multi-context while every consumer treats the repo as single-context. | Inference from `CONTEXT-MAP.md` (CONTEXT-FORMAT.md). Drop the layout question. | high |
| L99 | "every skill that explores the codebase will read the domain docs" | `skills/domain-modeling/SKILL.md` L43; `skills/spec-driven/references/tickets.md` L112 | "follow the read rule in `../spec-driven/references/decisions.md`" / "Read `docs/agents/issue-tracker.md`. The `setup-spec-driven` skill writes it" | No skill or agent file reads `docs/agents/domain.md` (rg over `skills/` and `agents/`: the only reader of `docs/agents/` is tickets.md, and it reads the tracker file). The skills that read `CONTEXT.md` and `.specs/decisions/` do so from their own instructions, whether or not this setup ran. So the claim credits setup with a behaviour it does not cause. | The other files. Correct or drop the claim (the rewrite in §1 drops it). | medium |
| L11 | "(GitHub by default; GitLab and local markdown are also supported out of the box)" | same file, L40 | "If a `git remote` points at GitLab (`gitlab.com` or a self-hosted host), propose GitLab. Otherwise (or if the user prefers), offer:" | L11 names GitHub as the default. L40-L45 picks by remote and, when there is no remote, offers a list with no default. | L40-L45 | medium |
| L24-L25, L32 | "`CONTEXT.md` and `CONTEXT-MAP.md` at the repo root" … "Summarise what's present and what's missing." | `skills/setup-spec-driven/domain.md` L11 | "If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront." | Setup checks for `CONTEXT.md` and `.specs/decisions/` and then reports what is missing. The rules it installs say an absent glossary or decisions folder must not be flagged. The domain.md rule is aimed at skills that explore the codebase, which is why this is low confidence, but the two instructions still pull in opposite directions. | domain.md L11. Don't probe or report these files in setup. | low |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L70 | "Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there." | same file, L66-L68 | paraphrase | L66-L68 |
| L95 | "For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description." | same file, L45 ("ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose") | paraphrase | L45 (where the option is offered), or merge both into one line at L95 |
| L49 | "(one `CONTEXT.md` at the repo root, Decisions in `.specs/decisions/`). This fits almost every repo" | `skills/domain-modeling/SKILL.md` L12-L23; `skills/domain-modeling/CONTEXT-FORMAT.md` L47; `skills/setup-spec-driven/domain.md` L15-L25 | paraphrase | `skills/domain-modeling/SKILL.md` (the skill that creates these files) |
| L51 | "Decisions stay in the one root `.specs/decisions/` folder in both layouts." | `skills/domain-modeling/SKILL.md` L39; `skills/setup-spec-driven/domain.md` L32 | paraphrase | `skills/domain-modeling/SKILL.md` L39 |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L24, L28 | 45 | "`CONTEXT.md` and `CONTEXT-MAP.md` at the repo root" / "Monorepo signals: a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`…" | These probes feed only the Section B layout choice, and nothing reads that choice (see §2 row 1). The layout is decided by whether `CONTEXT-MAP.md` exists, not by monorepo tooling. |
| L51 | 22 | "Offer **multi-context** … only when exploration found monorepo signals. Then confirm which layout they want." | The answer changes no file setup writes: the `domain.md` seed (L88-L93) describes both layouts no matter what is chosen. The only effect is one word in the L85 summary line, which consumers don't use. |
| L25 | 11 | "`.specs/decisions/`: are there Grilling Records and a `summary.md` index already?" | Nothing setup writes depends on the answer, and setup never creates decisions (domain-modeling does that lazily). Confidence: medium. It may only feed the "what's missing" summary, which domain.md L11 discourages. |
| L34 | 6 | "(Section B when there's no monorepo)" | Only matters if the layout question exists. |

## Totals

- Words now: 812
- Words saved by shortening: 157
- Words that are covered elsewhere and could go from this file: 54
- Words that serve no purpose: 84
- Estimated words left: 517
