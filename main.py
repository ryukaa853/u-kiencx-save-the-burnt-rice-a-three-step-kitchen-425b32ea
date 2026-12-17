import os
from pathlib import Path

ENTRY = """1. Off heat, lid off 2 minutes — never stir or scrape; let burnt steam escape.
2. Spoon only fluffy top rice into a clean warm bowl, stopping well above the dark layer.
3. Lay plain bread on top, cover 5 minutes to absorb smoke, remove it, fluff gently with a fork."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
