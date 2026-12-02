import os

LINE = "Listen: the sea's getting warmer, your igloo has no AC, and this block is the only cold thing in Antarctica that minds its own business — buy two; the second one's for status."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
