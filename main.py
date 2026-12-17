"""Cat's Out-of-Office: write the cat's one-line auto-reply.

The winning line came out of a 24-candidate internal tournament
(see README.md). It is fixed text, so every run is byte-identical.
"""

import os

LINE = (
    "Out of office: my human's on vacation, so as acting manager "
    "I've demoted the dog, promoted the sunbeam, and scheduled a nap "
    "over your deadline."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
