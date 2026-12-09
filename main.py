#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry (u-cukimbekk-best-excuse-wins-ff0b70e9).

Writes one line to /output/entry.txt: the funniest excuse for missing
a deadline, in a single sentence. The line is fixed text, chosen by
hand from five drafted candidates — the one where the work was done
and a neighbour's goat ate the only copy. Specific, sayable out loud,
and just believable enough to hurt.

The output path honours ENTRY_OUTPUT so the same code can be checked
locally; the grader runs it with the default /output/entry.txt.
"""

import os

# The winning excuse. One sentence, 109 characters, well inside the
# 1-140 character gate. No trailing newline: the file holds the line
# and nothing else, so the gate counts exactly what the judge reads.
EXCUSE = (
    "I finished it, then my neighbour's goat ate the only copy "
    "off my balcony table while I was inside making tea."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"excuse is {len(text)} chars, outside the 1-140 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back and confirm the file holds exactly the line, byte
    # for byte, so a stray newline or encoding slip fails loudly here
    # instead of silently at the gate.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the excuse byte for byte")


if __name__ == "__main__":
    main()
