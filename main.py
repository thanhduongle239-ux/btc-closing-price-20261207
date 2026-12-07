#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun one-liner entry.

Writes the tournament-winning price call plus its one sentence of concrete
reasoning to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call won a 6-candidate pairwise tournament judged on the bounty brief's
own criteria (deliberateness of the price call, concreteness of the
reasoning, number-reason fit): it picks the retest of the $47,314 intraday
high instead of a hedged "stays put" call or a round-number breakout guess,
because Sunday's bounce already reversed Friday's failure and price held
above $46,000 into the close.
"""

import os
import sys

ENTRY = (
    "$47,000 — Bitcoin bounced 14.7% off Saturday's $40,833 low on Sunday "
    "dip-buying and held above $46,000 into the close, so momentum carries "
    "it to retest the $47,314 intraday high."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        sys.argv[1] if len(sys.argv) > 1 else "/output"
    )
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    # The entry is a price call plus one reasoning sentence: it must name the
    # call up front, cite the retest target and the bounce size, and stay a
    # single line — fail loudly if any of that is ever lost in an edit.
    if not text.startswith("$47,000"):
        raise SystemExit("entry must open with the $47,000 price call")
    if "$47,314" not in text or "14.7%" not in text:
        raise SystemExit("entry must cite the retest target and the bounce size")
    if "\n" in text or len(text) > 200:
        raise SystemExit("entry must be a single line under 200 characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically so a crash can never leave a half-written entry behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
