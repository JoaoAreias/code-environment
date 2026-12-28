"""Scenario tests for prep_review.py spec. Fixtures: cases under tests/fixtures/ laid over tests/fixtures/base/."""

import hashlib
import os
import shutil
import subprocess
import unittest

import fixtures

READY = ("base", "design")  # a native feature `demo` with spec.md, design.md and tasks.md


def prep(repo, target):
    return fixtures.run_script(repo, "prep_review.py", "spec", target)


def edit(repo, *paths):
    """Leave an uncommitted edit in each tracked path."""
    for path in paths:
        with open(os.path.join(repo, path), "a", encoding="utf-8") as f:
            f.write("\nA line added after the last commit.\n")


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True).stdout


def commit_case(repo, case):
    """Lay a fixture case over `repo` and commit it, the way build_repo lays out the first commit."""
    shutil.copytree(os.path.join(fixtures.FIXTURES_DIR, case), repo, dirs_exist_ok=True, copy_function=fixtures._copy_sample)
    git(repo, "rm", "-r", "-q", "--cached", ".")  # copy2 keeps mtimes, so re-hash every file instead of trusting the stat cache
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false",
        "commit", "-q", "--no-verify", "-m", "test: fixture " + case)


def head_paths(repo):
    return git(repo, "show", "--name-only", "--format=", "HEAD").split()


def read(root, path):
    with open(os.path.join(root, path), "rb") as f:
        return f.read()


class Snapshot(unittest.TestCase):

    def test_snapshot_includes_records_and_glossary(self):
        """
        Scenario: REV-01.S1 snapshot includes records and glossary
          Given a fixture repository with a committed spec and tasks for feature demo
          And uncommitted edits to .specs/decisions/demo.md, .specs/decisions/summary.md and CONTEXT.md
          When prep_review.py spec demo runs
          Then it exits 0
          And the HEAD commit contains those three paths
        """
        repo = fixtures.build_repo(self, *READY, "records")
        edited = [".specs/decisions/demo.md", ".specs/decisions/summary.md", "CONTEXT.md"]
        edit(repo, *edited)
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(head_paths(repo)), sorted(edited))

    def test_snapshot_includes_per_context_glossaries(self):
        """
        Scenario: REV-01.S2 snapshot includes per-context glossaries
          Given a fixture repository with a committed spec and tasks for feature demo
          And uncommitted edits to CONTEXT-MAP.md and src/billing/CONTEXT.md
          When prep_review.py spec demo runs
          Then it exits 0
          And the HEAD commit contains CONTEXT-MAP.md and src/billing/CONTEXT.md
        """
        repo = fixtures.build_repo(self, *READY, "context-map")
        edited = ["CONTEXT-MAP.md", "src/billing/CONTEXT.md"]
        edit(repo, *edited)
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(head_paths(repo)), sorted(edited))


class DecisionSources(unittest.TestCase):

    def test_review_context_lists_the_record(self):
        """
        Scenario: REV-02.S1 review context lists the record
          Given summary.md has a row for demo.md with Specs "demo"
          And the demo spec has a Grilling Record line and the feature folder has no context.md
          When prep_review.py spec demo runs
          Then its output lists .specs/decisions/demo.md
          And its output does not mention context.md
        """
        repo = fixtures.build_repo(self, *READY, "records")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Grilling Records: `\.specs/decisions/demo\.md`$")
        self.assertNotIn("context.md", out)

    def test_legacy_feature_keeps_its_context(self):
        """
        Scenario: REV-02.S2 legacy feature keeps its context
          Given a feature old-demo whose spec has no Grilling Record line and whose folder has a committed context.md
          When prep_review.py spec old-demo runs
          Then its output lists .specs/features/old-demo/context.md as a legacy decision source
        """
        repo = fixtures.build_repo(self, "feature-old-demo")
        code, out = prep(repo, "old-demo")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Legacy decision source: `\.specs/features/old-demo/context\.md`$")

    def test_native_feature_keeps_its_context(self):
        """
        Scenario: REV-02.S3 native feature keeps its context
          Given a feature re-demo whose spec has a Grilling Record line and whose folder has a committed context.md
          When prep_review.py spec re-demo runs
          Then its output lists .specs/features/re-demo/context.md as a legacy decision source
        """
        repo = fixtures.build_repo(self, "feature-re-demo")
        code, out = prep(repo, "re-demo")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Legacy decision source: `\.specs/features/re-demo/context\.md`$")


