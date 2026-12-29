"""Monday excuse entry: writes the one line to entry.txt.

Three lived-in disasters stack up, then the turn reframes lateness as
Monday's serving order — the whole joke lands in one breath.
"""
import os

LINE = (
    "Monday ate my alarm, hid my keys in yesterday's jeans, and left my "
    "coffee cold—I'm not late, I'm just arriving in the order Monday "
    "served me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
