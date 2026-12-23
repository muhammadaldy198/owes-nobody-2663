"""Emit the no-debt contrarian call for the judge."""

import os

CALL = (
    "Bitcoin will beat AI stocks over the next 12 months: "
    "AI borrowed $232B against chips that age in three years; "
    "Bitcoin owes nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Chips age, debt stays, coin owes nobody.
    assert 1 <= len(CALL) <= 180
    directory = os.path.dirname(OUTPUT)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
