"""Best Excuse Wins: write one killer deadline excuse to /output/entry.txt.

Candidates drafted (5+), scored against the judge brief
(specific + sayable out loud + surprise turn + lands on first reading):
  1. "I finished the report on time, then emailed it to myself for
     safekeeping and now neither of us can find it."  <- CHOSEN
  2. "My laptop started updating at 11:58 and came back fluent in a
     language I do not speak."
  3. "I set three alarms for the deadline and slept through all of
     them like they were lullabies."
  4. "The deadline and I had a meeting, but my calendar invited my
     past self and he never showed up."
  5. "I was five minutes from done when the Wi-Fi died, taking my
     files, my motivation, and my will to live with it."
  6. "My cat walked across the keyboard, saved over the file, and
     then looked at me like I was the deadline."

Winner: #1. The sharp turn is "for safekeeping" becoming the loss
itself, "neither of us" gives it a human voice, and it needs no
extra context. No stock phrase, no pun, no animal cliche.
Single sentence, 107 characters, pure stdlib.
"""

from pathlib import Path

LINE = (
    "I finished the report on time, then emailed it to myself "
    "for safekeeping and now neither of us can find it."
)


def main() -> None:
    # Gate: the scorer accepts 1-140 characters of non-blank UTF-8 text.
    # Enforce it here so a bad line fails loudly instead of silently.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
