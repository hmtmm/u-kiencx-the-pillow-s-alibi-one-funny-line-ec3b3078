"""The pillow pleads its case in a single line."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# Revision: give the pillow a courtroom voice and a grudge of its own --
# it endured the drool and every alarm, yet somehow it is the accused.
ALIBI = (
    "Your Honor, I held his head, not his schedule: he drooled on me "
    "through three alarms, then blamed the only witness who can't set one."
)


def check(line: str) -> None:
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    # Content check: the pillow itself must be the one talking.
    assert line.startswith("Your Honor"), "pillow should address the court itself"
    assert "drooled on me" in line, "only the pillow could testify to the drool"
    assert line.endswith("can't set one."), "punchline: the witness sets no alarms"


def main() -> None:
    check(ALIBI)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ALIBI + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    assert written == ALIBI, "read-back does not match the alibi"
    check(written)
    print(written)
    print(f"({len(written)} chars)")


if __name__ == "__main__":
    main()
