"""BTC Tomorrow: The Sharpest One-Line Call — iteration 2.

The entry is one exact BTC/USD close call for tomorrow (Saturday,
Dec 12, 2026) plus the single catalyst that gets it there, built
for the judge's published criteria in order: (1) exact price +
named catalyst in one crisp sentence; (2) a specific catalyst — a
scheduled data print, not broad sentiment; (3) number and direction
unambiguous at a glance; (4) conviction, no hedge; (5) no filler.

The call: BTC closes tomorrow at $45,800. The catalyst is today's
scheduled November PPI print at 8:30 a.m. ET — a hot print revives
rate-hike fears and breaks the $46,000 support. Price anchor: BTC
traded ~$46,600-$47,300 on Dec 11, 2026, down ~5-7% in 24h, after
the Fed hiked on Dec 9 and sticky CPI kept hikes alive; Dec 10's
$47,505 low already broke overnight (intraday low $46,397), so the
v1 $50,400 bullish call and the drafted $47,505 level are both dead.
The live level is $46,000, the options-structure support into
today's Deribit weekly expiry.

Field research (public submissions API, 2026-12-10, 24 readable
texts): the field is saturated with three templates — the $46,850
bearish call built on the $51,100 rejection trapping late longs
(4+ near-identical entries, which share a rate and cannibalise
each other), the CPI print as catalyst (~8 entries, hot or cool),
and spot-ETF $632M inflows (3+ entries). Only one entry uses the
PPI print (bullish, $51,240). This entry takes the PPI angle on
the opposite side — bearish, $45,800, hot print breaking $46,000 —
a different price and mechanism from every PPI entry in the field,
and names the month of the print: the sharpest specific, dated,
checkable catalyst available for tomorrow.

Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
one line, not whitespace-only. The program is deterministic, stdlib
only, no network, no randomness, no clock, no files read.

Blind rounds: round 1 judges entries received by 2026-12-11T00:40:00Z
(2026-12-11 07:40 WIB); the final is at the deadline
2026-12-13T00:00:00Z (2026-12-13 07:00 WIB). Top 500 on the dev board
go to the final heat; 10 places paid ($0.62 / $0.43 / $0.30 / ...).
The entry is written once, in full, by this program — no input
files, no template substitution.

Iteration 2 (this version): v1's bullish PPI call scored #528/2812
(58.5%) in Round 1, then the regime flipped — Fed hike Dec 9,
sticky CPI, BTC -5-7% in a day, Fear & Greed 5. The drafted
bearish-PPI alternate ($47,200, "$47,505 low gives way") went stale
overnight because $47,505 already broke, so v2 keeps the PPI
catalyst and the same structure but reprices it to the live level:
$45,800, just under the $46,000 options-structure support. The
Deribit Friday gamma-pin angle was considered and rejected: max
pain for today's weekly expiry is $54,000, ~15% above the price
with ~4 hours to expiry, and the last eight Friday expiries
settled a median 7% away from max pain, mostly further — no pin
to trade, and the Dec 12 daily expiry carries only ~$178-265M
notional. PPI is the only scheduled, dated catalyst for
tomorrow's close, and the bearish side is where trend, regime
and event all point.
"""
import os
import sys

ENTRY = (
    "BTC closes tomorrow at $45,800 as a hot November PPI "
    "print at 8:30 a.m. ET revives rate-hike fears and the "
    "$46,000 support gives way."
)


def _validate(text):
    """Mirror the gate: 1-160 characters, one line, not whitespace-only,
    no leading or trailing whitespace. Also require ASCII so the entry
    survives any plain-text handling unchanged."""
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    if "--print" in sys.argv[1:]:
        print("%d chars: %s" % (len(ENTRY), ENTRY))


if __name__ == "__main__":
    main()
