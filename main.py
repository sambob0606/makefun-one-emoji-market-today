from pathlib import Path

EMOJI = "\U0001faa4"


def main() -> None:
    if len(EMOJI) != 1 or EMOJI.isspace():
        raise ValueError("entry must be exactly one non-space character")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
