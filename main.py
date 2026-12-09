"""Describe Your Cat in One Line — entry program.

Writes a single line describing one very particular cat to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The line must be
one line, UTF-8, 1-200 characters, and not only whitespace.
"""

import os
import stat

MAX_CHARS = 200

LINE = (
    "My cat has stolen the same red hair tie 214 times; "
    "I found all 214 behind the fridge, arranged in a perfect circle, "
    "and he was sitting in the middle."
)


def validate_line(text: str) -> bytes:
    """Return the line as UTF-8 bytes, or raise if it breaks the gate.

    The gate is strict: one line, 1-200 characters, not only whitespace.
    A trailing newline would count as a second line, so none is added.
    """
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not cleaned.strip():
        raise ValueError("entry must not be only whitespace")
    return cleaned.encode("utf-8")


def main() -> None:
    payload = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
