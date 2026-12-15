# Brief: audit of one skill file

You audit exactly one file of the repository `/home/joaoareias/code-environment`. Your task message names it, and names the two files you write. Do not edit, move or delete anything else in the repository.

You work alone. Other agents audit the other files at the same time; do not read their reports. Form your own judgment from the files themselves.

## Background

The repository holds skills (Markdown prompts under `skills/`) and two reviewer agents (under `agents/`) that coding agents load. Most of them belong to a "spec-driven" workflow, with Python validators under `skills/spec-driven/scripts/`. The owner finds the prompts too long and too complicated for smaller models, and wants every file audited before simplifying them.

The owner wants a coding agent to deliver these outcomes, the way a staff engineer would. An instruction has a purpose when it helps with at least one of them:

1. no bugs
2. low coupling
3. the change respects the agreed design and the existing architecture
4. reuse of libraries, frameworks and existing code instead of re-implementing
5. tests that are actually useful
6. simplicity: nothing more than is needed
7. honesty about what was done and not done
8. true edge cases thought through, not imagined ones
9. a change that touches only what is needed
10. the change is what the user actually asked for
11. a readable trail that can be referenced later and survives a context compaction

A skill outside the workflow (for example one about writing style) has its own purpose, stated in its description. Judge its instructions against that purpose.

`docs/research/skill-audit/per-file/INVENTORY.md` lists all 51 files with their headings, line numbers and word counts. Use it to find where a topic may also be written.

## What to find

Read your file completely, with line numbers. Then find four kinds of problem.

### 1. Too verbose

A passage that gives its instruction in materially more words than the instruction needs: rationale the reader does not need in order to act, history, repeated emphasis, several examples where one is enough, a restatement of what the same file already said, a long template around a few required fields.

For every passage where at least 15 words can be saved, write the shorter wording yourself. The shorter wording must keep every instruction of the original. If you cannot shorten it without losing an instruction, it is not verbose.

### 2. Contradicts another file

Two instructions that cannot both be followed, or that give different values for the same thing: a number, a name, an order of steps, a condition, who does something, what a term means. A statement about what a script does also counts, when the script does not do it: open the script and check.

To find them, do not rely on memory. For each rule in your file, search the other files (`rg -n` over `skills/` and `agents/`, using the rule's key terms and their synonyms), and read the passages you find. Also read completely every file that your file names, and every file that names your file. Report a contradiction only after you have read both passages. Quote both.

Contradictions inside your own file count too.

### 3. Already covered elsewhere

An instruction in your file that another file also states: word for word, as a paraphrase, or as a summary that points to the other file. An instruction stated twice inside your own file counts too.

For each one, say which place should be its single home: the place where a reader needs it at the moment they act on it.

### 4. Serves no purpose

An instruction or passage that helps with none of the outcomes above (or, for a skill outside the workflow, with none of its own stated purpose), and whose output no later step, script or person reads. To claim that nothing reads an output, search for a reader first.

## Evidence rules

- Give line numbers for everything, as `L12` or `L12-L18`.
- Quote the exact words, at most 25 words per quote. Use `…` to cut the middle of a long passage.
- Count words with `wc -w` or by hand; estimates are marked `~`.
- When you are not sure, say so and give your confidence. Do not report a problem you could not confirm by reading.
- Report what you find even when it is unflattering. This text was written by language models over many iterations. Long is not the same as important, and neither is emphatic.
- Report nothing for a category when you find nothing. An honest "none found" is a result.

## Output 1: the report (Markdown)

Write it to the report path in your task message, in this shape:

```markdown
# Audit of `<file path>`

- **Words**: <n> · **Lines**: <n>
- **What the file is for**: <one sentence>
- **Files read completely besides this one**: <paths>

## Summary

<At most 120 words: the main problems, and how many words the file could lose.>

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |

<One row per passage that saves at least 15 words, largest saving first. Then one line with the number of smaller passages and the words they would save together.>

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |

## Totals

- Words now: <n>
- Words saved by shortening: <n>
- Words that are covered elsewhere and could go from this file: <n>
- Words that serve no purpose: <n>
- Estimated words left: <n>
```

## Output 2: the findings (JSON)

Write the same findings to the JSON path in your task message, as one object with exactly these keys. Then run `python3 -m json.tool <path> > /dev/null` and fix the file until that command succeeds.

```json
{
  "file": "skills/example/SKILL.md",
  "words": 1234,
  "purpose": "one sentence",
  "files_read_completely": ["skills/other/SKILL.md"],
  "verbose": [
    {"lines": "L10-L14", "words_now": 80, "words_after": 25, "quote": "…", "shorter": "…"}
  ],
  "verbose_small_items": {"count": 0, "words_saved": 0},
  "contradictions": [
    {"lines": "L20", "quote": "…", "other_file": "skills/other/SKILL.md", "other_lines": "L7", "other_quote": "…",
     "why": "…", "which_should_win": "…", "confidence": "high"}
  ],
  "covered_elsewhere": [
    {"lines": "L30-L33", "words": 60, "quote": "…", "other_file": "skills/other/SKILL.md", "other_lines": "L40-L44",
     "kind": "paraphrase", "single_home": "skills/other/SKILL.md"}
  ],
  "no_purpose": [
    {"lines": "L50-L58", "words": 90, "quote": "…", "why": "…"}
  ],
  "totals": {"words_now": 1234, "saved_by_shortening": 0, "covered_elsewhere": 0, "no_purpose": 0, "estimated_left": 1234}
}
```

`confidence` is `high`, `medium` or `low`. `kind` is `identical`, `paraphrase` or `summary`. `other_file` is a path from the repository root; for a repeat inside your own file it is your own file's path.

## Your final answer

Return the structured result your task asks for: the counts and totals, and one sentence that names the single most important problem in the file.
