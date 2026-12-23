"""skill_layout.py - check the word limits and the layout of a skills tree (D-fit-smaller-models.29, .44).

A file's kind follows from its path. Under a workflow skill, SKILL.md and every
file in pieces/ is a Piece, every file in triggers/ is a Trigger file, and any
other Markdown file is of unknown kind. Every Markdown file under agents/ is an
agent file. A word is what `wc -w` counts.

This is test support for this repository; it is not installed with the skills.
"""

import os
import re

WORKFLOW_SKILLS = ("spec-driven", "grilling", "domain-modeling", "tdd", "spec-review", "code-review")

PIECE_LIMIT = 1200
TRIGGER_LIMIT = 1200
AGENT_LIMIT = 1600
MAIN_PATH_LIMIT = 24000

LINK_RE = re.compile(r"\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")  # a Markdown link to a .md file
FENCE_RE = re.compile(r"^\s*(```|~~~)")
SKILL_DIR_TEXT = "<skill-dir>"


def _text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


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


def _rel(root, path):
    return os.path.relpath(path, root)


def word_limits(root):
    """One message for each file above its word limit, and one for a Main path above its budget."""
    limits = {"Piece": PIECE_LIMIT, "Trigger file": TRIGGER_LIMIT, "agent file": AGENT_LIMIT}
    messages = []
    main_path = 0
    for kind, path in _files(root):
        words = len(_text(path).split())
        if kind != "Trigger file":
            main_path += words
        if words > limits[kind]:
            messages.append(f"{_rel(root, path)}: {words} words, above the limit of {limits[kind]} for a {kind}")
    if main_path > MAIN_PATH_LIMIT:
        messages.append(f"the Pieces and agent files hold {main_path} words, above the limit of {MAIN_PATH_LIMIT}")
    return messages


def _links(text):
    """The .md link targets of a text, leaving out those inside fenced code blocks (template text)."""
    targets, fenced = [], False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            targets += LINK_RE.findall(line)
    return targets


def handoffs(root):
    """One message for each Piece without a final Next: line and for each sideways link from a Piece.

    A link from a Piece to a Markdown file under skills/ or agents/ may point only to a
    Trigger file or to a Piece that its Next: line names.
    """
    kinds = {os.path.realpath(path): kind for kind, path in _files(root)}
    watched = [os.path.realpath(os.path.join(root, d)) + os.sep for d in ("skills", "agents")]
    messages = []
    for kind, path in _files(root):
        if kind != "Piece":
            continue
        text = _text(path)
        lines = [ln for ln in text.splitlines() if ln.strip()]
        last = lines[-1].strip() if lines else ""
        if not last.startswith("Next:"):
            messages.append(f"{_rel(root, path)}: the last line is not a Next: line")
        for target in _links(text):
            resolved = os.path.realpath(os.path.join(os.path.dirname(path), target))
            if not any(resolved.startswith(w) for w in watched):
                continue
            kind_of_target = kinds.get(resolved)
            if kind_of_target == "Trigger file":
                continue
            if kind_of_target == "Piece" and last.startswith("Next:") and f"]({target}" in last:
                continue
            messages.append(f"{_rel(root, path)}: links {target}, which is neither a Trigger file nor a Piece its Next: line names")
    return messages


def unknown_files(root):
    """One message for each Markdown file under a workflow skill that is neither a Piece nor a Trigger file."""
    known = {os.path.realpath(path) for _, path in _files(root)}
    messages = []
    for skill in WORKFLOW_SKILLS:
        for folder, _, names in os.walk(os.path.join(root, "skills", skill)):
            for name in sorted(names):
                path = os.path.join(folder, name)
                if name.endswith(".md") and os.path.realpath(path) not in known:
                    messages.append(f"{_rel(root, path)}: a Markdown file that is neither a Piece nor a Trigger file")
    return messages


def skill_dir_text(root):
    """One message for each Markdown file of a workflow skill or under agents/ that holds the text <skill-dir>."""
    messages = []
    folders = [os.path.join(root, "skills", skill) for skill in WORKFLOW_SKILLS] + [os.path.join(root, "agents")]
    for top in folders:
        for folder, _, names in os.walk(top):
            for name in sorted(names):
                path = os.path.join(folder, name)
                if name.endswith(".md") and SKILL_DIR_TEXT in _text(path):
                    messages.append(f"{_rel(root, path)}: holds the text {SKILL_DIR_TEXT}; name the folder with {{{{SPEC_DRIVEN_DIR}}}}")
    return messages


def check(root):
    """Every message of the word limits and the layout of the tree."""
    return word_limits(root) + handoffs(root) + unknown_files(root) + skill_dir_text(root)
