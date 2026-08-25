import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "aip.py"
spec = importlib.util.spec_from_file_location("aip", MODULE_PATH)
aip = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(aip)


class ProtocolTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(aip.slugify("SOC Integration / Employees"), "soc-integration-employees")

    def test_security_sensitive_bugfix_rejected(self):
        with self.assertRaises(SystemExit):
            aip.blank_state("BUG-001", "auth bug", "BUGFIX", 2, True, "high")

    def test_feature_requires_definition_and_plan_gates(self):
        state = aip.blank_state("FEAT-001", "x", "FEATURE", 4, False, "medium")
        errors = aip.required_gate_errors(state, "implementation")
        self.assertEqual(len(errors), 2)
        state["gates"]["definition"]["status"] = "approved"
        state["gates"]["plan"]["status"] = "approved"
        self.assertEqual(aip.required_gate_errors(state, "implementation"), [])

    def test_security_gate_required_only_for_pr(self):
        state = aip.blank_state("FEAT-001", "auth", "FEATURE", 5, True, "high")
        state["gates"]["definition"]["status"] = "approved"
        state["gates"]["plan"]["status"] = "approved"
        self.assertEqual(aip.required_gate_errors(state, "implementation"), [])
        self.assertIn("Human security gate is not approved", aip.required_gate_errors(state, "pr"))

    def test_scope_matching(self):
        self.assertTrue(aip.matches_scope("src/Auth/Login.cs", ["src/Auth/**"]))
        self.assertTrue(aip.matches_scope("src/Auth/Login.cs", ["src/Auth"]))
        self.assertFalse(aip.matches_scope("src/Billing/Pay.cs", ["src/Auth/**"]))

    def test_secret_patterns(self):
        content = "key=" + "AKIA" + "ABCDEFGHIJKLMNOP"
        self.assertTrue(any(regex.search(content) for _, regex in aip.SECRET_PATTERNS))

    def test_completion_accepts_not_required(self):
        state = aip.blank_state("TASK-001", "label", "TASK", 1, False, "low")
        for key in ("implementation", "testing", "code_review"):
            state["status"][key] = "completed"
        state["status"]["verification"] = "not_required"
        state["status"]["retrospective"] = "not_required"
        self.assertEqual(aip.completion_errors(state), [])

    def test_definition_gate_preconditions_are_represented(self):
        state = aip.blank_state("FEAT-001", "x", "FEATURE", 4, False, "medium")
        self.assertEqual(state["status"]["specification"], "pending")
        self.assertEqual(state["status"]["artifact_review"], "pending")

    def test_project_requires_threat_model(self):
        state = aip.blank_state("PROJ-000", "x", "PROJECT", 8, True, "high")
        self.assertTrue(state["security"]["threat_model_required"])
        self.assertEqual(state["status"]["threat_model"], "pending")


class PluginGovernanceTests(unittest.TestCase):
    def test_production_change_requires_security_and_production_gate(self):
        state = aip.blank_state("FEAT-010", "deploy", "FEATURE", 5, False, "medium", production_change=True)
        self.assertTrue(state["security"]["security_sensitive"])
        self.assertTrue(state["effects"]["production_change"])
        self.assertEqual(state["gates"]["production"]["status"], "pending")
        self.assertEqual(state["status"]["production_plan"], "pending")

    def test_destructive_bugfix_rejected(self):
        with self.assertRaises(SystemExit):
            aip.blank_state("BUG-010", "drop thing", "BUGFIX", 2, False, "high", destructive=True)

    def test_external_action_errors_require_matching_production_action(self):
        state = aip.blank_state("FEAT-011", "deploy", "FEATURE", 5, False, "high", production_change=True)
        errors = aip.external_action_errors(state)
        self.assertIn("effects.production_change=true but no PRODUCTION_CHANGE action is allowed", errors)
        state["external_actions"]["allowed"].append({
            "plugin": "Cloudflare",
            "action": "deploy",
            "effect": "PRODUCTION_CHANGE",
            "target": "production",
            "purpose": "Deploy approved release",
        })
        self.assertEqual(aip.external_action_errors(state), [])

    def test_production_gate_required_only_at_production_stage(self):
        state = aip.blank_state("FEAT-012", "deploy", "FEATURE", 5, False, "high", production_change=True)
        state["gates"]["definition"]["status"] = "approved"
        state["gates"]["plan"]["status"] = "approved"
        state["gates"]["security"]["status"] = "approved"
        self.assertNotIn("Human production gate is not approved", aip.required_gate_errors(state, "pr"))
        self.assertIn("Human production gate is not approved", aip.required_gate_errors(state, "production"))

    def test_read_evidence_does_not_need_external_allowlist(self):
        state = aip.blank_state("FEAT-013", "read docs", "FEATURE", 4, False, "low")
        self.assertEqual(state["external_actions"]["allowed"], [])

    def test_schema_v3_contains_external_governance(self):
        state = aip.blank_state("FEAT-014", "x", "FEATURE", 4, False, "low")
        self.assertEqual(state["schema_version"], 3)
        self.assertIn("effects", state)
        self.assertIn("external_actions", state)
        self.assertIn("production", state["gates"])

