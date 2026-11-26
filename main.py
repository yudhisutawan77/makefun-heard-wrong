"""Sorry, I Heard That Wrong -- make.fun entry.

Writes one line (<=140 chars) to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing them.
"""

import os
import sys

def build_apology():
    """Assemble the speaker's one-line apology from its three beats:
    the apology, the mishearing, and the damage already done."""
    heard = "'turn off the lights'"
    misheard = "'turn off the likes,'"
    fallout = "so I have unliked everything you have ever posted."
    return "Sorry, I heard %s as %s %s" % (heard, misheard, fallout)


def check_entry(text):
    """Gate mirror: 1-140 UTF-8 chars, not only whitespace."""
    chars = len(text)
    if not (1 <= chars <= 140):
        raise ValueError("entry is %d chars, must be 1-140" % chars)
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return chars


ENTRY = build_apology()


def resolve_output_path():
    """Pick where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    check_entry(ENTRY)
    path = resolve_output_path()
    try:
        write_entry(path, ENTRY)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        write_entry(fallback, ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
