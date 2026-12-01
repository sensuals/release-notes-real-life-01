"""Release Notes From Real Life entry.

Writes one changelog line (1-160 characters) for an everyday habit
to entry.txt in the output directory.
"""

import os

ENTRY = (
    "v9.4.1: Fixed the fridge door closing by itself. "
    "Known issue: it still opens at 2 a.m. for a man looking for answers "
    "in the leftover rice."
)

MAX_CHARS = 160


def render() -> str:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = render()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