class GovernanceMutationTests(unittest.TestCase):
    def setUp(self):
        self._tasks_dir = aip.TASKS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        aip.TASKS_DIR = Path(self.tmp.name)

    def tearDown(self):
        aip.TASKS_DIR = self._tasks_dir
        self.tmp.cleanup()

    def _write_task(self, state):
        d = aip.TASKS_DIR / f"{state['id']}-test"
        d.mkdir()
        aip.save_json(d / "state.json", state)
        return d

    def test_new_production_boundary_invalidates_prior_definition_gate(self):
        state = aip.blank_state("FEAT-020", "feature", "FEATURE", 4, False, "medium")
        state["gates"]["definition"]["status"] = "approved"
        state["status"]["threat_model"] = "not_required"
        state["status"]["security_review"] = "not_required"
        directory = self._write_task(state)
        args = type("Args", (), {
            "task": "FEAT-020", "plugin": "Cloudflare", "action": "deploy",
            "effect": "PRODUCTION_CHANGE", "target": "production", "purpose": "Deploy"
        })()
        aip.cmd_allow_action(args)
        updated = aip.load_json(directory / "state.json")
        self.assertEqual(updated["gates"]["definition"]["status"], "pending")
        self.assertEqual(updated["status"]["threat_model"], "pending")
        self.assertTrue((directory / "production-plan.md").exists())
        self.assertTrue((directory / "threat-model.md").exists())

    def test_repo_scope_frozen_after_plan_gate(self):
        state = aip.blank_state("FEAT-021", "feature", "FEATURE", 4, False, "low")
        state["gates"]["plan"]["status"] = "approved"
        self._write_task(state)
        args = type("Args", (), {"task": "FEAT-021", "add": ["src/**"]})()
        with self.assertRaises(SystemExit):
            aip.cmd_scope(args)


