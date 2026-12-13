"""Bitcoin Next Friday: One Number, One Reason.

Entry call: Bitcoin closes Friday 18 Dec at $50,940.

Reasoning
---------
Spot reference: BTC traded around $47,900 on 12-13 Dec 2026
(CoinDesk printed $47,901.69), rebounding from a capitulation
low near $40,800 on 5 Dec. That rebound says sellers are
exhausted, but spot alone gives no magnet for where price
settles into the Friday close.

The magnet is options positioning. Deribit's 18 Dec expiry
carries roughly $1.5B of open interest with max pain at
$52,000 and a put/call ratio of 0.76. As expiry approaches,
dealer delta-hedging flows tend to pin spot toward the strike
where option buyers lose the most, which here sits above
current spot. The pull is real but partial: spot rarely lands
exactly on max pain, and $50,940 splits the distance between
the $47,900 spot reference and the $52,000 pin, leaning
toward the pin because hedging pressure intensifies into
expiry week.

One number, one reason: $50,940, pulled up toward $52,000
max pain by dealer hedging into the $1.5B 18 Dec expiry.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes Friday 18 Dec at $50,940: Deribit's $1.5B "
    "18 Dec expiry has $52,000 max pain, so dealer hedging "
    "pulls spot up toward it."
)


def main() -> None:
    # Competition cap is 160 characters; fail loudly rather than
    # emit an entry that would be rejected for length.
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY, "entry must not have edge whitespace"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
