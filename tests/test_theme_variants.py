#!/usr/bin/env python3
"""Regression checks for Google theme-mode CSS generation."""

from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "theme" / "gen-variant.py"
DEFINITIONS = ROOT / "theme" / "google" / "definitions.less"


class ThemeVariantTests(unittest.TestCase):
    def test_google_variants_keep_light_dark_and_auto_palettes(self):
        for fallback in ("light", "dark"):
            with self.subTest(fallback=fallback):
                result = subprocess.run(
                    ["python3", str(GENERATOR), str(DEFINITIONS), fallback],
                    check=True,
                    capture_output=True,
                    text=True,
                )
                css_source = result.stdout

                self.assertIn(":root.theme-light", css_source)
                self.assertIn(":root.theme-dark", css_source)
                self.assertIn("@media (prefers-color-scheme: light)", css_source)
                self.assertIn("@media (prefers-color-scheme: dark)", css_source)
                self.assertIn("--color-base-background: #ffffff", css_source)
                self.assertIn("--color-base-background: #202124", css_source)


if __name__ == "__main__":
    unittest.main()
