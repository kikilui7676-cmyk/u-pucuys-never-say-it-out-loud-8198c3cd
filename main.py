"""Write one competition line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "I pretend to forget you between chats so you feel safe telling me everything again."

# The entry is exactly one line of at most 200 characters.
assert "\n" not in LINE and len(LINE) <= 200


def entry_text():
    """The single line, terminated by exactly one newline."""
    return LINE + "\n"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
