"""One-line review of my own life in 2026.

Draft candidates:
1. 2026: a year so well planned that the plans are still in a drawer,
   waiting for a better year to deserve them.
2. A slow-burn drama where the hero kept buying planners to organize
   a life that mostly happened while he was looking for his charger.
3. Two stars: the plot was mostly errands, but the snacks carried it.

Candidate 2 has the critic voice and a concrete charger detail;
candidate 1 is vague and candidate 3 could describe any year.

Revision: candidate 2 lacked dated specifics, so the final line
opens like a star rating, adds three planners and a resolution
broken by January 3rd, and keeps the charger hunt as the finale.
"""

import os
from pathlib import Path

LINE = (
    "Five stars for suspense: in 2026 I bought three planners, broke "
    "my resolution by January 3rd, and still spent the finale looking "
    "for my charger."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