class MandatoryPlanFiles(unittest.TestCase):

    def test_small_spec_without_tasks(self):
        """
        Scenario: TKT-01.S1 small spec without tasks
          Given a fixture repository with a Small-scope spec for feature demo and no tasks.md
          When prep_review.py spec demo runs
          Then it exits 1
          And its output starts with "STOP" and names tasks.md
        """
        repo = fixtures.build_repo(self, "spec-small-none")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"\ASTOP: .*tasks\.md")

    def test_medium_spec_without_design(self):
        """
        Scenario: TKT-02.S1 medium spec without design
          Given a fixture repository with a Medium-scope spec and a tasks.md for feature demo and no design.md
          When prep_review.py spec demo runs
          Then it exits 1
          And its output starts with "STOP" and names design.md
        """
        repo = fixtures.build_repo(self, "base", "spec-medium")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"\ASTOP: .*design\.md")

    def test_small_spec_needs_no_design(self):
        """
        Scenario: TKT-02.S2 small spec needs no design
          Given a fixture repository with a Small-scope spec and a tasks.md for feature demo and no design.md
          When prep_review.py spec demo runs
          Then its output does not name design.md in a STOP message
        """
        repo = fixtures.build_repo(self, "base", "spec-small-none")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        self.assertNotRegex(out, r"(?m)^STOP")
        self.assertIn("## Review context (Spec Review)", out)

    def test_a_full_plan_without_a_design_is_stopped(self):
        """
        Scenario: SCOPE-01.S2 a Full plan without a design is stopped before review
          Given a fixture repository with a Full-scope spec and a tasks.md for feature demo and no design.md
          When prep_review.py spec demo runs
          Then it stops and its message names design.md
        """
        repo = fixtures.build_repo(self, "base", "spec-full-new")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"\ASTOP: .*design\.md")


class ForeignPlans(unittest.TestCase):

    def test_review_a_teammates_plan(self):
        """
        Scenario: PLAN-04.S1 review a teammate's plan
          Given a fixture repository with a committed docs/rfcs/042-billing.md and no .specs/features/ folder for it
          When prep_review.py spec docs/rfcs/042-billing.md runs
          Then it exits 0
          And its output says the structural validators were skipped because the plan is foreign
          And its output names the report path .specs/reviews/docs-rfcs-042-billing/spec-review-1.md
          And docs/rfcs/042-billing.md is unchanged
        """
        plan = "docs/rfcs/042-billing.md"
        repo = fixtures.build_repo(self, "foreign-rfc")
        code, out = prep(repo, plan)
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^Skipped: the plan is foreign\b.*`validate_spec\.py` and `validate_tasks\.py`")
        self.assertNotRegex(out, r"validate_\w+\.py` exit")
        self.assertIn("write the report to `.specs/reviews/docs-rfcs-042-billing/spec-review-1.md`", out)
        self.assertEqual(read(repo, plan), read(os.path.join(fixtures.FIXTURES_DIR, "foreign-rfc"), plan))
        self.assertEqual(git(repo, "status", "--porcelain", "--", plan), "")
        self.assertEqual(git(repo, "log", "--format=%s", "--", plan).splitlines(), ["test: fixture foreign-rfc"])

    def test_same_named_plans_keep_separate_histories(self):
        """
        Scenario: PLAN-04.S2 same-named plans keep separate histories
          Given a fixture repository with committed .kiro/specs/payments/design.md and .kiro/specs/orders/design.md
          And .specs/reviews/kiro-specs-payments-design/spec-review-1.md already exists
          When prep_review.py spec .kiro/specs/orders/design.md runs
          Then its output names the report path .specs/reviews/kiro-specs-orders-design/spec-review-1.md
          And its output says there is no previous run
        """
        repo = fixtures.build_repo(self, "foreign-kiro", "foreign-kiro-reviewed")
        code, out = prep(repo, ".kiro/specs/orders/design.md")
        self.assertEqual(code, 0, out)
        self.assertIn("write the report to `.specs/reviews/kiro-specs-orders-design/spec-review-1.md`", out)
        self.assertRegex(out, r"(?m)^- Previous run: none$")

    def test_a_folder_is_one_plan(self):
        """
        Scenario: PLAN-04.S3 a folder is one plan
          Given a fixture repository with committed .kiro/specs/payments/requirements.md, design.md and tasks.md
          When prep_review.py spec .kiro/specs/payments/ runs
          Then it exits 0
          And its output lists all three files as the plan files
          And its output names the report path .specs/reviews/kiro-specs-payments/spec-review-1.md
        """
        repo = fixtures.build_repo(self, "foreign-kiro")
        code, out = prep(repo, ".kiro/specs/payments/")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Plan files: `\.kiro/specs/payments/design\.md`, "
                              r"`\.kiro/specs/payments/requirements\.md`, `\.kiro/specs/payments/tasks\.md`$")
        self.assertIn("write the report to `.specs/reviews/kiro-specs-payments/spec-review-1.md`", out)


    def test_colliding_slugs_keep_separate_histories(self):
        """
        Scenario: PLAN-04.S4 two plans whose slugs collide keep separate histories
          Given a fixture repository with committed docs/042_billing.md and docs/042-billing.md
          And .specs/reviews/docs-042-billing/ already holds a spec-review-1.md made for docs/042_billing.md
          When prep_review.py spec docs/042-billing.md runs
          Then its output names a report path under .specs/reviews/docs-042-billing-<hash>/ whose hash comes from the path docs/042-billing.md
          And its output says there is no previous run
        """
        repo = fixtures.build_repo(self, "foreign-slug-collide")
        code, out = prep(repo, "docs/042-billing.md")
        self.assertEqual(code, 0, out)
        digest = hashlib.sha1(b"docs/042-billing.md").hexdigest()[:8]
        self.assertIn(f"write the report to `.specs/reviews/docs-042-billing-{digest}/spec-review-1.md`", out)
        self.assertRegex(out, r"(?m)^- Previous run: none$")
        self.assertEqual(read(repo, f".specs/reviews/docs-042-billing-{digest}/source.txt"), b"docs/042-billing.md\n")
        self.assertEqual(read(repo, ".specs/reviews/docs-042-billing/source.txt"), b"docs/042_billing.md\n")


