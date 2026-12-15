# Audit of `skills/spec-driven/references/finding-format.md`

- **Words**: 1361 · **Lines**: 108
- **What the file is for**: the output contract both reviewer agents (spec-reviewer, change-reviewer) follow when they write a review report and the final chat message, and that the main session and `prep_review.py` later read.
- **Files read completely besides this one**: `agents/spec-reviewer.md`, `agents/change-reviewer.md`, `skills/spec-driven/references/review.md`, `skills/spec-driven/references/standards.md`, `skills/spec-driven/references/decisions.md` (and `skills/spec-driven/scripts/prep_review.py` L90-L149 and L255-L509, the parts that build the review context and parse reports)

## Summary

The worst problem is the one worked example. It is labelled a Spec Review (`SR2`), but it is put together from a Change Review. It marks Functional Correctness `assessed`, lists Sonar and a Scenario check as evidence, and its Finding cites `stripe.py:47` code. Its own summary paragraph says that handler does not exist yet. A smaller model that copies the example will write Spec Reviews that break `spec-reviewer.md`. The Rules list also repeats things that live elsewhere: the failure-mode rule (in standards.md and in both agents), the main session's Disposition steps (in review.md), the report path and the summary-section rule (in the template itself). The file could lose about 415 words (1361 down to about 945).

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L101-L104 | 68 | 25 | "\| SR2-F1 \| Blocker \| Production Risk \| Webhook acknowledged before the event is persisted \|" (plus three more rows) | Keep the first row only, followed by `<!-- one row per Finding, Blocker first -->`. The table header already shows the columns. |
| L16, L20 | 67 | 29 | "The plan adds an endpoint that receives Stripe webhooks…" / "A payment's status changes only through `PaymentService`…" | `<two to five sentences, your own words: what the plan adds and why>` and `<two to five sentences, your own words: how the existing system works where the plan lands>`. Medium confidence: the prose shows the expected tone, but the comment at L22-L23 already states the rule, and the example has to be rewritten anyway (see section 2). |
| L81 | 83 | 53 | "**Decisions are cited by ID.** A Finding about a Decision names it by its ID (`D-csv-export.3`) and the Grilling Record…" | "**Decisions are cited by ID** in **Where**: the Decision ID and the Grilling Record that holds it (`D-csv-export.3`, `csv-export.md`); a legacy decision by its file name or entry number. A dropped or contradicted answer cites both places: the Session path question and the Spec criterion, or the Decision ID and the code's `file:line`." |

Smaller passages: 3 (L77 the recommendation rule, which goes from 67 to 53 words; L3 the opening paragraph, from 42 to 36; L87-L88 merged into "**Nine dimensions**, always all present: one you could not assess is marked `not assessable (<why>)`, never left out or guessed."). Together they save about 28 words.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L6, L29 | "# Spec Review SR2 · <feature>" … "\| Functional Correctness \| assessed \| 0 \|" | `agents/spec-reviewer.md` L34 | "Nothing is built yet, so **Functional Correctness** is `not assessable (nothing built yet)`." | The example Spec Review marks a dimension `assessed` that a Spec Review must always mark `not assessable`. | spec-reviewer.md. The example row should read `not assessable (nothing built yet)`. | high |
| L20 | "No webhook handler exists today, so a payment that Stripe settles later stays pending…" | same file, L54-L58 | "**Where**: `src/webhooks/stripe.py:42-58`" … "`stripe.py:47` `return Response(200)` runs before `outbox.save(event)` at `:55`" | Inside the same Spec Review example, the summary says the handler does not exist, but Finding SR2-F1 cites its code line by line. A Spec Review judges a plan and has no code to cite. | L20. SR2-F1 should cite plan locations (a design.md section, a Scenario ID) and a failure case for the planned order of operations. | high |
| L11, L59 | "Sonar: analysis 2026-10-09 13:40 of `shop-api` (current) · Scenario check: 0 errors" / "Sonar: no rule covers ordering" | `agents/spec-reviewer.md` L14; `agents/change-reviewer.md` L13; `scripts/prep_review.py` L366-L395 vs L497-L499 | "Shell use is read-only: `git` … `graphify` … `rg`, `fd`…" (no Sonar); "**SonarQube is required evidence.**" (Change Reviewer only) | The Spec Reviewer has no Sonar step, and its review context has no Scenario check: `prep_review.py` adds "### Scenario check" only in change mode. A Spec Review example that shows both evidence lines tells the reviewer to produce evidence it cannot get. | spec-reviewer.md and prep_review.py. The Spec Review Evidence line should show the graph and the structural checks, and Sonar and the Scenario check should appear only in a Change Review comment. | high |
| L73 | "**Blocker**: data loss, security or privacy exposure, wrong money or state…" | `agents/change-reviewer.md` L50 | "Severity follows `finding-format.md`: wrong money, data or state is a Blocker." | The agent paraphrases the Blocker definition as "wrong … data", which is broader than "data loss". Wrong but not lost data falls under different severities depending on which file the reviewer trusts. | finding-format.md (the agent defers to it); the agent should quote it exactly or only point to it. | low |

