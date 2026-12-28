# SPDX-License-Identifier: MIT
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
