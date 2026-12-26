#!/usr/bin/env python3
"""Write a one-line pancake recipe to entry.txt."""

import os
import stat

# Final: concrete salt amount; rest before folding so the white stays airy.
LINE = (
    "Mix 120g flour:180ml buttermilk, 1 tsp baking powder, ½ tsp soda, "
    "¼ tsp salt, 1 yolk; rest 10 min, fold in soft-peak whipped white, "
    "fry buttered medium-low till bubbles pop, edges matte, flip once."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
