"""Offline regression tests for the course exercises."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for folder in ROOT.glob("ps[0-5]-*"):
    sys.path.insert(0, str(folder))

import ps2
import ps3
import ps4a
import ps4b
import ps4c
import ps5


def run_script(name, answers):
    return subprocess.run(
        [sys.executable, str(next(ROOT.glob(f"ps*/{name}.py")))],
        input=answers, capture_output=True, text=True, check=True, timeout=10,
    ).stdout


class Solutions(unittest.TestCase):
    def test_powers(self):
        output = run_script("ps0", "4\n3\n")
        self.assertIn("64", output)
        self.assertIn("2.0", output)

    def test_house_hunting(self):
        self.assertIn("36", run_script("ps1-a", "120000\n0.1\n150000\n"))

    def test_hangman(self):
        self.assertTrue(ps2.is_word_guessed("apple", list("aple")))
        self.assertFalse(ps2.is_word_guessed("apple", list("ape")))

    def test_word_game(self):
        self.assertIn("apple", ps3.load_words())
        self.assertEqual(ps3.get_frequency_dict("pep"), {"p": 2, "e": 1})

    def test_permutations(self):
        self.assertCountEqual(ps4a.get_permutations("ab"), ["ab", "ba"])

    def test_caesar(self):
        self.assertTrue(ps4b.get_story_string().strip())
        self.assertEqual(ps4b.Message("Zebra!").apply_shift(1), "Afcsb!")

    def test_vowel_dictionary(self):
        self.assertTrue(ps4c.is_word(ps4c.load_words(ps4c.WORDLIST_FILENAME), "Apple!"))

    def test_news_filters(self):
        config = next(ROOT.glob("ps5-*/triggers.txt"))
        self.assertEqual(len(ps5.read_trigger_config(config)), 2)
