#!/usr/bin/env python3
# CHANGE LOG
# -----------------------------------------------------------------------------
# SEQ | AUTHOR | DESCRIPTION
# 1 | maintainer@emeraldcoastsystemsgroup.com | Exercise public product-name refusal through real fixture pages and the checker CLI, preserving technical contexts.
"""Focused product prose controls; no service, network, runtime or private checkout."""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

CHECKER = pathlib.Path(__file__).with_name("check-documentation.py")
SPEC = importlib.util.spec_from_file_location("documentation_check", CHECKER)
DOCS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DOCS)


class PublicProductNameTests(unittest.TestCase):
    def hits(self, text):
        with tempfile.TemporaryDirectory(prefix="public-prose-") as directory:
            page = pathlib.Path(directory) / "fixture.md"
            page.write_text(text, encoding="utf8")
            errors = []
            DOCS.check_product_brand([page], errors)
            return errors

    def test_product_prose_fails_in_both_cases_and_reports_lines(self):
        errors = self.hits("# Setup\nOSHAL Orbit connects.\nInstall oshal.\n")
        self.assertEqual(len(errors), 2)
        self.assertIn("fixture.md:2:", errors[0])
        self.assertIn("fixture.md:3:", errors[1])

    def test_inline_code_is_allowed_without_hiding_neighboring_prose(self):
        self.assertEqual(self.hits("`OSHAL Orbit` and ``oshal `quoted` name`` are literals."), [])
        self.assertEqual(len(self.hits("`OSHAL Orbit` is literal; OSHAL Orbit is prose.")), 1)

    def test_backtick_tilde_and_quoted_fences_are_allowed(self):
        for text in ("```text\nOSHAL Orbit\n```\n", "~~~\noshal\n~~~\n", "> ```\n> OSHAL Orbit\n> ```\n"):
            with self.subTest(text=text):
                self.assertEqual(self.hits(text), [])
        self.assertEqual(len(self.hits("```\nOSHAL Orbit\n```\nOSHAL Orbit")), 1)

    def test_urls_paths_files_headers_commands_and_kubernetes_identifiers_are_allowed(self):
        text = ("https://oshal.ai/privacy /var/lib/oshal oshal-app.yaml OSHAL_MODE X-Oshal-Confirm "
                "oshal-orbit oshal.ai/installation=example oshal --help "
                "[oshal](https://github.com/example/oshal) [oshal.md](oshal.md)")
        self.assertEqual(self.hits(text), [])

    def test_visible_link_labels_and_image_alternatives_still_fail(self):
        self.assertEqual(len(self.hits("[OSHAL Orbit](https://example.com/oshal)")), 1)
        self.assertEqual(len(self.hits('![OSHAL Orbit](image.svg) <img alt="oshal product" src="image.svg">')), 2)

    def test_html_prose_and_entities_fail_but_code_comments_and_scripts_pass(self):
        self.assertEqual(len(self.hits("<p>OS&#72;AL Orbit.</p>")), 1)
        self.assertEqual(self.hits("<!-- OSHAL Orbit --> <code>OSHAL Orbit</code><script>OSHAL Orbit</script>"), [])

    def test_current_product_names_pass(self):
        self.assertEqual(self.hits("Open Swarm; Open Swarm Orbit; Orbit Browser."), [])

    def test_committed_tree_cannot_be_hidden_by_a_different_working_page(self):
        with tempfile.TemporaryDirectory(prefix="public-brand-git-") as directory:
            root = pathlib.Path(directory)
            (root / "scripts").mkdir()
            checker = root / "scripts/check-documentation.py"
            shutil.copyfile(CHECKER, checker)
            page = root / "fixture.md"
            page.write_text("OSHAL Orbit", encoding="utf8")
            (root / ".gitattributes").write_text("fixture.md export-ignore\n", encoding="utf8")
            subprocess.run(["git", "init", "--quiet"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "add", "fixture.md", "scripts/check-documentation.py", ".gitattributes"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "-c", "user.name=Documentation Test", "-c", "user.email=docs@example.invalid", "commit", "--quiet", "-m", "fixture: product prose"], cwd=root, check=True, capture_output=True)
            page.write_text("`OSHAL Orbit`", encoding="utf8")
            result = subprocess.run([sys.executable, "-B", str(checker), "--brand-only", "--brand-ref", "HEAD"], capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertTrue(json.loads(result.stdout)["errors"])
            working = subprocess.run([sys.executable, "-B", str(checker), "--brand-only"], capture_output=True, text=True, check=False)
            self.assertEqual(working.returncode, 0, working.stdout + working.stderr)

    def test_actual_cli_refuses_fixture_prose_and_accepts_same_words_in_code(self):
        with tempfile.TemporaryDirectory(prefix="public-brand-cli-") as directory:
            root = pathlib.Path(directory)
            (root / "scripts").mkdir()
            checker = root / "scripts/check-documentation.py"
            shutil.copyfile(CHECKER, checker)
            page = root / "fixture.md"
            for text, refused in (("OSHAL Orbit", True), ("`OSHAL Orbit`", False)):
                with self.subTest(text=text):
                    page.write_text(text, encoding="utf8")
                    result = subprocess.run([sys.executable, "-B", str(checker), "--brand-only"], capture_output=True, text=True, check=False)
                    self.assertEqual(result.returncode, int(refused), result.stdout + result.stderr)
                    self.assertEqual(bool(json.loads(result.stdout)["errors"]), refused)


if __name__ == "__main__":
    unittest.main(verbosity=2)
