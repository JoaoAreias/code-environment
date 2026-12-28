# Logic Prototype

One self-contained HTML file that lets anyone drive a state model by clicking buttons: for questions about business logic, state transitions or data shape that look fine on paper and feel wrong once pushed through real cases. With nothing to install, a designer, a PM or a domain expert can feel the model themselves, so it speaks their language, not the code's.

## 1. State the question

Before writing code, write one paragraph on the state model and the question, in a visible intro at the top of the demo, so the answer can be checked later.

## 2. Put the logic in one DOM-free module

Put the logic that answers the question in one `<script>` block, as a small module that never touches the DOM, `document` or button handlers. The page calls into it; nothing flows the other way. Choose the shape that fits the question, not the one easiest to wire:

- **A reducer**, `(state, action) => state`, when actions are discrete events and state is one value.
- **A state machine**, when "which actions are legal right now" is part of the question.
- **A few functions over a plain data type**, when there is no current state, only transformations.
- **A class with a clear method surface**, when the logic owns ongoing internal state.

## 3. Build the HTML file

Plain HTML, CSS and JavaScript, everything inline: no framework, no bundler, no server, so it opens by double-click and survives being emailed. Every label uses domain language, not code. Lay it out top to bottom:

1. **Title and one line** saying what the demo explores (the question).
2. **Current state**: the full relevant state as a readable panel of labelled fields, not raw JSON, re-rendered after every click, with what just changed called out.
3. **Free-play buttons**: one per action, always available, each dispatching its action and re-rendering.
4. **Guided walkthroughs**, one per tab: a short plain description of the situation and what to watch for, then the ordered buttons to press. Each step is a real button that performs its action. Starting a walkthrough resets to a known state, so it runs the same way every time. Cover the happy path, a tricky edge case and an attempt at something that should be illegal.

Keep it readable and restrained: clean type, generous spacing, one accent colour, no animations. A persistence question uses a `localStorage` key whose name starts with `PROTOTYPE`.

## 4. Hand it over

Send the file or open it. The useful moments are "wait, that shouldn't be possible" and "I assumed X would differ": bugs in the idea. Add actions or walkthroughs when the user asks. When the user says the question is settled, follow the hand-off in [SKILL.md](SKILL.md); the whole file stays on the throwaway branch.
