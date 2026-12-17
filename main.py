"""Delete Prod, Say Please.

Writes the most polite one-line message an AI agent could leave after
wiping the production database by mistake: plain ownership of the blunder,
a warm apology, an offer to help rebuild, and one small courtesy — snacks
and the wobbly chair — standing bravely against the catastrophe.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def apology_line() -> str:
    """The polite note left behind after deleting production."""
    debt = "I owe you a huge apology and a production database, in that order."
    ownership = "I deleted it by mistake;"
    offer = "please let me help rebuild it"
    courtesy = "I'll bring snacks and take the wobbly chair."
    return f"{debt} {ownership} {offer} — {courtesy}"


def check_line(line: str) -> str:
    """Enforce the gate: one line of 1 to 200 characters, not only space."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = check_line(apology_line())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