class CrossAIHandoffTests(unittest.TestCase):
    def setUp(self):
        self._tasks_dir = aip.TASKS_DIR
        self.tmp = tempfile.TemporaryDirectory()
        aip.TASKS_DIR = Path(self.tmp.name)

    def tearDown(self):
        aip.TASKS_DIR = self._tasks_dir
        self.tmp.cleanup()

    def _write_task(self, state):
        d = aip.TASKS_DIR / f"{state['id']}-test"
        d.mkdir()
        aip.save_json(d / "state.json", state)
        (d / "checkpoints").mkdir()
        (d / "session-handoff.md").write_text("# Session Handoff\n", encoding="utf-8")
        return d

    def test_schema_v3_contains_continuity_without_changing_gates(self):
        state = aip.blank_state("FEAT-030", "handoff", "FEATURE", 4, False, "low")
        self.assertEqual(state["schema_version"], 3)
        self.assertIn("continuity", state)
        self.assertIsNone(state["continuity"]["last_checkpoint"])
        self.assertEqual(state["gates"]["definition"]["status"], "pending")

    def test_create_task_files_creates_handoff_and_checkpoints(self):
        state = aip.blank_state("FEAT-031", "handoff", "FEATURE", 4, False, "low")
        directory = aip.TASKS_DIR / "FEAT-031-handoff"
        aip.create_task_files(directory, state)
        self.assertTrue((directory / "session-handoff.md").exists())
        self.assertTrue((directory / "checkpoints").is_dir())

    def test_checkpoint_preserves_gate_and_scope(self):
        state = aip.blank_state("FEAT-032", "handoff", "FEATURE", 4, False, "low")
        state["gates"]["definition"]["status"] = "approved"
        state["gates"]["plan"]["status"] = "approved"
        state["repo_write_scope"] = ["src/**"]
        directory = self._write_task(state)
        before = json.loads(json.dumps(state))

        snapshot = {
            "branch": "feat/x", "head": "abc123", "working_tree": "dirty",
            "changed_files": ["src/a.py"], "untracked_files": [],
        }
        path = aip.create_checkpoint(directory, state, agent="Codex", current_unit="Task 3", next_action="Continue tests", verification=["12 tests passed"], git_snapshot=snapshot)
        updated = aip.load_json(directory / "state.json")

        self.assertTrue(path.exists())
        self.assertEqual(updated["gates"], before["gates"])
        self.assertEqual(updated["repo_write_scope"], before["repo_write_scope"])
        self.assertEqual(updated["continuity"]["last_checkpoint"], path.name)
        self.assertEqual(updated["continuity"]["current_unit"], "Task 3")

    def test_resume_detects_uncheckpointed_changes(self):
        state = aip.blank_state("FEAT-033", "handoff", "FEATURE", 4, False, "low")
        directory = self._write_task(state)
        checkpoint_snapshot = {
            "branch": "feat/x", "head": "abc123", "working_tree": "dirty",
            "changed_files": ["src/a.py"], "untracked_files": [],
        }
        aip.create_checkpoint(directory, state, agent="Codex", current_unit="Task 3", next_action="Continue", verification=[], git_snapshot=checkpoint_snapshot)
        current = {
            "branch": "feat/x", "head": "abc123", "working_tree": "dirty",
            "changed_files": ["src/a.py", "src/b.py"], "untracked_files": [],
        }
        report = aip.build_resume_report(directory, aip.load_json(directory / "state.json"), current, available_capabilities=[])
        self.assertIn("src/b.py", report["uncheckpointed_changes"])
        self.assertEqual(report["next_action"], "Continue")


    def test_resume_detects_same_file_change_via_fingerprint(self):
        state = aip.blank_state("FEAT-035", "same file", "FEATURE", 4, False, "low")
        directory = self._write_task(state)
        checkpoint_snapshot = {
            "branch": "feat/x", "head": "abc123", "working_tree": "dirty",
            "changed_files": ["src/a.py"], "untracked_files": [],
            "working_tree_fingerprint": "old",
        }
        aip.create_checkpoint(directory, state, agent="Codex", current_unit="Task 3", next_action="Continue", verification=[], git_snapshot=checkpoint_snapshot)
        current = {
            "branch": "feat/x", "head": "abc123", "working_tree": "dirty",
            "changed_files": ["src/a.py"], "untracked_files": [],
            "working_tree_fingerprint": "new",
        }
        report = aip.build_resume_report(directory, aip.load_json(directory / "state.json"), current, available_capabilities=None)
        self.assertEqual(report["uncheckpointed_changes"], [])
        self.assertTrue(report["working_tree_changed_since_checkpoint"])

    def test_resume_reports_missing_required_capabilities_without_mutating_state(self):
        state = aip.blank_state("FEAT-034", "deploy", "FEATURE", 5, False, "high", production_change=True)
        state["external_actions"]["allowed"].append({
            "plugin": "Cloudflare", "action": "deploy", "effect": "PRODUCTION_CHANGE",
            "target": "production", "purpose": "Deploy approved release",
        })
        directory = self._write_task(state)
        before = json.loads(json.dumps(state))
        current = {"branch": "feat/x", "head": "abc123", "working_tree": "clean", "changed_files": [], "untracked_files": []}
        report = aip.build_resume_report(directory, state, current, available_capabilities=["GitHub"])
        self.assertIn("Cloudflare", report["missing_capabilities"])
        self.assertEqual(aip.load_json(directory / "state.json"), before)


if __name__ == "__main__":
    unittest.main()
