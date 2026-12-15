"""Tests for hello_github.core (standard-library unittest, no extra deps)."""

import unittest

from hello_github import __version__, greet


class TestGreet(unittest.TestCase):
    def test_default(self) -> None:
        self.assertEqual(greet(), "Hello, World!")

    def test_custom_name(self) -> None:
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            greet("   ")

    def test_non_string_raises(self) -> None:
        with self.assertRaises(TypeError):
            greet(123)  # type: ignore[arg-type]

    def test_version(self) -> None:
        self.assertEqual(__version__, "0.1.0")


if __name__ == "__main__":
    unittest.main()
