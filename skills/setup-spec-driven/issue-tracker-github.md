# Issue tracker: GitHub

Issues for this repository are GitHub issues, handled with the `gh` CLI, which infers the repository from the clone.

- **Create**: `gh issue create --title "..." --body-file -`, with the body on standard input. Add `--blocked-by <number>,<number>` for the Ticket's blocking issues.
- **Read**: `gh issue view <number> --json number,title,body,labels,comments`.
- **Find by title**: `gh issue list --state all --search "in:title \"<title>\"" --json number,title`.
- **Edit in place**: `gh issue edit <number> --title "..." --body-file -`.
