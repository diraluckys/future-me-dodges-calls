#!/usr/bin/env python3
"""Write the one-line entry for the forgotten-birthday excuse bounty.

The excuse never denies forgetting; it reassigns the blame to a
future self who was trusted with remembering and has gone missing,
which leaves the cake downgraded to a strongly worded promise.
"""

import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday — I outsourced remembering it to "
    "future me, and he's been dodging my calls all week, so your "
    "cake is currently just a strongly worded promise."
)


# Construction note: "strongly worded promise" downgrades the missing
# cake into paperwork, which is the concrete, repeatable image the
# excuse lands on instead of a generic apology.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
