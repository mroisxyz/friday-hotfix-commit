"""Write the entry line to entry.txt."""

import os

ENTRY = "fix: checkout 500 on empty cart; bad flag rolled back, prod green at 5:07"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
