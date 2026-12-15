# Audit of `skills/spec-driven/references/code-analysis.md`

- **Words**: 420 · **Lines**: 103 (`wc -l`; 104 with the last line)
- **What the file is for**: Tells the agent which code-search tools to use (graphify, then ast-grep, ripgrep, grep) and how to fall back when one is missing.
- **Files read completely besides this one**: none in full besides the passages below; read in full the relevant sections: `skills/spec-driven/SKILL.md` (L30-L40, L95-L101, L185-L217, the only file that names this one), `skills/spec-driven/references/standards.md` section 4 (L124-L142), `skills/spec-driven/scripts/graph_queries.py` (docstring L1-L25 and `main` L208-L235), `skills/spec-driven/scripts/prep_review.py` (`ensure_graphify`, L138-L159), `install.sh` (L76-L89), `agents/spec-reviewer.md` (L14-L15), `agents/change-reviewer.md` (L15, L60-L62).

## Summary

The only workflow-relevant content (graphify commands, "no embeddings, read the code", "stop if graphify is missing") is already stated, at the moment of action, in `standards.md` section 4. The rest is a generic search tutorial a coding agent does not need: a bash "Detection" block that is a syntax error (empty `then` branch), JavaScript-only examples with a literal `[extension]` placeholder, performance tips that include a `--max-depth` flag GNU grep does not have, an emoji install nag for ast-grep (which `install.sh` never installs, so it would fire every session), and a "When to Use" list no decision depends on. The opening "graceful degradation" frame contradicts the file's own rule to stop when graphify is missing. The file could lose about 334 of 420 words, or be folded into `standards.md` section 4 entirely.

## 1. Too verbose

| Lines | Words now | Words after | Quote (start of the passage) | Shorter wording |
| --- | ---: | ---: | --- | --- |
| L14-L68 | 151 | 27 | "Check tool availability before use: … if command -v sg >/dev/null 2>&1; then # Use ast-grep for structural search elif …" | Use `sg` (ast-grep) for structural patterns when installed, else `rg`, else `grep`. Example: `sg -p 'class $NAME { $$$ }'`; with rg, filter by file type (`-t`). |
| L72-L77 | 34 | 14 | "**Best practices:** - Limit to source file extensions relevant to project - Exclude directories: `node_modules`, `vendor`, …" | Search only the project's source directories and extensions; exclude `node_modules`, `vendor`, `dist`, `build`, `.git`. |

Notes on L14-L68: the bash block L19-L26 does not parse (`bash -n` reports "syntax error near unexpected token `elif'", because each branch holds only a comment). The three example groups (L31-L67) are all JavaScript/TypeScript patterns and use a literal `[extension]` placeholder in `--type-add 'source:*.[extension]'`, so they cannot be run as written.

Smaller passages: 0.

## 2. Contradictions

| Lines here | Quote here | Other file and lines | Quote there | Why they conflict | Which should win | Confidence |
| --- | --- | --- | --- | --- | --- | --- |
| L3, L5-L10 (vs L87 of this file) | "Use graceful degradation for code search and structural analysis." … "1. **graphify** … 2. **ast-grep** … 3. **ripgrep** … 4. **grep** - Standard text search (always available)" | this file L87; `skills/spec-driven/references/standards.md` L128 | L87: "If graphify is unavailable, stop and tell the user before any search-before-adding step"; standards L128: "If `graphify` is missing, stop and tell the user: duplicate detection has no evidence without it." | The file frames graphify as tier 1 of a fallback chain ending in "always available" grep, so a reader degrades to rg/grep when graphify is absent; L87 and standards.md say stop instead. The Detection block (L18-L26) also checks only sg/rg/grep, never graphify. | The stop rule (standards.md section 4). Drop the "graceful degradation" frame or limit it to ast-grep vs rg vs grep. | medium |

## 3. Already covered elsewhere

| Lines here | Quote here | Other file and lines | Kind (identical, paraphrase, summary) | Single home |
| --- | --- | --- | --- | --- |
| L7 | "`graphify update .` (incremental), `graphify query \"<question>\"`, `graphify explain \"<symbol>\"` … `graphify-out/` stays out of git via `.git/info/exclude`." | `skills/spec-driven/references/standards.md` L128-L130, L142; `skills/spec-driven/SKILL.md` L100; subcommands in `skills/spec-driven/scripts/graph_queries.py` L9-L19 | paraphrase | `standards.md` section 4 (the steps are run there; the subcommand list belongs to the script's `--help`/docstring) |
| L9 (tail) | "including what the graph cannot see (string keys, config, SQL)" | `skills/spec-driven/references/standards.md` L131 | paraphrase | `standards.md` section 4 |
| L12 | "graphify has no embeddings: it finds candidates by structure and names. Search by concept words and synonyms, then read the code…" | `skills/spec-driven/references/standards.md` L129, L132; `skills/spec-driven/scripts/graph_queries.py` L6-L7 | paraphrase | `standards.md` section 4 |
| L87 | "If graphify is unavailable, stop and tell the user before any search-before-adding step … `uv tool install graphifyy`." | `skills/spec-driven/references/standards.md` L128; install command in `skills/spec-driven/scripts/prep_review.py` L142-L143 and `install.sh` L80-L81 | paraphrase | `standards.md` section 4 (add the install command there if wanted) |

Words covered elsewhere: 49 + ~10 + 26 + 28 = ~113.

## 4. Serves no purpose

| Lines | Words | Quote | Why |
| --- | ---: | --- | --- |
| L96-L104 | 34 | "## When to Use - Finding usage patterns across codebase - Identifying code structure and organization …" | No step chooses whether to search based on this list; SKILL.md L217 already says when the file applies. Helps none of the 11 outcomes. |
| L79-L83 | 22 | "**Performance tips:** - Use specific patterns over broad searches - Limit directory depth with `--max-depth` (ripgrep/grep) - Cache results…" | Generic advice a coding agent already follows; "Cache results" has no mechanism anywhere in the skill; GNU grep has no `--max-depth` option (only rg does), so one tip is wrong (medium confidence: verified against `rg --help`; local `grep --help` shows a different, non-GNU `--depth`). |
| L89-L94 | 21 | "If ast-grep unavailable, display once per session: ⚠️ ast-grep not detected. Install for more precise structural code analysis." | A user-facing install nag. `install.sh` installs graphify and checks fd but never ast-grep (`sg` is not installed on this machine), so it would fire in every session. Nothing reads it; it also runs against SKILL.md L209 "do not narrate the machinery". |

## Totals

- Words now: 420
- Words saved by shortening: 144
- Words that are covered elsewhere and could go from this file: ~113
- Words that serve no purpose: 77
- Estimated words left: ~86
