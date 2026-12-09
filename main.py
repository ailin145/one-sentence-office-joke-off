#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Entry for the make.fun bounty "The One-Sentence Office Joke-Off"
($2, free entry, ends 2026-12-10 21:45 UTC).

The program prints one original office-life joke in a single sentence,
under 200 characters. An AI judge pairs the lines head to head on
humor, originality and clarity.

The joke: a flat hierarchy where everyone is equal except for the
three things that actually matter. Setup ("flat hierarchy"), twist
("equals, except..."), and a three-beat escalation (salary, title,
blame) that lands the punch on the last word.
"""

JOKE = (
    "We have a flat hierarchy, which means my boss and I are equals, "
    "except for the salary, the title, and who gets blamed."
)


def main() -> None:
    print(JOKE)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