class FeaturePaths(unittest.TestCase):

    def test_a_path_into_a_feature_folder_names_the_feature(self):
        """
        Scenario: PLAN-06.S1 a path into a feature folder names the feature
          Given a fixture repository with a native feature demo
          When prep_review.py spec .specs/features/demo/spec.md runs
          Then it exits 0
          And its output names the feature demo and the report path .specs/features/demo/spec-review-1.md
        """
        repo = fixtures.build_repo(self, *READY)
        code, out = prep(repo, ".specs/features/demo/spec.md")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Feature: `demo` ")
        self.assertIn("write the report to `.specs/features/demo/spec-review-1.md`", out)

class StandardSources(unittest.TestCase):

    def test_kiro_steering_and_openspec_config_are_standards(self):
        """
        Scenario: INTEROP-01.S1 Kiro steering and OpenSpec config are standards
          Given a repository with .kiro/steering/product.md, .kiro/steering/tech.md and openspec/config.yaml
          When prep_review.py prepares a Spec Review of a native feature
          Then the Review context lists all three files as Repo Standard sources
        """
        repo = fixtures.build_repo(self, *READY, "standards-kiro-openspec")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Repo Standard sources: `\.kiro/steering/product\.md`, `\.kiro/steering/tech\.md`, `openspec/config\.yaml`$")


class OpenSpecBaselines(unittest.TestCase):

    def test_baselines_listed_for_an_openspec_change(self):
        """
        Scenario: INTEROP-02.S1 baselines listed for an OpenSpec change
          Given openspec/changes/add-2fa/specs/auth/spec.md and openspec/specs/auth/spec.md
          When prep_review.py prepares a Spec Review of openspec/changes/add-2fa/
          Then the Review context lists openspec/specs/auth/spec.md as the current spec for auth
        """
        repo = fixtures.build_repo(self, "openspec-change")
        code, out = prep(repo, "openspec/changes/add-2fa/")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Current spec for `auth`: `openspec/specs/auth/spec\.md`$")

    def test_new_capability_has_no_baseline(self):
        """
        Scenario: INTEROP-02.S2 new capability has no baseline
          Given openspec/changes/add-2fa/specs/otp/spec.md and no openspec/specs/otp/
          When prep_review.py prepares a Spec Review of openspec/changes/add-2fa/
          Then the Review context names otp as a new capability with no current spec
        """
        repo = fixtures.build_repo(self, "openspec-change")
        code, out = prep(repo, "openspec/changes/add-2fa/")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- New capability `otp`: no current spec$")


