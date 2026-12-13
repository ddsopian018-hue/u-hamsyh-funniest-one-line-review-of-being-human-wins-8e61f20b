"""Returns-desk review: the human body, judged as a faulty product.

The hinge is a warranty claim that customer support keeps deflecting:
no receipt, no refund, and every defect reclassified as normal wear.
"""

import os
from pathlib import Path

# Technique: one concrete scene (returns desk) carries the whole metaphor,
# so the star rating lands as a punchline instead of decoration.

REVIEW = (
    "Tried returning mine at thirty, but the receipt is lost, knees creak, "
    "and support calls creaking 'normal wear' while mailing a stretching pamphlet. "
    "★★☆☆☆"
)


def output_directory() -> Path:
    """Where the grader expects the finished review to land."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(configured)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def publish_review() -> Path:
    """Write the one-line verdict, newline-terminated, to entry.txt."""
    destination = output_directory() / "entry.txt"
    destination.write_text(REVIEW + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    written = publish_review()
    print(f"review filed at {written}")
