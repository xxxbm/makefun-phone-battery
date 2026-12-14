"""Phone battery at 3% speaks (<=25 words). Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "3% left. You filmed a sunset, doomscrolled through lunch, and "
    "charged me with a cable held together by hope. Done."
)


def main() -> None:
    assert len(LINE.split()) <= 25, len(LINE.split())
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
