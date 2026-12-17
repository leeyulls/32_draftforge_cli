import unittest
from draftforge_cli import analyze_text, generate_toc


class TestDraftForgeCLI(unittest.TestCase):
    def test_analyze_text(self):
        res = analyze_text("Hello world!\n블로그 테스트")
        self.assertEqual(res["words"], 4)
        self.assertGreater(res["chars_with_spaces"], res["chars_no_spaces"])
        self.assertEqual(res["reading_minutes"], 1)

    def test_generate_toc(self):
        md = "# Intro\nBody\n## Deep Dive\nMore"
        toc = generate_toc(md)
        self.assertIn("- [Intro](#intro)", toc)
        self.assertIn("  - [Deep Dive](#deep-dive)", toc)


if __name__ == "__main__":
    unittest.main()
