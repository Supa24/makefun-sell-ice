"""Sell Ice to a Penguin in One Line — entrypoint.

Writes the pitch (one line) to the entry output file.
"""
import os

# The pitch: one line, sold to a penguin.
LINE = (
    "Listen: the sea's getting warmer, your igloo has no AC, and this block is the only "
    "cold thing in Antarctica that minds its own business — buy two; the second one's for status."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
