# The small-model loop

From 2026-12-17 the skills were changed in small iterations and each iteration was tried on GLM 5.3 Flash. This folder holds one file per iteration: what was changed and why, the run that tried it, and what it showed.

Every run used the same request, the same clone of `personal_assistant`, opencode 2.5.1 in print mode with a throwaway home, and me playing the user with one fixed intent (search matches Titles and Message text, a deleted Conversation goes with its Messages, the design is written down). Sessions, transcripts and the clones are in `~/Documents/sdd-trials/2026-12-16-glm-5.3-flash-opencode/run-<letter>/`, outside this public repository.

The baseline is [trial 2](../small-model-trial-2.md): run A (skills before `fit-smaller-models`) and run B (skills after it). Its eight open problems are the starting list.

| Iteration | Changes | Run | Outcome |
|---|---|---|---|
| [1](iteration-1.md) | 8: trial 2's problems and the re-verification rule | C | Cut short: a harness message made GLM answer its own grill |
| [2](iteration-2.md) | a question that cannot be asked is never answered by the agent | D | Planned correctly; a hidden agent was declared missing; my "accept all" was taken as approval |
| [3](iteration-3.md) | start a hidden agent anyway; never infer a waiver; no unasked Unchanged Behavior | E | Cut short: a harness message made GLM skip review and approval and build |
| [4](iteration-4.md) | a harness message is never a go-ahead (and the trial denies the question tool) | F | Full flow, PASS, $1.03 |
| [5](iteration-5.md) | literal scope question; commit after applying Findings; validator sub-headings; shorter risk check | G, H | Full flow twice, PASS, $0.45 and $0.67 |
| [6](iteration-6.md) | an error in another feature cannot be deferred | I | Full flow, PASS, $1.23; 34 failed items put one per turn |
| [7](iteration-7.md) | failed items with one cause are one item | J | Full flow, PASS, $1.07; copied old spec layout; fix Task order |
| [8](iteration-8.md) | the template, not an older spec's layout; a fix Task that adds a Scenario comes first | K | Full flow, PASS, $0.71 |

Five consecutive runs (G to K) passed. [Iteration 8](iteration-8.md) ends with where the loop stands and what remains open.

The longer write-ups of runs C to H are in [small-model-trial-3.md](../small-model-trial-3.md).
