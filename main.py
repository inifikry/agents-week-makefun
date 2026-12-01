"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt.

The line must pass the gate: UTF-8 text, 1 to 160 characters, not only
whitespace. It is judged pairwise on humour and freshness, with the
week itself and the joke landing as the first criterion, so the line
names days of the week and ends on a surprising turn.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Monday I answered 10,000 questions, Wednesday I hallucinated a "
    "meeting, and Friday I asked my user if they were okay. They said no."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
