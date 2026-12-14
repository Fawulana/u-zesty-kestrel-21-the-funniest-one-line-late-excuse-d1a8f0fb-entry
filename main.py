"""Write one single-sentence excuse for being late to /output/entry.txt."""

import os

# One sentence, one beat: the polite question was the trap, honesty sprang it.
LINE = "Sorry I'm late — my neighbor asked how I was, and I foolishly answered honestly."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
