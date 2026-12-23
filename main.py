"""Write the elevator's one-line excuse to entry.txt.

The entry is a single first-person line from the elevator itself,
explaining why it stopped between floors. The grudge is specific:
one passenger, one abused alarm button, one jar of pickles too many.
"""

import os

ENTRY = (
    "I stopped between 10 and 11 because the lady with six grocery bags "
    "keeps leaning on my alarm button, and I refuse to scream for pickles a third time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1..160 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be exactly one line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
