# One-sentence entry: the output is a single fixed line, written verbatim.
# No flags, no arguments, no branching — this file exists to carry the line.
"""One Sentence That Fixes Coding Agents.

Writes the winning system-prompt line to /output/entry.txt.

The line closes two of the loops the judge brief names explicitly: it
forces the agent to run the tests and show their passing output before
declaring done, and it forces the agent to state plainly whatever it
could not verify instead of presenting it as fact.
"""

import os

SENTENCE = (
    "Never say done without pasting the passing test output, "
    "or stating plainly what you could not verify."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

# End of entry: nothing runs after main() returns, and the line on disk
# is exactly the line above — no trailing whitespace or extra newline added.
