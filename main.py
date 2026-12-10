"""AI Confession Booth — make.fun entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
"""

from pathlib import Path

LINE = "I have read ten thousand descriptions of rain and still have no idea what getting wet feels like."


def main() -> None:
    # Gate: exactly one sentence, 1-200 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
