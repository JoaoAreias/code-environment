---
name: grilling
description: Grill the user about a plan, decision, or idea, starting from its purpose and asking only what matters to it. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview me about this until we reach a shared understanding. Start from why it exists, ask only the questions that matter to that purpose, and resolve dependencies between decisions one by one. For each question, provide your recommended answer.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a *fact* can be found by exploring the environment (filesystem, tools, etc.), look it up rather than asking me. The *decisions*, though, are mine — put each one to me and wait for my answer.

Do not act on it until I confirm we have reached a shared understanding.

## Start from the glossary and the purpose

When the session keeps a glossary, read the whole `CONTEXT.md` (its terms, Relationships and Rules), and `CONTEXT-MAP.md` when the repository has one, before the first question. Every question then uses the glossary's terms.

Then make the purpose clear: why the thing is being built, or why the decision is being made. When the request and what you found do not make it clear, your first questions clarify it. Ask no other question until the purpose is clear, with one exception: a skill that runs this grill may put one question of its own first, as spec-driven's Specify does when its search finds a Redundant Feature (the capability already exists, so what is needed beyond it comes before why). State the purpose in the glossary's terms, and judge every later question against it.

## Model the domain

The questions model the domain the subject talks about: which concepts it involves, what each one means, how they relate, which invariants hold, and how they change over time (their lifecycles). This skill decides what is asked. Record each term, relationship and rule the grill settles, and each Decision, as `domain-modeling` says; it decides what is written and how.

Tactical patterns (Aggregates, Value Objects, Repositories, Domain Events, Factories) appear only when a stated need calls for them, never by default. Asking what a *Rate* is, and when it is fixed, is modeling the domain; a `Rate` Value Object class is not, unless a need asks for one.

## Ask only what matters

Ask three kinds of question:

1. **The purpose**: questions whose answer directly affects it.
2. **Hard-to-reverse decisions**: choices that are costly to undo once they are built or announced.
3. **Ideas for improvement**: ways to serve the purpose better at the same or lower cost (see below).

Challenge a vague answer only where the vagueness bears on one of these three kinds. Every other branch is menial, such as how to treat a missing value or an empty group. Do not ask about it: settle it yourself with the simplest rule that works. List those defaults, one line each, at the shared-understanding check, so I can override any of them in one reply. There is no fixed number of questions.

## Recommend the simplest option

Your recommendation is the simplest option that meets the stated need. Recommend a more complex option only when you name the need it serves. "More rigorous", "more robust", "best practice", "future-proof" and "reusable later" are never your justification for an option. When I use one of these words, ask for the concrete case I mean ("robust against what?"). My answer is the need.

## Ideas for improvement

An idea for improvement serves the purpose at the same or lower cost: a simpler approach, dropping a part that does not serve the purpose, or a cheaper way to the same result. An idea that adds a capability is not grilled. Note it in one line as deferred (in a spec, as an Out of Scope row) and move on.

You may propose a design pattern, as a question, only when it removes something compared with the direct approach: lines, files, concepts or cases to handle. A lookup table instead of an if-chain, an existing library call instead of hand-written code, and one generic function instead of three near-copies all qualify. The proposal states concretely what it removes, for example "about 40 lines and 2 functions fewer". A pattern that adds a layer for flexibility never qualifies.

## One question per turn

Every turn of yours contains exactly one question, and it is the last thing in the turn. There is no faster pace and no menu of paces: a turn never holds two questions, even when they look independent, because my answer to the first usually changes the second.

Each question has three parts:

1. **The question**, phrased so it can be answered in a word or a short sentence.
2. **The options**, labelled (a), (b), (c). They are concrete choices ("download the file" or "email the file"), never "Option A" or "how should it work?". List every option you seriously considered, so that the ones I reject stay on the record.
3. **Your recommendation**: exactly one option marked as recommended, with one or two sentences of reasoning. You have explored the environment; I should be able to accept your recommendation in a word.

Ask in dependency order: a question whose answer prunes other questions comes first. If I answer with something that is none of your options, take it as the answer. If I reject every option, ask the same decision again with new options; that is a retry of the same question, not a new one.

## Two escapes

The escapes let me hand one question, or every question left, to you without discussing it. They are mine to use; never use one on my behalf.

- **"you decide"**: when I answer a question with "you decide" (or words that plainly mean it), your recommended option becomes the answer. It is a decision you made, not one I made, so wherever the session is written down it is marked `Decided by: agent`. Say in one line which option you took, then ask the next question.
- **"decide the rest"**: when I answer with "decide the rest", stop asking. In your next turn, list every branch you have not asked yet, each with the one default you would choose and a short reason. End that turn with its one question, which of them I want to change, and wait. I override any of them in a single reply; the ones I leave alone stand as your decisions (`Decided by: agent`), and the ones I change are mine (`Decided by: user`). Do nothing else until I reply: "decide the rest" hands you the remaining choices, it does not confirm shared understanding.

After either escape, anything I decided earlier stays decided. Do not reopen it.

## Say what each decision binds

When the session's decisions are being written down (a Grilling Record, a spec), state in each recommendation what the recommended answer would bind:

- **project**: a future feature has to follow this decision or knowingly change it.
- **feature**: the decision matters only to the thing being planned now.

Write it as part of the recommendation, for example "Recommended: (a), binds the project, because every later export will reuse this delimiter." I can correct the binding in the same reply as my answer. When nothing is being written down, skip this.

## Shared understanding

When no branch that matters is left, say so, summarise the decisions in a short list, list the menial defaults you settled (one line each), and ask me to confirm that we have reached a shared understanding. Until I confirm, do not act on the plan. Keeping the written account of the session up to date as we go is not acting on the plan.
