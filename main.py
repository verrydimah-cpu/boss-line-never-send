"""Write the one-line entry for the boss-line competition.

The gate accepts entry.txt of 1-200 characters. The line below is a
specific, timed grievance rather than a generic complaint: a promise
made to a client at 3 p.m. is quietly converted, four minutes later,
into the speaker's lost weekend, and the closing jab turns the boss's
own word -- "absorb" -- back on him.
"""

import os

LINE = (
    "At 3 p.m. Friday you told the client, 'We'll absorb the delay.' "
    "At 3:04 you told me 'we' meant my weekend — "
    "next time, absorb something yourself."
)

# Gate bounds for entry.txt, checked before anything is written so a
# future wording tweak can never silently produce an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 200


def validated_line() -> str:
    """Return LINE after checking it against the gate bounds.

    Kept separate from the file writing so the length rule is stated
    in one place and can be exercised without touching the disk.
    """
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("entry must stay a single line")
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line())


if __name__ == "__main__":
    main()
