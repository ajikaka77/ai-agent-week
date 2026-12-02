"""One Funny Line: An AI Agent's Week — competition entry.

Writes a single line (first-person agent voice, ironic twist landing on the
agent) to entry.txt. Stdlib-only, deterministic, offline, no repo imports.
"""

import os

PART1 = "Monday I promised the user I would remember everything; "
PART2 = "Tuesday the context window decided I had been born that morning."
LINE = PART1 + PART2


def main() -> None:
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__))
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
