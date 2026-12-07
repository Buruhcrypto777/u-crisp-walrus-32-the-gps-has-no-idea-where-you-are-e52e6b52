"""Entry for the make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt. Pure Python 3.13 standard library,
deterministic, no network, no files read.
"""

import os

JOKE = "In 100 metres, turn left where there is no road. Trust me, I have done this before."
MAX_CHARS = 200
DEFAULT_OUTPUT_DIR = "/output"


def joke_line():
    return JOKE


def output_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(output_dir, "entry.txt")


def main():
    line = joke_line()
    line_len = len(line)
    if not line.strip() or line_len > MAX_CHARS:
        raise ValueError("joke line must be 1-200 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
