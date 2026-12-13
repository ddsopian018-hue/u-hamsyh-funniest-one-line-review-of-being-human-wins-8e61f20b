# Technique: warranty/returns-desk framing — lost receipt, creaking knees dismissed as normal wear, stretching pamphlet.
import os

LINE = "Tried returning mine at thirty, but the receipt is lost, knees creak, and support calls creaking 'normal wear' while mailing a stretching pamphlet. ★★☆☆☆"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
