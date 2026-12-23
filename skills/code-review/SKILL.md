---
name: code-review
description: Human-triggered Change Review of committed work against its spec-driven Spec, after the Verifier passed. Runs the independent change-reviewer agent with graphify and SonarQube evidence. Use only when the user types /code-review.
disable-model-invocation: true
argument-hint: "[feature] [--base REF] [--no-spec] [--unverified] [--sonar-project KEY]"
---

Change Review of committed work. `SD` = `{{SPEC_DRIVEN_DIR}}`. `<arguments>` = whatever the user typed after the command (may be empty).

1. **SonarQube check.** Look for SonarQube MCP tools among the tools available to you: names containing `sonar`, such as `search_sonar_issues_in_projects`. Some harnesses list them as deferred tools. When there are none, tell the user that SonarQube is not configured or not connected, and ask them to choose:
   - **fix the connection**: they fix it and run `/code-review` again;
   - **run without SonarQube**: the review runs on graphify and the other evidence, and its context says the Sonar evidence is missing.

   End the turn and wait. Start the review without SonarQube only after the user chooses that, and then add `--no-sonar` in step 2.
2. From the repository root, run `python3 SD/scripts/prep_review.py change <arguments>`, leaving out any `--sonar-project KEY` pair.
   - Exit 1 (`STOP: ...`): show the message to the user verbatim and stop.
   - Exit 0: the output is the **Review context**. If the user passed `--sonar-project KEY`, append the line `- Sonar project: KEY`.
3. Start a sub-agent of the type `change-reviewer` with the Review context, verbatim, as its whole prompt. Add nothing: no summary, no opinion about the code.
   - The list of agent types may not show `change-reviewer`: start it anyway. Only when that call fails, stop and tell the user that the Change Review cannot run until that agent is installed. Never start another agent type in its place, and never write a reviewer prompt of your own.
4. When it returns: if its reply starts with `STOP:`, show it to the user and stop.

Next: open `SD/pieces/review-1-dispositions.md` with the reviewer's report.