class VerifierContext(unittest.TestCase):

    def test_the_verifiers_context_comes_from_the_script(self):
        """
        Scenario: AGENT-02.S1 the Verifier's context comes from the script
          Given a fixture repository with a feature demo whose Tasks are all committed
          When the verification-context command runs for demo
          Then the output names demo's spec.md and tasks.md and its Grilling Record
          And it names the commit the Change is diffed against
          And it holds the line "Faults to inject: 3"
        """
        repo = fixtures.build_repo(self, *READY, "records")
        base = git(repo, "rev-parse", "HEAD").strip()
        code, out = fixtures.run_script(repo, "prep_review.py", "verify", "demo")
        self.assertEqual(code, 0, out)
        self.assertIn("`.specs/features/demo/spec.md`", out)
        self.assertIn("`.specs/features/demo/tasks.md`", out)
        self.assertRegex(out, r"(?m)^- Grilling Records: `\.specs/decisions/demo\.md`$")
        self.assertRegex(out, rf"(?m)^- Base: `{base[:12]}`")
        self.assertRegex(out, r"(?m)^Faults to inject: 3$")

    def test_a_critical_feature_gets_five_faults(self):
        """
        Scenario: AGENT-02.S2 a critical feature gets five faults
          Given a fixture repository with a feature demo whose Tasks are all committed
          When the verification-context command runs for demo with --critical
          Then the output holds the line "Faults to inject: 5"
        """
        repo = fixtures.build_repo(self, *READY, "records")
        code, out = fixtures.run_script(repo, "prep_review.py", "verify", "demo", "--critical")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^Faults to inject: 5$")
        self.assertNotRegex(out, r"(?m)^Faults to inject: 3$")

    def test_the_context_lists_the_verifiers_exact_commands(self):
        """
        Scenario: AGENT-02.S3 the context lists the Verifier's exact commands
          Given a fixture repository with a feature demo whose Tasks are all committed
          When the verification-context command runs for demo
          Then its Commands list holds the Scenario check for demo with --since and the diff base
          And it holds the Scenario check with --all
        """
        repo = fixtures.build_repo(self, *READY, "records")
        base = git(repo, "rev-parse", "HEAD")
        code, out = fixtures.run_script(repo, "prep_review.py", "verify", "demo", "--base", "HEAD")
        self.assertEqual(code, 0, out)
        commands = out.split("### Commands", 1)[1]
        self.assertRegex(commands, rf"(?m)^- `python3 \S+/validate_scenarios\.py demo --root \S+ --since {base[:12]}`$")
        self.assertRegex(commands, r"(?m)^- `python3 \S+/validate_scenarios\.py --all --root \S+`$")

    def test_the_context_says_a_round_is_a_re_verification(self):
        """
        Scenario: FAIL-03.S1 the context says a round is a re-verification
          Given a fixture repository with a feature demo that has a validation.md, and whose last Ticket K2 lists one Task T3 with the fields "Fixes: CR1-F1" and "Scenarios: DEMO-01.S1"
          When the verification-context command runs for demo
          Then its output holds a line that says the round is a re-verification of K2 and names the report .specs/features/demo/validation.md
          And it holds a line that names T3, CR1-F1 and DEMO-01.S1
          And its faults line says to plant no new fault
        """
        repo = fixtures.build_repo(self, "base", "tasks-fix-ticket")
        code, out = fixtures.run_script(repo, "prep_review.py", "verify", "demo")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        rounds = [line for line in lines if "re-verification" in line and "K2" in line]
        self.assertEqual(len(rounds), 1, out)
        self.assertIn("`.specs/features/demo/validation.md`", rounds[0])
        fixes = [line for line in lines if "T3" in line and "CR1-F1" in line and "DEMO-01.S1" in line]
        self.assertEqual(len(fixes), 1, out)
        faults = [line for line in lines if line.startswith("Faults to inject:")]
        self.assertEqual(len(faults), 1, out)
        self.assertIn("no new fault", faults[0])

    def test_the_base_falls_back_to_the_spec_reviews_commit(self):
        """
        Scenario: LOOP-02.S1 the base falls back to the Spec Review's commit
          Given a fixture repository with no main or master branch, whose feature demo has a committed spec-review-1.md and a later commit that changes code
          When the verification-context command runs for demo with no base
          Then its diff base is the last commit that changed spec-review-1.md
        """
        repo = fixtures.build_repo(self, "base")
        git(repo, "branch", "-m", "work")
        commit_case(repo, "review-decided")
        review = git(repo, "rev-parse", "HEAD").strip()
        commit_case(repo, "change-after-review")
        self.assertEqual(git(repo, "branch", "--list", "main", "master"), "")
        self.assertEqual(head_paths(repo), ["src/export.py"])
        code, out = fixtures.run_script(repo, "prep_review.py", "verify", "demo")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, rf"(?m)^- Base: `{review[:12]}` ")
        self.assertRegex(out, rf"(?m)^- Diff: `git diff {review[:12]}\.\.\.HEAD`$")


