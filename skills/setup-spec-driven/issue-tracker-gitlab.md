# Issue tracker: GitLab

Issues for this repository are GitLab issues, handled with the [`glab`](https://gitlab.com/gitlab-org/cli) CLI, which infers the repository from the clone.

- **Create**: `glab issue create --title "..." --description "..."`, with a heredoc for a multi-line description. Blocking issues go in the body's `## Blocked by` section.
- **Read**: `glab issue view <number> -F json`.
- **Find by title**: `glab issue list --search "<title>" -F json`.
- **Edit in place**: `glab issue update <number> --title "..." --description "..."`.
