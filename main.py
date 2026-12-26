#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes — make.fun entry.

Pure Python standard library, no network. Writes one sentence
(<= 200 chars, verified locally) deterministically to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "Whisk 2 cups flour, 2 tsp baking powder, sugar and salt into 1 1/2 cups "
    "buttermilk, an egg and melted butter; rest 10 minutes, ladle onto a "
    "hot buttered pan, flip when bubbles pop, serve tall."
)


def main() -> int:
    assert len(LINE) <= 200 and LINE.count(".") == 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
