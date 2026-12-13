# Technique: game-review framing — open world, daily reset, unpatched pain, guessed tutorial.
import os

LINE = "Beautiful open world, but sleep resets daily, back pain is unpatched, and the tutorial was just two adults guessing. ★★☆☆☆"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
