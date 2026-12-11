"""Tides on Time — make.fun entry for One Line: The Moon's Review of Earth.

Writes one line (103 characters) to /output/entry.txt:
the Moon, after four billion years of tides on time, answering the
songs that call it lonely — it was working.
"""

import os

LINE = "Four billion years of tides on time, and your review of me is a song about being lonely. I was working."

# Gate: the entry must be 1..140 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
