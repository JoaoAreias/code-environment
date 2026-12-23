---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

## Pick a branch

Find the question from the user's prompt and the surrounding code, or ask:

- **"Does this logic or state model feel right?"**: open [LOGIC.md](LOGIC.md).
- **"What should this look like?"**: open [UI.md](UI.md).

If the question stays ambiguous and the user is not reachable, pick the branch that matches the surrounding code (a backend module is logic, a page or component is UI) and state that assumption at the top of the prototype.

## Rules for both branches

1. **Marked as throwaway.** Put the prototype next to the module or page it is for, and name it so a reader sees it is a prototype. Follow the project's existing conventions for routes and files; never invent a new top-level structure.
2. **Trivial to run.** A logic prototype is one HTML file the user double-clicks. A UI prototype is a URL on the app's usual dev command.
3. **No writes to real storage.** Keep state in memory; a UI prototype may read the app's real data. When the question is about persistence, use a scratch store named so it is plainly disposable ("PROTOTYPE, wipe me").
4. **Skip the polish.** No tests, no error handling beyond what keeps it runnable, no abstractions.
5. **Never production code.** No part of a prototype moves into the real code, and this skill never edits production code.

## When the user says the question is settled

The user decides that the question is settled. Then do these steps in order:

1. **Write the question and the verdict**, one sentence each. Question: "does the order state machine cover a payment under review?" Verdict: "orders need a held state".
2. **Commit the prototype to a throwaway branch** whose name says what it is (`prototype/order-held-state`), with the question and the verdict in the commit message. Any edit to a real file that wired the prototype in (a route, an import, a task-runner entry) belongs to the prototype and is committed there too. The branch is the evidence of how the verdict was reached, and it is never merged.
3. **Leave the main branch as it was.** Switch back and check `git status`: no prototype file is there, and no other file changed.
4. **Hand the verdict to Specify.** Load `spec-driven` by name with your harness's skill tool, or read `../spec-driven/SKILL.md` from this skill's directory when it cannot load a skill by name. Start its Specify phase with the question, the verdict and the branch's name. Specify takes the verdict as given, cites the branch in its Grilling Record's Context, and writes the Scenarios the real code must satisfy.

Do not copy prototype code or the validated behaviour onto the main branch, however small. The real code is written in spec-driven's Execute, from the spec.
