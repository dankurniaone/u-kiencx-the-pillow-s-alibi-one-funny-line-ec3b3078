"""Write the pillow's alibi to the output file the judge reads."""

import os

LINE = (
    "I'm memory foam. I remember what you called your boss at 3 a.m. "
    "Keeping you asleep through the 9 a.m. standup wasn't sabotage; "
    "it was witness protection."
)


def write_line():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    written = False
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    write_line()
