# Batch Workers

Open this when `tasks.md` holds more than eight unticked Tasks at the start of Execute.

## 1. Offer, then wait

Pack the Tasks into batches and offer them to the user before the first Task. Start no worker until the user accepts. When they decline, build every Task yourself with `execute-2-task.md`.

> This feature has <T> Tasks in <N> Tickets. I can give them to <K> workers, about seven Tasks each, whole Tickets per worker. Each worker builds its Tasks in order and reports back before the next one starts. Shall I work that way?

## 2. Packing

A batch is one or more consecutive whole Tickets, taken in the order `tasks.md` lists them.

1. Walk the Tickets in order and add each whole Ticket to the current batch.
2. When the batch holds seven Tasks or more and Tickets remain, close it and start the next.
3. Never split a Ticket across two workers.
4. When the last batch holds one or two Tasks, add them to the batch before it.

A Ticket of more than ten Tasks was sliced too coarsely. Tell the user; do not split it here.

## 3. What a worker gets

Start each worker as a sub-agent with a prompt that holds:

- the feature name, the paths of `spec.md`, `design.md` (when it exists), `tasks.md` and the feature's Grilling Record;
- the IDs of its Tasks, in order, and the instruction to build no other Task;
- the instruction to load the `spec-driven` skill by name and to follow `execute-2-task.md` for every Task, gate and commit included;
- that the user gave Execution Approval, on which date;
- that it starts no sub-agent of its own, pushes nothing, and stops at the first gate it cannot make pass;
- the report format below.

## 4. What a worker reports

```
Batch <n> complete | stopped at T<id>:
- Tasks done: T<id> <commit hash>, ...
- Tests: <N passed, N failed>
- Deviations/blockers: none | <description, with each SPEC_DEVIATION and doubt>
```

No logs and no full test output.

## 5. Between batches

Batches run one after another, never at the same time.

1. Read the report. Check with `git log` that each named commit exists and that its Task is ticked in `tasks.md`.
2. When every Task of the batch is done, start the next batch.
3. When a worker stopped, start nothing more. Tell the user which Task stopped and why, and wait for their choice.
4. Pass each report's deviations and the ideas it surfaced on to the user.

After the last batch, open `execute-3-verify.md` yourself. A worker never starts the Verifier.
