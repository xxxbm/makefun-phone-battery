"""Phone-battery entry: a deadpan witness at three percent.

The battery has watched the whole day -- the sunset filming, the
lunch doomscroll, the cable held together by hope -- and now files
its resignation in 25 words or fewer. The program counts the words
the way the brief does, then writes the farewell line out.
"""
from pathlib import Path

CHARGE_LEFT = "3% left."
DAYS_EVIDENCE = (
    "You filmed a sunset, doomscrolled through lunch, and charged "
    "me with a cable held together by hope."
)
SIGN_OFF = "We're done."

BATTERY_SPEECH = f"{CHARGE_LEFT} {DAYS_EVIDENCE} {SIGN_OFF}"
WORD_BUDGET = 25


def count_words(speech: str) -> int:
    total = len(speech.split())
    if total > WORD_BUDGET:
        raise ValueError(f"battery used {total} words, budget is 25")
    return total


def last_words(speech: str) -> None:
    paths = (Path("/output/entry.txt"), Path("output/entry.txt"))
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(speech + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("battery died before finishing its sentence")


if __name__ == "__main__":
    count_words(BATTERY_SPEECH)
    last_words(BATTERY_SPEECH)
    print(BATTERY_SPEECH)
