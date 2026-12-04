#!/usr/bin/env python3
"""One-sentence office joke for the make.fun Office Joke-Off bounty.

Writes a single original office-life joke (one sentence, under 200
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

JOKE = (
    "The office printer only jams when the deadline is five minutes away, "
    "which is why I now submit my resignation to it instead of HR."
)


def main() -> None:
    # Gate: exactly one sentence, under 200 characters.
    assert JOKE.count(".") == 1 and JOKE.endswith(".")
    assert len(JOKE) < 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
