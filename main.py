"""Cat's Out-of-Office: write the cat's one-line auto-reply.

The winning line came out of a 24-candidate internal tournament,
then a revision round that attacked its generic beats (see
README.md). It is fixed text, so every run is byte-identical.
"""

import os

LINE = (
    "Out of office: my servant's on vacation. I've promoted my "
    "cardboard box to corner office, demoted the dog to doormat, and "
    "booked a nap on your deadline."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
