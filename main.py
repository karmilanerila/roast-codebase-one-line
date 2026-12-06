"""One Line, No Mercy: Roast Your Codebase.

Writes a single-sentence roast of a messy codebase to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (or ``/output/entry.txt``).

The roast names one specific, real flaw -- a function called
``temp_fix`` that has lived in production through three rewrites,
two layoffs and one acquisition -- and lands its punchline on the
same sentence: it now has more tenure than the CTO.

The program is deterministic, standard-library only, and writes
its output directly with ``open("wb")``.
"""

import os

ROAST = (
    "I found a function called temp_fix in production that has "
    "survived three rewrites, two layoffs, and one acquisition "
    "\u2014 it now has more tenure than the CTO."
)

MAX_CHARS = 180


def _check(line):
    """Refuse anything that breaks the competition's one-line rule."""
    text = line.strip()
    if not text:
        raise ValueError("roast must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("roast is %d chars, over the 180 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line")
    # One sentence only: a second sentence can hide behind any
    # terminal mark, not just a period.
    terminals = text.count(".") + text.count("?") + text.count("!")
    if terminals > 1:
        raise ValueError("roast must be a single sentence")
    return text


def main():
    line = _check(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    # Confirm the bytes on disk are exactly the checked line.
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise ValueError("entry.txt on disk differs from the checked roast")


if __name__ == "__main__":
    main()
