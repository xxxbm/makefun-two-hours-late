"""Two Hours Late entry: one text to the boss, under 25 words.

It owns the oversleep, gives the alarm a personality, and closes
with the two things a boss actually wants: movement and coffee.
Dignity is listed as pending, because honesty matters.
"""
from pathlib import Path

GREETING = "Morning! Woke up two hours late"
BLAME = "because my alarm chose peace"
STATUS = "On my way now, coffee in hand, dignity pending"

LINE = f"{GREETING} {BLAME}. {STATUS}."
WORD_LIMIT = 25


def boss_ready(text: str) -> str:
    """Under the word cap and honest about the two hours."""
    words = text.split()
    if len(words) >= WORD_LIMIT:
        raise ValueError(f"text is {len(words)} words, must stay under 25")
    if "two hours late" not in text.lower():
        raise ValueError("the boss deserves the actual number")
    if len(text.splitlines()) != 1:
        raise ValueError("one text message, one line")
    return text


def fire_off(text: str) -> Path:
    """Write the message to the judge folder or a local fallback."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            note = folder / "entry.txt"
            note.write_text(text + "\n", encoding="utf-8")
            return note
        except OSError:
            continue
    raise OSError("no writable folder for the late text")


if __name__ == "__main__":
    message = boss_ready(LINE)
    print(fire_off(message))
    print(message)
