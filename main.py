import os

# Left on Read, One Sentence: Your Funniest Excuse.
# Escalation twist: every hour of silence raises the stakes of the
# eventual reply, until a casual text back needs a press release.
LINE = "The longer I waited, the more the reply needed a press release."

GATE_MIN = 1
GATE_MAX = 240
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 63-char excuse (gate 1-240) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
