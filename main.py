"""Entry: funniest excuse for missing a meeting.

One English sentence, at most 20 words, written to
entry.txt in the output directory. Deadpan and sayable to
a boss: the meeting happened, just in the wrong venue.
"""
import os

# Revised: exactly 20 words; closed laptop is the reveal.
TEXT = (
    "I joined the meeting in my head, nodded along for an "
    "hour, and only later noticed my laptop was closed."
)


def check_line(line):
    # Twenty words exactly: enough room for the nodding,
    # none left over once the closed laptop appears.
    words = line.split()
    assert len(words) == 20
    assert words[-1] == "closed."
    assert "nodded" in words
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT.split()) <= 20, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
