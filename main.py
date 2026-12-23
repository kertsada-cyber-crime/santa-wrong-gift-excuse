"""Santa's Funniest Excuse for the Wrong Gift.

One funny, original line in English: Santa's excuse for delivering
the wrong gift, written to /output/entry.txt. Python standard library
only, deterministic: every run writes the exact same bytes.
"""

import os

# The em dash (\u2014) is part of the line itself; keep it exactly as is.
LINE = "Ho ho ho, I checked my list twice \u2014 turns out I checked the wrong list twice, and the other you got a train set."


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    # Light check: no leading/trailing whitespace, so the written
    # bytes are exactly the line and nothing else.
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
