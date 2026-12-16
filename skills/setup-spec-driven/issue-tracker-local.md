# Issue tracker: Local Markdown

Issues for this repository are Markdown files under `.scratch/`.

- Each feature has a folder named like its spec folder: `.scratch/<feature>/`.
- Each issue is one file, `.scratch/<feature>/issues/<NN>-<slug>.md`, numbered from `01`. Its ID is that path from the repository root.
- A file starts with `# <NN>: <title>`, a `Status:` line (`open` or `closed`) and a `Blocked by:` line listing the IDs of the issues that block it.
- The spec is never copied: it stays at `.specs/features/<feature>/spec.md`, and each issue links to it.
- **Create**: write the file, creating the folders if needed. **Read**: open the file at its path. **Edit in place**: edit that file.
