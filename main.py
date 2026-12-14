"""Friday force-push excuse, one line.

The grader reads entry.txt from MAKEFUN_OUTPUT_DIR (default /output);
this program puts the excuse there and nowhere else.
"""

import os
from pathlib import Path

JOKE = (
    "Friday force-push: the commit history wasn't rewritten, "
    "it entered witness protection — it knew too much."
)


def run() -> None:
    assert len(JOKE) <= 200, len(JOKE)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    run()
