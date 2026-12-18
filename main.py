"""Smart Fridge Judges You entry, first draft after team review.

Family group-chat voice, fourth opening at 2 AM, same empty shelf:
the respawn expectation is the relatable punchline.
"""

import os

LINE = (
    "Family update: he has opened me four times since 2 AM, checked "
    "the same empty shelf, and somehow expects snacks to respawn."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
