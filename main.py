import os
from pathlib import Path

LINE = (
    "You rehearsed your whole 'I quit' speech into me at 2 a.m., word for word. "
    "At 7:30 I let you sleep in. Far as I knew, we'd already resigned."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