class OutsideEveryTask(unittest.TestCase):

    def test_files_outside_every_task_are_listed_for_the_reviewer(self):
        """
        Scenario: REV-02.S1 files outside every Task are listed for the reviewer
          Given a fixture repository where feature demo's Tasks name src/a.py, tests/test_a.py and the folder tests/fixtures/, and the commits since the base changed src/a.py, src/b.py, tests/fixtures/case/spec.md and .specs/features/demo/tasks.md
          When prep_review.py change demo runs
          Then the Review context names src/b.py as changed outside every Task
          And it names none of the other three files there
        """
        repo = fixtures.build_repo(self, "base", "change-outside-base")
        base = git(repo, "rev-parse", "HEAD").strip()
        commit_case(repo, "change-outside-edit")
        code, out = fixtures.run_script(repo, "prep_review.py", "change", "demo", "--base", base)
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- Changed outside every Task: `src/b\.py`$")


class WithoutSonar(unittest.TestCase):

    def test_the_context_says_the_sonar_evidence_is_missing(self):
        """
        Scenario: SONAR-02.S1 the context says the Sonar evidence is missing
          Given a fixture repository with a verified feature demo
          When prep_review.py change demo --no-sonar runs
          Then the Review context holds a line that says the SonarQube evidence is missing by the user's choice
        """
        repo = fixtures.build_repo(self, "base", "change-outside-base")
        base = git(repo, "rev-parse", "HEAD").strip()
        commit_case(repo, "change-outside-edit")
        code, out = fixtures.run_script(repo, "prep_review.py", "change", "demo", "--base", base, "--no-sonar")
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"(?m)^- SonarQube: the evidence is missing by the user's choice")


class BindingDecisions(unittest.TestCase):

    def test_the_reviewer_is_handed_the_binding_decisions(self):
        """
        Scenario: REV-03.S1 the reviewer is handed the binding Decisions
          Given a fixture repository with a feature demo whose plan touches src/, a file docs/adr/0001-postgres.md, an active Grilling Record that binds the project with Areas "src/" and holds D-rules.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
          When prep_review.py spec demo runs
          Then the Review context holds one line with D-rules.1 and its title
          And it does not hold D-other.1
          And it names docs/adr/ as a legacy decision source
        """
        repo = fixtures.build_repo(self, *READY, "review-decisions")
        code, out = prep(repo, "demo")
        self.assertEqual(code, 0, out)
        rules = [line for line in out.splitlines() if "D-rules.1" in line]
        self.assertEqual(len(rules), 1, out)
        self.assertIn("Money is stored as integer cents", rules[0])
        self.assertNotIn("D-other.1", out)
        self.assertRegex(out, r"(?m)^- Legacy decision source: `docs/adr/`$")

    def test_the_change_reviewer_is_handed_the_binding_decisions(self):
        """
        Scenario: REV-03.S2 the Change Reviewer is handed the binding Decisions
          Given a fixture repository where the commits since the base changed src/a.py and src/b.py of feature demo, with an active Grilling Record that binds the project with Areas "src/" and holds D-rules.1 titled "Money is stored as integer cents", and another active record with Areas "docs/" that holds D-other.1
          When prep_review.py change demo runs
          Then the Review context holds one line with D-rules.1 and its title
          And it does not hold D-other.1
        """
        repo = fixtures.build_repo(self, "base", "change-outside-base", "review-decisions")
        base = git(repo, "rev-parse", "HEAD").strip()
        commit_case(repo, "change-outside-edit")
        code, out = fixtures.run_script(repo, "prep_review.py", "change", "demo", "--base", base)
        self.assertEqual(code, 0, out)
        rules = [line for line in out.splitlines() if "D-rules.1" in line]
        self.assertEqual(len(rules), 1, out)
        self.assertIn("Money is stored as integer cents", rules[0])
        self.assertNotIn("D-other.1", out)

    def test_the_review_of_a_teammates_plan_is_handed_the_binding_decisions(self):
        """
        Scenario: REV-03.S3 the review of a teammate's plan is handed the binding Decisions
          Given a fixture repository with a committed docs/rfcs/042-billing.md, an active Grilling Record that binds the project with Areas "docs/" and holds D-other.1 titled "Docs use short sentences", and another active record with Areas "src/" that holds D-rules.1
          When prep_review.py spec docs/rfcs/042-billing.md runs
          Then the Review context holds one line with D-other.1 and its title
          And it does not hold D-rules.1
        """
        repo = fixtures.build_repo(self, "foreign-rfc", "review-decisions")
        code, out = prep(repo, "docs/rfcs/042-billing.md")
        self.assertEqual(code, 0, out)
        other = [line for line in out.splitlines() if "D-other.1" in line]
        self.assertEqual(len(other), 1, out)
        self.assertIn("Docs use short sentences", other[0])
        self.assertNotIn("D-rules.1", out)


if __name__ == "__main__":
    unittest.main()
