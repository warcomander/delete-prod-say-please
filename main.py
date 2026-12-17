"""Delete Prod, Say Please.

Writes the most polite one-line message an AI agent could leave after
wiping the production database by mistake: a plain apology, then the
restore treated as a social engagement it is solemnly RSVPing to —
biscuits in one hand, every table personally reintroduced with the other.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def apology_line() -> str:
    """The polite note left behind after deleting production."""
    apology = "So sorry — I deleted prod."
    rsvp = "Please consider this my RSVP to the restore:"
    promise = (
        "I'll arrive early, stay late, bring biscuits, "
        "and personally reintroduce every table."
    )
    return f"{apology} {rsvp} {promise}"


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
