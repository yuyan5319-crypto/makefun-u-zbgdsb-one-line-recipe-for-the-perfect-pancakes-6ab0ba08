"""One-line pancake recipe entry: writes the single line to entry.txt."""

import os
import re

LINE = (
    "Mix 250g flour + 300ml buttermilk + 1 egg (5:6), 2 tsp baking powder "
    "and 1/2 tsp soda for the acid, rest 10 min, fry medium-low till "
    "bubbles pop and stay open, flip once, lace edges in brown butter."
)


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("line is empty")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} chars, over the 200 limit")
    if "\n" in line:
        raise ValueError("line must be a single line")
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"line has {sentences} sentences, want exactly 1")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back does not match the line written")
    check(written)


if __name__ == "__main__":
    main()
