"""Entry for Your Fridge Light Saw Everything at 3 A.M.

One line spoken by the fridge light at 3 a.m.: it names the
leftover being eaten, the excuse made in the moment, and who
gets blamed at breakfast. The program validates a one-line,
160-character gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 160

ENTRY = (
    "I lit your 'just checking they're still good' taste of the "
    "last three dumplings at 3 a.m.; by breakfast, the cat takes "
    "the fall."
)


def build_entry() -> str:
    """Return the fridge light's one-line testimony.

    Revised draft: put the light itself in the verb ('I lit'),
    quoted the exact excuse, counted the dumplings, and saved
    the blamed cat for the final turn.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 160 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
