"""AI Stocks or Bitcoin: One Line, One Year Out — entry writer.

Why AI stocks, and why this line: the sampled field mostly argues
Bitcoin scarcity against an AI capex burden, so the burden itself is
the contested number. The big four hyperscalers guide to roughly
$730B of 2026 capex (Amazon ~$220B, Alphabet $195-205B, Microsoft
~$170B, Meta $135-145B, October 2026 guidance), which reads as a
bill until it is set against demand already signed: Microsoft
commercial RPO $677B, AWS backlog $578B and Google Cloud backlog
$561B at September 2026 sum to about $1.8T of contracted backlog.
So the capex is chasing pre-sold demand, not hope. Bitcoin's side
of the line is the mirror image: no backlog, no customers, only
the next buyer who must be persuaded. The final beat reinterprets
the two numbers as contract versus believer, which is the whole
macro call in one contrast. Both figures are consequences of a
dated mechanism (2026 guidance, Q3 2026 backlog disclosures), not
decoration, and neither side is hedged.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "AI stocks beat Bitcoin over the next 12 months: $730B of 2026 "
    "capex is chasing $1.8T of signed cloud backlog; Bitcoin still "
    "needs a new believer."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "AI stocks" not in text or "Bitcoin" not in text:
        raise ValueError("entry must name both AI stocks and Bitcoin")
    if "12 months" not in text:
        raise ValueError("entry must state the 12-month horizon")
    if not text.strip():
        raise ValueError("entry must not be blank")
    hedges = ("maybe", "might", "could go either", "on the other hand")
    if any(h in text.lower() for h in hedges):
        raise ValueError("entry must commit to a side, not hedge")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
