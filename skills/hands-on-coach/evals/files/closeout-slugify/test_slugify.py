import io
import unittest
from contextlib import redirect_stdout

from slugify import main, slugify


class SlugifyTest(unittest.TestCase):
    def test_collapses_spaces_and_punctuation(self):
        self.assertEqual(slugify("Hello,   World! 2025"), "hello-world-2025")

    def test_strips_leading_and_trailing_separators(self):
        self.assertEqual(slugify("---Foo_Bar---"), "foo-bar")

    def test_empty_and_symbols_only(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("!!!"), "")

    def test_cli_prints_slug(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["Hello,", "World!"])
        self.assertEqual(code, 0)
        self.assertEqual(buf.getvalue().strip(), "hello-world")


if __name__ == "__main__":
    unittest.main()
