#!/usr/bin/env python3
"""Tests for scripts/install.py (host installers)."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def load_module():
    spec = importlib.util.spec_from_file_location("understands_install", SCRIPTS / "install.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / "home"
        self.project = Path(self.tmp.name) / "project"
        self.home.mkdir()
        self.project.mkdir()
        self.env = mock.patch.dict(os.environ, {"USERPROFILE": str(self.home), "HOME": str(self.home)}, clear=False)
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_opencode_user_install_and_idempotent_pointer(self):
        res = self.mod.install(host="opencode", scope="user")
        skill = self.home / ".config" / "opencode" / "skills" / "understands"
        self.assertTrue((skill / "SKILL.md").exists())
        self.assertTrue((skill / "scripts" / "install.py").exists())
        self.assertEqual(len(res["commands"]), 3)
        for name in ("understands.md", "tellme.md", "tools.md"):
            self.assertTrue((self.home / ".config" / "opencode" / "command" / name).exists())
        pointer = self.home / ".config" / "opencode" / "AGENTS.md"
        self.assertTrue(pointer.exists())
        self.assertIn("triage.py", pointer.read_text(encoding="utf-8"))
        self.assertTrue(res["pointer_changed"])

        res2 = self.mod.install(host="opencode", scope="user")
        self.assertFalse(res2["pointer_changed"])
        self.assertEqual(pointer.read_text(encoding="utf-8").count("Before non-trivial tasks"), 1)

    def test_antigravity_installs_skill_companions_and_global_rule(self):
        res = self.mod.install(host="antigravity", scope="user")
        skills = self.home / ".agents" / "skills"
        self.assertTrue((skills / "understands" / "SKILL.md").exists())
        self.assertTrue((skills / "tellme" / "SKILL.md").exists())
        self.assertTrue((skills / "tools" / "SKILL.md").exists())
        tellme = (skills / "tellme" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("reference/tellme.md", tellme)
        self.assertIn("name: tellme", tellme)
        self.assertTrue((skills / "tools" / "SKILL.md").exists())
        self.assertEqual(len(res["companions"]), 2)
        rule = self.home / ".gemini" / "config" / "AGENTS.md"
        self.assertTrue(rule.exists())
        self.assertIn("triage.py", rule.read_text(encoding="utf-8"))

    def test_generic_project_scope_uses_agents_skills_and_agents_md(self):
        res = self.mod.install(host="generic", scope="project", project=self.project)
        self.assertTrue((self.project / ".agents" / "skills" / "understands" / "SKILL.md").exists())
        self.assertTrue((self.project / "AGENTS.md").exists())
        self.assertIn("triage.py", (self.project / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(res["commands"], [])

    def test_claude_project_scope_installs_commands_and_claude_md(self):
        self.mod.install(host="claude", scope="project", project=self.project)
        self.assertTrue((self.project / ".claude" / "skills" / "understands" / "SKILL.md").exists())
        self.assertTrue((self.project / ".claude" / "commands" / "understands.md").exists())
        self.assertTrue((self.project / ".claude" / "commands" / "tellme.md").exists())
        self.assertTrue((self.project / "CLAUDE.md").exists())

    def test_cursor_project_scope_installs_rule_and_skill(self):
        res = self.mod.install(host="cursor", scope="project", project=self.project)
        self.assertTrue((self.project / ".cursor" / "skills" / "understands" / "SKILL.md").exists())
        self.assertTrue((self.project / ".cursor" / "rules" / "understands.mdc").exists())
        self.assertIn("cursor_rule", res)

    def test_commandcode_installs_skill_commands_companions_and_pointer(self):
        self.mod.install(host="commandcode", scope="user")
        skill = self.home / ".commandcode" / "skills" / "understands"
        self.assertTrue((skill / "SKILL.md").exists())
        for name in ("understands", "tellme", "tools"):
            cmd = self.home / ".commandcode" / "commands" / f"{name}.md"
            self.assertTrue(cmd.exists())
        self.assertIn("$ARGUMENTS", (self.home / ".commandcode" / "commands" / "tellme.md").read_text(encoding="utf-8"))
        self.assertTrue((self.home / ".commandcode" / "skills" / "tellme" / "SKILL.md").exists())
        self.assertTrue((self.home / ".commandcode" / "skills" / "tools" / "SKILL.md").exists())
        pointer = self.home / ".commandcode" / "AGENTS.md"
        self.assertIn("triage.py", pointer.read_text(encoding="utf-8"))
        self.assertIn("/skill:tellme", pointer.read_text(encoding="utf-8"))

    def test_codex_installs_skills_and_companion_skills(self):
        self.mod.install(host="codex", scope="user")
        skills = self.home / ".agents" / "skills"
        self.assertTrue((skills / "understands" / "SKILL.md").exists())
        self.assertTrue((skills / "tellme" / "SKILL.md").exists())
        self.assertTrue((skills / "tools" / "SKILL.md").exists())
        pointer = self.home / ".codex" / "AGENTS.md"
        self.assertIn("$understands", pointer.read_text(encoding="utf-8"))
        self.assertIn("$tools", pointer.read_text(encoding="utf-8"))

    def test_gemini_installs_toml_commands_and_skills(self):
        res = self.mod.install(host="gemini", scope="user")
        skills = self.home / ".gemini" / "skills"
        self.assertTrue((skills / "understands" / "SKILL.md").exists())
        self.assertTrue((skills / "tellme" / "SKILL.md").exists())
        cmds = self.home / ".gemini" / "commands"
        self.assertTrue((cmds / "understands.toml").exists())
        tellme = (cmds / "tellme.toml").read_text(encoding="utf-8")
        self.assertIn("{{args}}", tellme)
        self.assertIn("prompt = '''", tellme)
        self.assertIn("description =", tellme)
        self.assertTrue((cmds / "tools.toml").exists())
        pointer = self.home / ".gemini" / "GEMINI.md"
        self.assertIn("/understands", pointer.read_text(encoding="utf-8"))
        self.assertEqual(len(res["commands"]), 3)

    def test_cursor_project_installs_plain_markdown_commands(self):
        self.mod.install(host="cursor", scope="project", project=self.project)
        self.assertTrue((self.project / ".cursor" / "skills" / "understands" / "SKILL.md").exists())
        self.assertTrue((self.project / ".cursor" / "skills" / "tellme" / "SKILL.md").exists())
        cmd = self.project / ".cursor" / "commands" / "tellme.md"
        self.assertTrue(cmd.exists())
        text = cmd.read_text(encoding="utf-8")
        self.assertNotIn("$ARGUMENTS", text)
        self.assertIn("whatever I typed after the command", text)
        self.assertTrue((self.project / ".cursor" / "commands" / "understands.md").exists())
        self.assertTrue((self.project / ".cursor" / "commands" / "tools.md").exists())

    def test_detect_host_from_env(self):
        marker_keys = ("CLAUDECODE", "CLAUDE_CODE", "CLAUDE_CODE_ENTRYPOINT", "ANTIGRAVITY", "ANTIGRAVITY_IDE", "AGY_SESSION", "COMMANDCODE", "COMMAND_CODE", "COMMANDCODE_SESSION", "CODEX_SANDBOX", "CODEX_HOME", "CODEX_CLI", "CURSOR_TRACE_ID", "CURSOR_AGENT", "GEMINI_CLI", "GEMINI_CLI_SESSION", "OPENCODE", "OPENCODE_SESSION", "OPENCODE_SERVER")
        clean = {k: v for k, v in os.environ.items() if k not in marker_keys}
        with mock.patch.dict(os.environ, clean, clear=True):
            os.environ["CLAUDECODE"] = "1"
            self.assertEqual(self.mod._detect_host(), "claude")
        with mock.patch.dict(os.environ, {"ANTIGRAVITY": "1"}, clear=True):
            self.assertEqual(self.mod._detect_host(), "antigravity")
        with mock.patch.dict(os.environ, {"COMMANDCODE": "1"}, clear=True):
            self.assertEqual(self.mod._detect_host(), "commandcode")
        with mock.patch.dict(os.environ, {"GEMINI_CLI": "1"}, clear=True):
            self.assertEqual(self.mod._detect_host(), "gemini")


if __name__ == "__main__":
    unittest.main()
