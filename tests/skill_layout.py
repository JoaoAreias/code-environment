"""skill_layout.py - check the word limits of a skills tree (D-fit-smaller-models.29, .44).

A file's kind follows from its path. Under a workflow skill, SKILL.md and every
file in pieces/ is a Piece, and every file in triggers/ is a Trigger file. Every
Markdown file under agents/ is an agent file. A word is what `wc -w` counts.

This is test support for this repository; it is not installed with the skills.
"""

import os

WORKFLOW_SKILLS = ("spec-driven", "grilling", "domain-modeling", "tdd", "spec-review", "code-review")

PIECE_LIMIT = 1100
TRIGGER_LIMIT = 1100
AGENT_LIMIT = 1600
MAIN_PATH_LIMIT = 20000


def _words(path):
    with open(path, encoding="utf-8") as f:
        return len(f.read().split())


def _markdown(folder):
    if not os.path.isdir(folder):
        return []
    return sorted(os.path.join(folder, name) for name in os.listdir(folder) if name.endswith(".md"))


def _files(root):
    """Yield (kind, path) for every Piece, Trigger file and agent file of the tree."""
    for skill in WORKFLOW_SKILLS:
        skill_dir = os.path.join(root, "skills", skill)
        entry = os.path.join(skill_dir, "SKILL.md")
        if os.path.isfile(entry):
            yield "Piece", entry
        for path in _markdown(os.path.join(skill_dir, "pieces")):
            yield "Piece", path
        for path in _markdown(os.path.join(skill_dir, "triggers")):
            yield "Trigger file", path
    for path in _markdown(os.path.join(root, "agents")):
        yield "agent file", path


def check(root):
    """Return one message for each file above its word limit and for a Main path above its budget."""
    limits = {"Piece": PIECE_LIMIT, "Trigger file": TRIGGER_LIMIT, "agent file": AGENT_LIMIT}
    messages = []
    main_path = 0
    for kind, path in _files(root):
        words = _words(path)
        if kind != "Trigger file":
            main_path += words
        if words > limits[kind]:
            rel = os.path.relpath(path, root)
            messages.append(f"{rel}: {words} words, above the limit of {limits[kind]} for a {kind}")
    if main_path > MAIN_PATH_LIMIT:
        messages.append(f"the Pieces and agent files hold {main_path} words, above the limit of {MAIN_PATH_LIMIT}")
    return messages
