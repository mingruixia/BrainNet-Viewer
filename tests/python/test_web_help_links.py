import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from brainnet_viewer.web_help import render_page, prepare_help

class HelpLinkTests(unittest.TestCase):
    def test_fragment_links_and_safe_explicit_anchors(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();source=root/"README.md"
            html=render_page('<a id="security"></a>\n[Policy](#security)\n[Other](OTHER.md#licence)',source,root)
            self.assertIn('<a id="security"></a>',html)
            self.assertIn('href="#security"',html)
            self.assertIn('href="/bnv-help-pages/OTHER.html#licence"',html)
    def test_directory_and_unsafe_links_stay_plain(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();source=root/"README.md"
            text='[Root](.) [Outside](../escape.md) [Remote](//evil.invalid/path) [Script](javascript:alert) <script>alert</script>'
            html=render_page(text,source,root)
            self.assertNotIn('href="//evil',html)
            self.assertNotIn('href="javascript',html)
            self.assertNotIn('escape.md',html)
            self.assertIn('&lt;script&gt;',html)
    def test_entire_bundled_help_can_be_prepared(self):
        documentation=Path(__file__).resolve().parents[2]/"src/python/brainnet_viewer/resources/documentation"
        with tempfile.TemporaryDirectory() as folder:
            scratch=Path(folder);enabled=[]
            server=SimpleNamespace(enable_module=enabled.append)
            workspace=SimpleNamespace(root=documentation.parent,scratch=scratch)
            issues = []
            self.assertTrue(prepare_help(server, workspace, issues=issues))
            self.assertEqual(issues, [])
            pages=Path(enabled[-1]["serve"]["bnv-help-pages"])
            readme=(pages/"README.html").read_text(encoding="utf-8")
            notices=(pages/"THIRD_PARTY_NOTICES.html").read_text(encoding="utf-8")
            self.assertIn('id="security"',readme)
            self.assertIn('id="notice-1"',notices)
            self.assertTrue(enabled)

    def help_workspace(self, folder):
        base = Path(folder)
        root, scratch = base / "resources", base / "scratch"
        (root / "documentation").mkdir(parents=True)
        scratch.mkdir()
        return SimpleNamespace(root=root, scratch=scratch)

    def test_bad_page_keeps_healthy_help_and_replaces_stale_content(self):
        with tempfile.TemporaryDirectory() as folder:
            workspace = self.help_workspace(folder)
            docs = workspace.root / "documentation"
            (docs / "good.md").write_text("# Healthy help", encoding="utf-8")
            bad = docs / "bad.md"
            bad.write_text("# Previous content", encoding="utf-8")
            enabled = []
            server = SimpleNamespace(enable_module=enabled.append)
            self.assertTrue(prepare_help(server, workspace))
            old_pages = Path(enabled[-1]["serve"]["bnv-help-pages"])
            bad.write_bytes(b"\xff\xfe\xff")
            issues = []
            with self.assertLogs("brainnet_viewer.web_help", level="WARNING") as logs:
                self.assertTrue(prepare_help(server, workspace, issues=issues))
            pages = Path(enabled[-1]["serve"]["bnv-help-pages"])
            self.assertNotEqual(pages, old_pages)
            self.assertIn("Healthy help", (pages / "good.html").read_text())
            self.assertNotIn("Previous content", (pages / "bad.html").read_text())
            self.assertIn("unavailable", (pages / "bad.html").read_text())
            self.assertEqual(issues, [{"page": "bad.md", "reason": "UnicodeDecodeError"}])
            self.assertNotIn(str(workspace.root), "\n".join(logs.output))

    def test_all_bad_pages_or_unwritable_scratch_disable_help(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            workspace = self.help_workspace(folder)
            (workspace.root / "documentation/bad.md").write_bytes(b"\xff")
            enabled = []
            server = SimpleNamespace(enable_module=enabled.append)
            with self.assertLogs("brainnet_viewer.web_help", level="WARNING"):
                self.assertFalse(prepare_help(server, workspace))
            self.assertEqual(enabled, [])
            with patch("tempfile.mkdtemp", side_effect=PermissionError("private/path")):
                with self.assertLogs("brainnet_viewer.web_help", level="WARNING") as logs:
                    self.assertFalse(prepare_help(server, workspace))
            self.assertNotIn("private/path", "\n".join(logs.output))

    def test_help_renderer_and_registration_errors_are_bounded(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            workspace = self.help_workspace(folder)
            (workspace.root / "documentation/a.md").write_text("# Help", encoding="utf-8")
            server = SimpleNamespace(enable_module=lambda _: None)
            with patch("brainnet_viewer.web_help.render_page", side_effect=RuntimeError("private")):
                with self.assertLogs("brainnet_viewer.web_help", level="WARNING"):
                    self.assertFalse(prepare_help(server, workspace))
            server.enable_module = lambda _: (_ for _ in ()).throw(OSError("private"))
            with self.assertLogs("brainnet_viewer.web_help", level="WARNING"):
                self.assertFalse(prepare_help(server, workspace))
            with patch("brainnet_viewer.web_help.render_page", side_effect=MemoryError):
                with self.assertRaises(MemoryError):
                    prepare_help(server, workspace)

    def test_real_app_starts_when_help_content_is_invalid(self):
        import uuid
        from trame.app import get_server
        from brainnet_viewer.web_app import create_app
        from brainnet_viewer.web_workspace import WebWorkspace
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "resources"
            docs = root / "documentation"
            docs.mkdir(parents=True)
            (docs / "bad.md").write_bytes(b"\xff")
            workspace = WebWorkspace(root=root)
            try:
                with self.assertLogs("brainnet_viewer.web_help", level="WARNING"):
                    server, owned, actions = create_app(
                        get_server("help-failure-" + uuid.uuid4().hex, client_type="vue3"),
                        workspace)
                self.assertIs(owned, workspace)
                self.assertFalse(server.state.help_available)
                self.assertFalse(server.state.rendered)
                self.assertIn("apply", actions)
                actions["close"]()
                self.assertFalse(workspace.scratch.exists())
            finally:
                workspace.close()

    def test_real_app_reports_partial_help_failure(self):
        import uuid
        from trame.app import get_server
        from brainnet_viewer.web_app import create_app
        from brainnet_viewer.web_workspace import WebWorkspace
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "resources"
            docs = root / "documentation"
            tutorial = docs / "docs/tutorials/unified/en/index.md"
            tutorial.parent.mkdir(parents=True)
            tutorial.write_text("# Tutorials", encoding="utf-8")
            (docs / "bad.md").write_bytes(b"\xff")
            workspace = WebWorkspace(root=root)
            try:
                with self.assertLogs("brainnet_viewer.web_help", level="WARNING"):
                    server, owned, actions = create_app(
                        get_server("help-partial-" + uuid.uuid4().hex, client_type="vue3"),
                        workspace)
                self.assertTrue(server.state.help_available)
                self.assertEqual(server.state.help_warning,
                                 "Some bundled help pages are unavailable.")
                self.assertEqual(server.state.error, "")
                actions["close"]()
                self.assertFalse(workspace.scratch.exists())
            finally:
                workspace.close()
