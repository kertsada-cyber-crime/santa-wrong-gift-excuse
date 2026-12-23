"""One-line excuse from Santa for a mix-up under the tree.

This tiny script puts a single English joke on disk at
/output/entry.txt. It relies on the standard library alone and
always produces the same file contents, run after run.
"""

from pathlib import Path

# Keep the long dash (U+2014) in the joke exactly as written;
# it is part of the punchline, not decoration.
LINE = "Ho ho ho, I checked my list twice — turns out I checked the wrong list twice, and the other you got a train set."
assert len(LINE) == 112, "excuse must stay 112 characters long"

MAX_CHARS = 200
PRIMARY_FOLDER = Path("/output")
ENTRY_NAME = "entry.txt"


def validate_line(text: str) -> str:
    """Confirm a candidate joke is one clean line of sensible length."""
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must fit on one line")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse must contain visible characters")
    if text != cleaned:
        raise ValueError("excuse must not start or end with blank space")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse must stay within 200 characters")
    return text


def write_line(text: str, folder: Path) -> Path:
    """Store the joke in entry.txt inside folder, creating it first."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ENTRY_NAME
    target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    checked = validate_line(LINE)
    try:
        saved = write_line(checked, PRIMARY_FOLDER)
    except OSError:
        fallback_folder = Path(__file__).resolve().parent / "output"
        saved = write_line(checked, fallback_folder)
    print(f"Saved {len(checked)} characters to {saved}")


if __name__ == "__main__":
    main()