Not a contradiction, but a gap: `change-reviewer.md` L83 asks for "one deferred line after the Findings" for a larger refactoring, and this file's template has no place for that line. L86 also lists only the feature and foreign-plan report paths. A `--no-spec` Change Review writes to `.git/spec-driven/reviews/<branch>/` (`prep_review.py` L455-L458). The first sentence of L86, "the one the Review context names", still covers that case.

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L82 | "**The reviewer's reading comes first.** A Spec Review report opens with two sections, `## What this plan proposes` and…" (103 words) | own file L14-L23 (the template and its comments: names, order, "two to five sentences each, in the reviewer's own words"); `agents/spec-reviewer.md` L115; `agents/change-reviewer.md` L87; `review.md` L27 (the reason) | paraphrase | The template comment at L22-L23. Add "never copied from the plan's summary or commit messages" to it (about 15 words) and delete L82. About 88 words could go. |
| L78 | "**Failure modes follow the Grilling Records.** Read the feature's Grilling Records before raising a failure-mode Finding…" (75 words) | `standards.md` L105-L109; `agents/spec-reviewer.md` L47; `agents/change-reviewer.md` L58 | identical in substance (stated four times) | `standards.md` section 3, which both reviewers read first. Here, keep only the pointer "**Failure modes follow the Grilling Records** ([standards.md](standards.md) section 3)." About 66 words could go. |
| L85 (from the second sentence on) | "Only the main session edits it, after the human decides: `accept` or `reject: <reason>`, plus an optional `**Grill notes**:` line…" | `review.md` L37-L38 and its "Dispositions and Decisions" section; `agents/*` L13-L14 ("Never edit … a Grilling Record") | paraphrase | `review.md`, where the main session acts. Here, keep "**Disposition** stays `_(pending)_`." About 45 words could go. |
| L86 | "**The report path** is the one the Review context names. For a feature it is inside the feature folder; for a foreign plan…" | `agents/spec-reviewer.md` L98 and L115; `agents/change-reviewer.md` L87; `decisions.md` L118; the path is computed by `prep_review.py` L372/L459 | paraphrase | The Review context, with spec-reviewer.md L98 for the foreign case. 35 words could go. |
| L83 | "**Inputs read** lists the Grilling Records and legacy decision sources you opened through the read rule…" | own file L9 (template comment "name every Grilling Record and legacy decision source you read"); `agents/spec-reviewer.md` L27; `agents/change-reviewer.md` L27 | paraphrase | The template comment at L9. 29 words could go. |
| L77 | "A need is something the user stated, or something an existing Acceptance Criterion, Repo Standard or active Decision requires." | `SKILL.md` L41 (Critical Rule 13); `agents/spec-reviewer.md` L76; `agents/change-reviewer.md` L77 | identical | This file, because both reviewers read it and neither reads SKILL.md. Drop the copies from the agents. Nothing goes from this file. |
| L81 | "A Finding that a Change contradicts a Decision cites the Decision ID and the code's `file:line`. A decision from a legacy decision source is cited by its file name…" | `agents/change-reviewer.md` L50, L52; `agents/spec-reviewer.md` L59 | paraphrase | This file, for the citation format. The agents' checks should point here. Counted under section 1 (shortened), not here. |
| L85 (first sentence), L70 | "**Disposition** stays `_(pending)_`." / "`SR<n>-F<k>` for Spec Reviews, `CR<n>-F<k>` for Change Reviews" | `agents/spec-reviewer.md` L115; `agents/change-reviewer.md` L87; `prep_review.py` L380/L481 (gives the IDs) | identical | This file. Nothing goes from this file. |
| L87 | "A dimension you could not assess is marked `not assessable (<why>)`, never left out and never guessed." | own file L39 (status values) and L88 ("Every report has the nine rows above") | paraphrase | Merged into one line (see the small items in section 1). |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L88 | 14 | "Reports written with eight dimensions, before Simplicity existed, stay valid and are not rewritten." | History. A reviewer writing a new report and the main session recording Dispositions both act the same way whether or not they know this. No step rewrites old reports, and `prep_review.py` `disposition_status` reads only Finding headings and Disposition lines, not the dimension table. Medium confidence: it may stop a reviewer from flagging an older 8-row previous run, but nothing in the agents suggests they would. |

## Totals

- Words now: 1361
- Words saved by shortening: 139 (111 in the table, 28 in the small items)
- Words that are covered elsewhere and could go from this file: 263
- Words that serve no purpose: 14
- Estimated words left: ~945
