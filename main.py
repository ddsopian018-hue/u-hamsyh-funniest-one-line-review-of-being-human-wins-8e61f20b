"""Being human, reviewed as a subscription nobody remembers signing up for.

V3 hinge: the free trial was lovely, but the billing never stops.
That lets one sentence carry a compliment, three concrete complaints
(auto-renewal, no cancellation, rising price for shrinking features),
and a star rating as the closing punchline.
"""

import os
from pathlib import Path

# The defects escalate from daily (dawn renewal) to yearly (birthdays),
# so the last complaint — paying more for fewer features — lands hardest
# right before the three-star verdict closes the review.
VERDICT = (
    "Great free trial; shame it auto-renews at dawn, hides the cancel "
    "button, and charges more every birthday for fewer features. ★★★☆☆"
)


def entry_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, creating the folder."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    target = entry_path()
    target.write_text(VERDICT + "\n", encoding="utf-8")
    print(f"one-line review written to {target}")


if __name__ == "__main__":
    main()
