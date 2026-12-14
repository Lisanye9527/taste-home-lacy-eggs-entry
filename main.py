"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

LINE = (
    "Mum's tomato egg noodles: fry the eggs in sizzling lard till the "
    "edges lace and crisp, then let the tomatoes slump in — she calls "
    "the lacy bits \"the part your father pretends not to fight for.\""
)


def main() -> None:
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
