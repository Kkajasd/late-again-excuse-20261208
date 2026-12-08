#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, plausible excuse for arriving late to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

EXCUSE = "I got stuck behind a funeral procession, and it felt rude to overtake the dead."

# The joke: a traffic excuse twisted by politeness — being stuck is ordinary,
# but refusing to overtake out of respect for the dead is the sharp turn.
# One sentence, no setup wasted, lands before the listener's patience runs out.


def main():
    # Gate: /output/entry.txt must be UTF-8, 1-140 chars, exactly one sentence.
    assert 1 <= len(EXCUSE) <= 140, f"entry length {len(EXCUSE)} out of range"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
