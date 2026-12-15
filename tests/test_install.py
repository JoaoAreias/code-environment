"""Scenario tests for install.sh. Fixtures: tests/fixtures/installed-*/ mirror a Claude config directory.

install.sh runs with CLAUDE_CONFIG_DIR, OPENCODE_CONFIG_DIR, PI_CODING_AGENT_DIR and HOME all pointing into one temp
directory, so it cannot reach the real configuration of the machine running the tests.
"""

import os
import shutil
import subprocess
import tempfile
import unittest

import fixtures

RETIRED = ("ask-matt", "implement", "to-spec", "to-tickets", "triage", "wayfinder", "wizard", "setup-matt-pocock-skills")


def sandbox(test):
    """Return (temp dir, Claude config dir inside it); the temp dir is removed when `test` finishes."""
    if shutil.which("graphify") is None:
        raise RuntimeError("graphify is not on PATH: without it install.sh would try to install it; install it first")
    tmp = tempfile.mkdtemp(prefix="install-fixture-")
    test.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
    claude = os.path.join(tmp, "claude")
    os.makedirs(os.path.join(claude, "skills"))
    return tmp, claude


def installed(case, *names):
    return os.path.join(fixtures.FIXTURES_DIR, case, "skills", *names)


def install(tmp, claude):
    """Run install.sh against the sandbox; return (exit code, stdout + stderr)."""
    home = os.path.join(tmp, "home")
    os.makedirs(home, exist_ok=True)
    env = {**os.environ, "CLAUDE_CONFIG_DIR": claude, "OPENCODE_CONFIG_DIR": os.path.join(tmp, "opencode"),
           "PI_CODING_AGENT_DIR": os.path.join(tmp, "omp"), "HOME": home}
    r = subprocess.run(["bash", os.path.join(fixtures.REPO_ROOT, "install.sh")], cwd=tmp, env=env, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def read(*parts):
    with open(os.path.join(*parts), "rb") as f:
        return f.read()


def frontmatter(*parts):
    """Return the frontmatter lines of a rendered file, without the `---` fences."""
    return read(*parts).decode().split("---\n")[1].splitlines()


def permission_rules(lines):
    """Return the rules of the frontmatter's `permissions` list, one dict of its keys per rule."""
    rules = []
    for line in lines[lines.index("permissions:") + 1:] if "permissions:" in lines else []:
        if not line.startswith(" "):
            break
        if line.lstrip().startswith("- "):
            rules.append({})
        key, value = line.lstrip(" -").split(":", 1)
        rules[-1][key] = value.strip().strip('"')
    return rules


class RetiredSkills(unittest.TestCase):

    def test_retired_skills_removed(self):
        """
        Scenario: FLOW-01.S1 retired skills removed
          Given a temporary Claude config directory whose skills/ holds this repository's shipped copies of ask-matt, implement, to-spec, to-tickets, triage, wayfinder, wizard and setup-matt-pocock-skills
          When install.sh runs with that directory
          Then none of those eight skill directories exist
        """
        tmp, claude = sandbox(self)
        shutil.copytree(installed("installed-retired"), os.path.join(claude, "skills"), dirs_exist_ok=True)
        self.assertEqual(sorted(os.listdir(os.path.join(claude, "skills"))), sorted(RETIRED))
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        left = [name for name in RETIRED if os.path.lexists(os.path.join(claude, "skills", name))]
        self.assertEqual(left, [], out)

    def test_another_sources_skill_survives(self):
        """
        Scenario: FLOW-01.S2 another source's skill survives
          Given a temporary Claude config directory whose skills/triage/SKILL.md was written by another source and lacks this repository's phrase
          When install.sh runs with that directory
          Then skills/triage/SKILL.md still exists with the same content
          And the output says "skipped triage: not installed by this repo"
        """
        tmp, claude = sandbox(self)
        shutil.copytree(installed("installed-other-triage"), os.path.join(claude, "skills"), dirs_exist_ok=True)
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        self.assertEqual(read(claude, "skills", "triage", "SKILL.md"), read(installed("installed-other-triage", "triage", "SKILL.md")))
        self.assertEqual(os.listdir(os.path.join(claude, "skills", "triage")), ["SKILL.md"])
        self.assertIn("skipped triage: not installed by this repo", out)

    def test_a_symlinked_skill_survives(self):
        """
        Scenario: FLOW-01.S3 a symlinked skill survives
          Given a temporary Claude config directory whose skills/implement is a symlink to a directory holding this repository's shipped implement skill
          When install.sh runs with that directory
          Then skills/implement is still a symlink and its target is unchanged
          And the output says "skipped implement: not installed by this repo"
        """
        tmp, claude = sandbox(self)
        target = os.path.join(tmp, "elsewhere", "implement")
        shutil.copytree(installed("installed-retired", "implement"), target)
        link = os.path.join(claude, "skills", "implement")
        os.symlink(target, link)
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        self.assertTrue(os.path.islink(link), out)
        self.assertEqual(os.readlink(link), target)
        self.assertEqual(os.listdir(target), ["SKILL.md"])
        self.assertEqual(read(target, "SKILL.md"), read(installed("installed-retired", "implement", "SKILL.md")))
        self.assertIn("skipped implement: not installed by this repo", out)


class NewSkills(unittest.TestCase):

    def test_new_skills_installed(self):
        """
        Scenario: FLOW-02.S1 new skills installed
          Given an empty temporary Claude config directory
          When install.sh runs with that directory
          Then skills/grilling/SKILL.md and skills/setup-spec-driven/SKILL.md exist in it
        """
        tmp, claude = sandbox(self)
        self.assertEqual(os.listdir(claude), ["skills"])
        self.assertEqual(os.listdir(os.path.join(claude, "skills")), [])
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        for name in ("grilling", "setup-spec-driven"):
            self.assertTrue(os.path.isfile(os.path.join(claude, "skills", name, "SKILL.md")), out)


class ReviewerTools(unittest.TestCase):

    def test_rendered_claude_code_reviewers_are_tool_limited(self):
        """
        Scenario: TOOLS-01.S1 rendered Claude Code reviewers are tool-limited
          Given a fresh CLAUDE_CONFIG_DIR
          When install.sh runs
          Then the frontmatter of agents/spec-reviewer.md and agents/change-reviewer.md under that directory excludes Edit, NotebookEdit and the sub-agent tool
          And it names none of Read, Grep, Glob, Bash or Write as disallowed
        """
        tmp, claude = sandbox(self)
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        for name in ("spec-reviewer", "change-reviewer"):
            lines = frontmatter(claude, "agents", f"{name}.md")
            disallowed = [line.split(":", 1)[1] for line in lines if line.startswith("disallowedTools:")]
            self.assertEqual(len(disallowed), 1, lines)
            tools = [tool.strip() for tool in disallowed[0].split(",")]
            self.assertEqual(tools, ["Edit", "NotebookEdit", "Agent"], name)

    def test_opencode_reviewers_cannot_start_sub_agents(self):
        """
        Scenario: TOOLS-02.S1 opencode reviewers cannot start sub-agents
          Given an existing OPENCODE_CONFIG_DIR
          When install.sh runs
          Then the rendered opencode spec-reviewer and change-reviewer agent files each hold a permissions rule that denies the subagent action
          And neither holds a rule that denies the edit action
        """
        tmp, claude = sandbox(self)
        os.makedirs(os.path.join(tmp, "opencode"))
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        for name in ("spec-reviewer", "change-reviewer"):
            rules = permission_rules(frontmatter(tmp, "opencode", "agents", f"{name}.md"))
            self.assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules, name)
            self.assertNotIn("edit", [rule.get("action") for rule in rules if rule.get("effect") == "deny"], name)


