import os


def pillow_alibi():
    return (
        "I didn't make him late: at 6:40 he whispered 'five more "
        "minutes' into my seam, so I kept him asleep till 7:30. "
        "I take whispered contracts seriously."
    )


def main():
    line = pillow_alibi()
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
