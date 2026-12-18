# MIT 6.0001 · Introduction to Computer Science and Programming in Python

Mahmoud Ashraf’s solutions to the six Fall 2016 problem sets. Each row links to the original assignment and the Python files for each part.

| Problem set | What you’ll practice | Solutions |
| --- | --- | --- |
| [0 · First Python program](ps0-simple_python_program/MIT6_0001F16_ProblemSet0.pdf) | Compute powers and base-2 logarithms | [`ps0.py`](ps0-simple_python_program/ps0.py) |
| [1 · House hunting](ps1-house_hunting/MIT6_0001F16_ps1.pdf) | Simulate monthly savings and find a savings rate by bisection | [`ps1-a.py`](ps1-house_hunting/ps1-a.py) · [`ps1-b.py`](ps1-house_hunting/ps1-b.py) · [`ps1-c.py`](ps1-house_hunting/ps1-c.py) |
| [2 · Hangman](ps2-hangman_game/MIT6_0001F16_Pset2.pdf) | Track guesses and match partially revealed words | [`ps2.py`](ps2-hangman_game/ps2.py) |
| [3 · Word game](ps3-the_6.00_6.0001_word_game/MIT6_0001F16_ProblemSet3.pdf) | Score hands and count letters with dictionaries | [`ps3.py`](ps3-the_6.00_6.0001_word_game/ps3.py) |
| [4 · Ciphers](ps4-cipher-like-caesar/MIT6_0001F16_Pset4.pdf) | Generate permutations and decode Caesar and vowel ciphers | [`ps4a.py`](ps4-cipher-like-caesar/ps4a.py) · [`ps4b.py`](ps4-cipher-like-caesar/ps4b.py) · [`ps4c.py`](ps4-cipher-like-caesar/ps4c.py) |
| [5 · News monitor](ps5-monitoring_news_feeds_over_the_internet/MIT6_0001F16_ps5.pdf) | Combine filters to select stories from RSS feeds | [`ps5.py`](ps5-monitoring_news_feeds_over_the_internet/ps5.py) |

## Try Hangman

From the repository root, run the following command with Python 3. Enter one letter at a time or type `*` for a hint.

```sh
python3 ps2-hangman_game/ps2.py
```

Problem sets 1–4 use only the standard library. To try another exercise, replace the path above with a solution path from the table.

## Set up all six problem sets

Tested with Python 3.12. Problem set 0 uses NumPy. Problem set 5 needs feedparser, pytz and a Python installation with Tk support.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
```

On Windows, use `py -3` for `python3` and activate the environment in PowerShell with `.\.venv\Scripts\Activate.ps1`.

The tests run offline without opening a window. To check Tk separately, run `python -m tkinter` and close the demo window.

## Run the news monitor

Edit [triggers.txt](ps5-monitoring_news_feeds_over_the_internet/triggers.txt) to choose which stories appear. Then run the monitor in a desktop session with internet access.

```sh
python ps5-monitoring_news_feeds_over_the_internet/ps5.py
```

The original Google and Yahoo feed URLs may no longer return stories. The monitor imports the installed feedparser package. The course copy is preserved as `feedparser_legacy.py` because it uses APIs removed from Python.
