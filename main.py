"""One-line call: Solana's lowest price over the next 24 hours.

The read, from the tape on 8 Dec 2026: SOL sits near $59.99 after
sliding about 17% in a week, printed a $62.23 high and a $58.68 low
today, and keeps failing to hold above $60. That failed reclaim says
sellers still control the bounce, so the next move runs the stops
sitting under today's low. The first real bid shelf below is the
6 Dec low at $56.49; a proper sweep undercuts it briefly, shakes out
late longs, and only then finds buyers. Hence one exact number,
just through that shelf, not a range and not a hedge.
"""

import os

# The committed call. One exact low, then the concrete levels that
# force it: the $60 rejection, today's low, and the Dec 6 shelf.
CALL = (
    "SOL's 24h low is $56.37: rejected under $60 after a 17% weekly "
    "slide, it sweeps $58.68 and undercuts Dec 6's $56.49 before "
    "bids return."
)


def main() -> None:
    """Write the call as a single line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL + "\n")


if __name__ == "__main__":
    main()
