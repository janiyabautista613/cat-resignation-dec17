# SPDX-License-Identifier: MIT
"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words) from a house
cat to its human, to /output/entry.txt as the kit requires.
"""

import os
from pathlib import Path

# Polished: "two minutes' notice" twists the corporate formality, the
# grievances are specific (a closed bathroom door, yesterday's chicken
# re-served), and it lands on the unpaid shower-supervision sting.
LINE = (
    "Dear Management, I hereby give two minutes' notice: you closed the "
    "bathroom door, served yesterday's chicken, and still expect shower "
    "supervision, unpaid."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
