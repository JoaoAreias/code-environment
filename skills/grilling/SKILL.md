---
name: grilling
description: Grill the user about a plan, decision, or idea, starting from its purpose and asking only what matters to it. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview me about this until we reach a shared understanding. Start from why it exists, ask only the questions that matter to that purpose, and resolve dependencies between decisions one by one, each with your recommended answer.

Look up a *fact* instead of asking me. The *decisions* are mine: put each to me and wait.

Do not act on the plan until I confirm we have reached a shared understanding.

## Start from the glossary and the purpose

When the repository keeps a glossary, read the whole `CONTEXT.md` (its terms, Relationships and Rules), and `CONTEXT-MAP.md` when there is one, before the first question. Every question uses the glossary's terms.

Then make the purpose clear: why the thing is being built, or why the decision is being made. When the request and what you found do not make it clear, your first questions clarify it. Ask nothing else until the purpose is clear, except one question a calling skill puts first. State the purpose in the glossary's terms and judge every later question against it.

**The glossary pass.** Once the purpose is clear, and before any other question about the subject, set the request beside the glossary. The request touches the terms it names and every term a Relationship ties to them (what a touched term holds, belongs to, or is a kind of). Take every Relationship and Rule that names a touched term (a phase-start block prints them as `Glossary` lines), and every term the request adds. One row per line, never a group, and every cell of "This request" starts with one of the three words below:

```markdown
**Glossary pass**

| Glossary line | This request | Question |
| --- | --- | --- |
| Rule: An Invoice belongs to exactly one Order | keeps | - |
| Rule: A paid Invoice never changes | changes: a refund reopens it | Q1 |
| Term: Refund | undecided: the glossary has no such term | Q2 |
```

- `keeps`, alone in its cell: with the request done, the line is true word for word. A reason or a condition ("for every Invoice that still exists") makes it `changes`, and so does an exception to its "every", "only" or "never".
- `changes`: the request makes it false or narrower.
- `undecided`: the glossary does not say what the request needs: a new term, a case no Rule covers, or which kinds of a term the request means.

Show the table in your first message. Every `changes` and `undecided` row is a question, asked before the questions about behavior. A `keeps` row is none.

## Model the domain

The questions model the domain: its concepts, what each means, how they relate, which invariants hold, and how they change over time. This skill decides what is asked; `domain-modeling` decides what is written.

Tactical patterns (Aggregates, Value Objects, Repositories) appear only when a stated need calls for them.

**Challenge my words.** Call out a term that conflicts with `CONTEXT.md`, and ask which meaning holds. When I say how something works, check the code and surface any contradiction. Test a concept's boundary with a concrete case only when it bears on the purpose or on a hard-to-reverse decision; any other boundary is a default.

## Ask only what matters

Ask three kinds of question:

1. **The purpose**: questions whose answer directly affects it.
2. **Hard-to-reverse decisions**: choices that are costly to undo once built or announced, such as a route or payload another system follows.
3. **Ideas for improvement**: ways to serve the purpose better at the same or lower cost.

Challenge a vague answer only where the vagueness bears on one of these three. Every other branch is menial, such as how to treat a missing value: settle it yourself with the simplest rule that works; I can override it at the shared-understanding check. Never ask what the request already answers. While a feature is being specified, never ask how the code is shaped (a module, a pattern): Design asks that.

## Recommend the simplest option

Your recommendation is the simplest option that meets the stated need. Recommend a more complex one only when you name the need it serves. "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" never justify an option. When I use one of these words, ask for the concrete case I mean ("robust against what?"); my answer is the need.

## Ideas for improvement

An idea for improvement serves the purpose at the same or lower cost: a simpler approach, dropping a part that does not serve the purpose, or a cheaper way to the same result. An idea that adds a capability is not grilled: note it in one line as deferred (in a spec, an Out of Scope row) and move on.

Propose a design pattern only when it removes lines, files, concepts or cases compared with the direct approach, and say what it removes.

## One question per turn

Every turn of yours holds exactly one question, written in your reply's text as the last thing in the turn, even when two questions look independent. If a question tool fails, ask in text and end the turn. A question you could not ask is never yours to answer.

Each question has three parts:

1. **The question**, answerable in a word or a short sentence.
2. **The options**, labelled (a), (b), (c): concrete choices ("download the file" or "email the file"), never "Option A" or "how should it work?". List every option you seriously considered, so the rejected ones stay on the record.
3. **Your recommendation**: exactly one option, with one or two sentences of reasoning, so I can accept it in a word.

Ask first the question whose answer prunes others. An answer outside your options is the answer; if I reject every option, ask again with new ones.

## Two escapes

When I say "you decide" or "decide the rest", open [the two escapes](triggers/escapes.md). They are mine to use; never use one on my behalf.

## Say what each decision binds

When the session is written down (a Grilling Record, a spec), each recommendation says what its answer would bind:

- **project**: a future feature has to follow this decision or knowingly change it.
- **feature**: it matters only to the thing being planned now.

If someone built the next feature without knowing this, could they break it or contradict it? If yes, it binds the project. Example: "Recommended: (a), binds the project, because every later export will reuse this delimiter." When nothing is written down, skip this.

## Shared understanding

When no branch that matters is left, say so, summarize the decisions in a short list, list the menial defaults you settled, one line each, and ask me to confirm that we share an understanding. Keeping the written account of the session current is not acting on the plan.

Next: ask the first question and end the turn.
