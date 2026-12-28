"""Brown-Butter Towel-Stack Pancakes: one-line recipe entry.

Writes the single validated recipe line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

RECIPE = (
    "Mix 200g flour:240ml buttermilk, 15g sugar, 2 tsp baking powder, "
    "1/2 tsp soda, salt, 1 egg, 25g brown butter till lumpy, rest 10 min, "
    "fry at 180C, flip when bubbles pop and edges set; towel-stack."
)


def main() -> None:
    # Guard the contest limit: one line, at most 200 characters.
    assert 1 <= len(RECIPE) <= 200 and "\n" not in RECIPE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