class VerifierAgent(unittest.TestCase):

    def test_the_verifier_is_rendered_for_both_harnesses(self):
        """
        Scenario: AGENT-01.S1 the Verifier is rendered for both harnesses
          Given an empty Claude config folder and an existing OPENCODE_CONFIG_DIR
          When install.sh runs
          Then agents/verifier.md exists in both config folders
          And the Claude Code file's disallowedTools line holds Edit, NotebookEdit and Agent
          And the opencode file holds the permissions rule that denies subagent
        """
        tmp, claude = sandbox(self)
        os.makedirs(os.path.join(tmp, "opencode"))
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        self.assertTrue(os.path.isfile(os.path.join(claude, "agents", "verifier.md")), out)
        self.assertTrue(os.path.isfile(os.path.join(tmp, "opencode", "agents", "verifier.md")), out)
        disallowed = [line.split(":", 1)[1] for line in frontmatter(claude, "agents", "verifier.md")
                      if line.startswith("disallowedTools:")]
        self.assertEqual(len(disallowed), 1)
        self.assertEqual([tool.strip() for tool in disallowed[0].split(",")], ["Edit", "NotebookEdit", "Agent"])
        rules = permission_rules(frontmatter(tmp, "opencode", "agents", "verifier.md"))
        self.assertIn({"action": "subagent", "resource": "*", "effect": "deny"}, rules)


class OmpAgents(unittest.TestCase):

    def test_omp_gets_the_three_agents(self):
        """
        Scenario: AGENT-01.S2 omp gets the three agents
          Given an empty Claude config folder and an existing omp agent folder named by PI_CODING_AGENT_DIR
          When install.sh runs
          Then agents/spec-reviewer.md, agents/change-reviewer.md and agents/verifier.md exist in the omp agent folder
          And each starts with a header that holds name, description and a tools list with no editing tool, and no spawns line
        """
        tmp, claude = sandbox(self)
        os.makedirs(os.path.join(tmp, "omp"))
        code, out = install(tmp, claude)
        self.assertEqual(code, 0, out)
        for name in ("spec-reviewer", "change-reviewer", "verifier"):
            self.assertTrue(read(tmp, "omp", "agents", f"{name}.md").startswith(b"---\n"), name)
            lines = frontmatter(tmp, "omp", "agents", f"{name}.md")
            keys = [line.split(":", 1)[0] for line in lines]
            self.assertEqual(keys, ["name", "description", "tools"], name)
            self.assertEqual(lines[0].split(":", 1)[1].strip().strip('"'), name)
            self.assertTrue(lines[1].split(":", 1)[1].strip(), name)
            tools = [tool.strip() for tool in lines[2].split(":", 1)[1].split(",")]
            self.assertTrue({"read", "bash", "write"} <= set(tools), tools)
            self.assertFalse({"edit", "ast_edit", "task"} & set(tools), tools)


if __name__ == "__main__":
    unittest.main()
