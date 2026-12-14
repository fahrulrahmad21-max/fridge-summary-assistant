"""Write the one-line life-with-AI joke to /output/entry.txt."""

import os

SETUP = "My AI assistant remembers everything except why I opened the fridge,"
TWIST = "so now we both stand there asking it for a summary."
MAX_CHARS = 140


def build_line() -> str:
    line = f"{SETUP} {TWIST}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
