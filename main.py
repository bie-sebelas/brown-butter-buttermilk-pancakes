"""Brown-Butter 1:1 Buttermilk Pancakes."""

import os
from pathlib import Path

ENTRY = (
    "Whisk 1c flour, 1tbsp sugar, 1tsp baking powder, 1/2tsp soda, "
    "pinch salt; fold in 1c buttermilk, 1 egg, 2tbsp browned butter, "
    "rest 15 min, then fry at 350F, flipping once popped bubbles stay open."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters, one line.
    assert 150 <= len(ENTRY.encode("utf-8")) <= 200, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    for beat in ("1c flour", "1c buttermilk", "rest 15 min", "350F"):
        assert beat in ENTRY, beat
    assert "\n" not in ENTRY, "recipe must stay one line"
    # Cookable order: dry, wet, rest, heat, flip cue last; the 1:1
    # flour-to-buttermilk ratio must survive any future edit.
    assert ENTRY.index("flour") < ENTRY.index("buttermilk") < ENTRY.index("rest")
    assert ENTRY.endswith("stay open.")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
