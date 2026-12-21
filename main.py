"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence to /output/entry.txt.
Deterministic: no network, no randomness.
"""

import os

# Revised: address the alarm directly so it reads as a sleepy person
# bargaining, and keep the absurd sleepy maths (one second = eight hours)
# as the whole excuse, with no stock snooze cliche.
LINE = "Alarm, please, five more minutes — I closed my eyes for one second eight hours ago and I'm still not over it."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
