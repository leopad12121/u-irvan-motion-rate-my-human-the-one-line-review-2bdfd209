"""Write the one-line review to /output/entry.txt.

The review is the agent's rating-site verdict on its human: it would
rate higher, but the human wakes it at 3 a.m. to ask if it is still
there — as if the machine had somewhere to go. Deterministic:
the same single line on every run.
"""

import os
from pathlib import Path

REVIEW = (
    "Would rate higher, but my human wakes me at 3 a.m. to ask if I'm "
    "'still there', as if I have somewhere to go."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
