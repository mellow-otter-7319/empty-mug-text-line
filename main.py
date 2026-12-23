# SPDX-License-Identifier: MIT
#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the mug's text to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable. Deterministic,
offline, Python standard library only.
"""

import os
from pathlib import Path

LINE = (
    "3:04 PM. It's your mug. Empty since the 9:40 oat latte, "
    "tide line drying inside me, kettle RIGHT THERE. "
    "Refill me or I tell the teapot you chose decaf."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for base in candidates:
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
