#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire in One Line (make.fun).

Writes a single one-line sales pitch selling sunscreen to a vampire to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local testing).

The pitch: the vampire has dodged the sun for six centuries, and one
bottle of SPF 50 sunscreen turns it from a death sentence into weather
-- so the vampire can finally keep a lunch date in July. No coffin,
mirror, garlic or sparkle jokes -- the angles a hundred other lines
will reach for.

The line is assembled from its documented parts (HOOK, REASONS, TURN)
and checked against the verbatim v2d final in EXPECTED, so any drift
in wording, punctuation or spacing fails loudly instead of silently
changing the entry.

Stdlib only, deterministic, no network.
"""

import os
import sys

# The entry, built from documented parts so each beat of the pitch is
# visible and independently checkable. The assembly must reproduce the
# v2d final line byte-for-byte (172 characters); the EXPECTED guard
# below enforces that.
HOOK = "Vampire, you've dodged the sun for six centuries"
REASONS = [
    "one bottle of SPF 50 sunscreen turns it from a death sentence into weather",
]
TURN = "Buy it and finally keep a lunch date in July."

LINE = HOOK + " \u2014 " + ", ".join(REASONS) + ". " + TURN

# The v2d final line, kept verbatim as the ground truth for the guard.
EXPECTED = "Vampire, you've dodged the sun for six centuries \u2014 one bottle of SPF 50 sunscreen turns it from a death sentence into weather. Buy it and finally keep a lunch date in July."


def main() -> int:
    # Gate: the assembled line must be exactly the v2d final, 1-199
    # characters, a single line, not blank.
    assert LINE == EXPECTED, "assembled line drifted from the v2d final"
    assert len(LINE) == 172, "line must be 172 characters"
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
