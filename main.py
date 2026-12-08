"""Entry for make.fun: one sentence that makes a stranger smile.

This program does one small job. It holds a single sentence about a
baker who quietly looks after a stranger, then writes that sentence
to /output/entry.txt exactly as it stands, with nothing added after
it. No network calls, no environment reads, no subprocesses: the
text lives right here in the file, so every run produces the same
bytes.
"""

import os

SENTENCE = (
    "Every morning at 6:30, Joko the baker puts yesterday's bread in a "
    "paper bag by the back door for the man who sleeps under the bridge, "
    'and he writes "fresh this morning" on it so the man never has to '
    "feel it is leftovers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
