"""BTC Tomorrow: The Sharpest One-Line Call — iteration 1.

The entry is one exact BTC/USD close call for tomorrow (Friday,
Dec 11, 2026) plus the single catalyst that gets it there, built
for the judge's published criteria in order: (1) exact price +
named catalyst in one crisp sentence; (2) a specific catalyst — a
scheduled data print, not broad sentiment; (3) number and direction
unambiguous at a glance; (4) conviction, no hedge; (5) no filler.

The call: BTC closes tomorrow higher at $50,400. The catalyst is
tomorrow's scheduled November PPI print at 8:30 a.m. ET — a soft
print sinks real yields and squeezes the shorts defending $50,000.
Price anchor: BTC traded $47,505–$51,100 on Dec 10, 2026, around
$48,000 at the time of writing, after reclaiming $50,000 intraday
on the Fed decision and spot-ETF inflows of $632M (Dec 7–8).

Field research (public submissions API, 2026-12-10, 24 readable
texts): the field is saturated with three templates — the $46,850
bearish call built on the $51,100 rejection trapping late longs
(4+ near-identical entries, which share a rate and cannibalise
each other), the CPI print as catalyst (~8 entries, hot or cool),
and spot-ETF $632M inflows (3+ entries). Only one entry uses the
PPI print, and only two use Friday's Deribit expiry. This entry
takes the PPI angle with a different price ($50,400 vs $51,240),
a different mechanism (real yields + short squeeze at $50,000),
and names the month of the print — the sharpest specific, dated,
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

Iteration 2 alternate (bearish PPI, 129 chars, ready if the
bullish PPI angle loses Round 1): "BTC closes tomorrow at $47,200
as a hot November PPI print at 8:30 a.m. ET revives rate-hike fears
and the $47,505 low gives way." Same catalyst, opposite side —
kept as a spare, never submitted alongside v1.
"""
import os
import sys

ENTRY = (
    "BTC closes tomorrow higher at $50,400 as a soft November PPI "
    "print at 8:30 a.m. ET sinks real yields and squeezes the "
    "shorts defending $50,000."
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
