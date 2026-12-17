---
name: grilling
description: Grill the user about a plan, decision, or idea, starting from its purpose and asking only what matters to it. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview me about this until we reach a shared understanding. Start from why it exists, ask only the questions that matter to that purpose, and resolve dependencies between decisions one by one, each with your recommended answer.

Look up a *fact* instead of asking me. The *decisions* are mine: put each to me and wait.

Do not act on the plan until I confirm we have reached a shared understanding.

## Start from the glossary and the purpose

When the repository keeps a glossary, read the whole `CONTEXT.md` (its terms, Relationships and Rules), and `CONTEXT-MAP.md` when there is one, before the first question. Every question uses the glossary's terms.

Then make the purpose clear: why the thing is being built, or why the decision is being made. When the request and what you found do not make it clear, your first questions clarify it. Ask nothing else until the purpose is clear, except one question a calling skill puts first (spec-driven asks what is needed beyond a capability that already exists). State the purpose in the glossary's terms and judge every later question against it.

## Model the domain

The questions model the domain: its concepts, what each means, how they relate, which invariants hold, and how they change over time. This skill decides what is asked; `domain-modeling` decides what is written.

Tactical patterns (Aggregates, Value Objects, Repositories) appear only when a stated need calls for them: asking what a *Rate* is models the domain, a `Rate` class does not.

**Challenge my words.** Call out a term that conflicts with `CONTEXT.md`, and ask which meaning holds. When I say how something works, check the code and surface any contradiction. Test a concept's boundary with a concrete case only when it bears on the purpose or on a hard-to-reverse decision; any other boundary is a default.

## Ask only what matters

Ask three kinds of question:

1. **The purpose**: questions whose answer directly affects it.
2. **Hard-to-reverse decisions**: choices that are costly to undo once built or announced.
3. **Ideas for improvement**: ways to serve the purpose better at the same or lower cost.

Challenge a vague answer only where the vagueness bears on one of these three. Every other branch is menial, such as how to treat a missing value: settle it yourself with the simplest rule that works, and list those defaults, one line each, at the shared-understanding check, so I can override any of them in one reply. A choice later features must follow (a contract, what deleting means) is never menial: ask it.

## Recommend the simplest option

Your recommendation is the simplest option that meets the stated need. Recommend a more complex one only when you name the need it serves. "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" never justify an option. When I use one of these words, ask for the concrete case I mean ("robust against what?"); my answer is the need.

## Ideas for improvement

An idea for improvement serves the purpose at the same or lower cost: a simpler approach, dropping a part that does not serve the purpose, or a cheaper way to the same result. An idea that adds a capability is not grilled: note it in one line as deferred (in a spec, an Out of Scope row) and move on.

Propose a design pattern, as a question, only when it removes lines, files, concepts or cases compared with the direct approach (a lookup table instead of an if-chain), and say what it removes. A pattern that adds a layer for flexibility never qualifies.

## One question per turn

Every turn of yours holds exactly one question, written in your reply's text as the last thing in the turn. If a question tool fails, ask in text and end the turn. A question you could not ask is never yours to answer.

Each question has three parts:

1. **The question**, answerable in a word or a short sentence.
2. **The options**, labelled (a), (b), (c): concrete choices ("download the file" or "email the file"). List every option you seriously considered, so the rejected ones stay on the record.
3. **Your recommendation**: exactly one option, with one or two sentences of reasoning, so I can accept it in a word.

Ask first the question whose answer prunes others. An answer outside your options is the answer.

## Two escapes

They let me hand one question, or every question left, to you. They are mine to use; never use one on my behalf.

- **"you decide"**: your recommended option becomes the answer. It is your decision, so wherever the session is written down it is marked `Decided by: agent`. Say in one line which option you took, then ask the next question.
- **"decide the rest"**: stop asking about the branches. In your next turn, list every branch not yet asked, each with the default you would choose and a short reason, and end with one question: which of them I want to change. The ones I leave stand as your decisions (`Decided by: agent`); the ones I change are mine (`Decided by: user`). A question the calling skill still owes after that is still asked: spec-driven's scope question and the shared-understanding check. "Decide the rest" does not confirm shared understanding.

After either escape, what I decided earlier stays decided.

## Say what each decision binds

When the session is written down (a Grilling Record, a spec), each recommendation says what its answer would bind:

- **project**: a future feature has to follow this decision or knowingly change it.
- **feature**: it matters only to the thing being planned now.

The test is one question: if someone built the next feature without knowing this, could they break it or contradict it? If yes, it binds the project. For example: "Recommended: (a), binds the project, because every later export will reuse this delimiter." I can correct it in the same reply. When nothing is written down, skip this.

## Shared understanding

When no branch that matters is left, say so, summarize the decisions in a short list, list the menial defaults you settled, one line each, and ask me to confirm that we share an understanding. Until I confirm, do not act on the plan. Keeping the written account of the session current is not acting on it.

Next: ask the first question and end the turn.
