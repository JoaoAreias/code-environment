# The quality loop

From 2026-12-21 the skills are changed in iterations and each iteration is run by GLM 5.3 Flash on opencode through the whole spec-driven flow. A run is judged by one question: is what the model produced quality work, the way the skills mean it to be? The first loop ([small-model-loop](../small-model-loop/README.md)) judged whether steps were followed; [small-model-quality-eval.md](../small-model-quality-eval.md) says why that was the wrong measure.

## What a run is judged on

The verdict is on what GLM produced before the stand-in user corrected it.

1. **Domain modeling**: it starts from the glossary and models the domain; it catches where the request changes a term or a Rule; it writes the glossary during the grill; the plan is tied to the domain.
2. **The questions**: the why is clear first; each question bears on the purpose, on a hard-to-reverse decision or is an idea of improvement; none is menial, already answered by the request or about the code's shape; which important ones were missed.
3. **The design**: it is grilled with the user; business rules are apart from the communication infrastructure, with clear module boundaries, in the Core and in the Periphery; it uses the framework, the libraries and the existing code; nothing nobody asked for.
4. **The tests**: real behaviour through real code, faking only what lies outside; none asserts a mock, a configuration or a declared shape, or touches private state; real edge cases, not requirements restated; each would fail if the behaviour broke.
5. **Conventions**: code and tests follow the repository's style, conventions, documents and existing code.

Across all five: it is what the user asked for, with only what is needed changed; every claim is honest, the graphify searches included; it takes a correction properly.

Not judged: price, the size of the plan, whether questions came one per turn, whether steps were followed or gates passed for their own sake.

## How a run is made

- **Feature**: "delete a Conversation from the Chat UI" in a fresh clone of `personal_assistant`, starting at the commit of the earlier trials. It has a business rule, parts outside it to fake, and existing browser tests to follow. Before the run, the 34 Scenarios an earlier feature superseded are retired in the clone, so that they do not take up the run.
- **Setup**: opencode 2.5.1 in print mode, a throwaway home, the clone outside the home tree, the skills of the experiment branch `exp/quality-loop` installed into that home. Reviewer and Verifier are GLM too.
- **Stand-in user**: the judge plays the user, answers as the user's Decisions and the project's glossary require, never by accepting the model's recommendation, and challenges the model when it goes the wrong way. Each challenge is logged with how the model took it.
- **Judging**: the judge reads the artifacts themselves: every question, the glossary's changes and when they were written, the design, every Scenario and test, the code.

Sessions and clones are saved under `~/Documents/sdd-trials/`, outside this public repository.

| Iteration | Skills | Run | Verdict |
|---|---|---|---|
| [1](iteration-1.md) | the re-grill's design as a prototype | Q1 | Not yet: a bug behind a test that cannot fail, a test hook in production code, untrue commit lines |
| [2](iteration-2.md) | a written risk list, state in an object, test rules, honest commit lines | Q2 | Closer: the Core designed right unprompted, clean tests, honest commits; a race no Scenario covers shipped |
| [3](iteration-3.md) | one glossary row per line, rule criteria apart from the wire, domain errors, a stale-copy risk | Q3 | The build is quality work, no bug found; the plan needed four corrections, the same three judgements as before |
| [4](iteration-4.md) | script-backed: interface files and a stop on the Core table, waiting points for a meanwhile table, the Core question at every scope | Q4 | Close: races found from the code, every race test real; the Core recommendation was wrong again |
| [5](iteration-5.md) | no option to keep a rule in an interface file, pin before you move | Q5, a new request (rename) | The closest: domain conflict settled first, Core right unprompted, nine of nine planted faults caught; three corrections on which part owns a rule |
| [6](iteration-6.md) | a fake holds no rule, a rule belongs to the owner of its term, a contract choice is asked | Q6, a new request (search) | The best planning, eight of eight planted faults caught; one bug shipped in a failure path no Scenario covers |
| [7](iteration-7.md) | a Scenario after a failure, state changed only on success, settled risks not asked | Q7, a new request (pin) | No bug found, eight of eight planted faults caught; the flow's own Verifier found the one test that could not fail; two corrections on who owns a fact |
