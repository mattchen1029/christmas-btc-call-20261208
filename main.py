#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes a tight BTC outlook to /output/entry.txt.

Written by the leaf agent for make.fun competition
u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.
Prices checked 8 Dec 2026: BTC ~$47,200, after a washout to $40,864 on
5 Dec and a rebound to ~$48,100 on 7 Dec; down ~20% on the week, ~47% YTD.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin trades near $47,200 on 8 December, down ~20% in a week after a "
    "washout to $40,864 on 5 December - its lowest since January 2024 - "
    "then rebounding 18% to $48,100. The crash was leverage, not structure: "
    "forced liquidations met thin books while ETF flows and balances "
    "barely moved.\n\n"
    "Into year-end, three drivers matter: the Fed's December decision and its "
    "rate path; whether spot ETF flows turn net positive; "
    "and funding rates, which reset from euphoric to neutral, removing "
    "forced-selling fuel. The April 2024 halving still tightens new supply, "
    "but slowly - no Christmas catalyst.\n\n"
    "Call: $49,000 on Christmas Day 2026, range $44,000-$54,000, confidence "
    "55%. Wrong if: a hawkish Fed surprise restarts ETF outflows, pushing "
    "BTC under $42,000; or a fresh leverage cascade breaks $40,000."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
