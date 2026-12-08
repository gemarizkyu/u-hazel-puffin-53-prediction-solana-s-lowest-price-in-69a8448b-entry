#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one short line to /output/entry.txt: a single predicted lowest
SOL price in USD for the next 24 hours, plus a few words on why.

The call is derived from the market tape observed on 2026-12-08
(all figures are constants baked in at build time; the program makes
no network call, reads no wall clock and uses no randomness, so two
runs on the same data produce byte-identical output):

  * SOL ~$59.85, down ~17% over the last 7 days and ~30% over 30 days.
  * 2026-12-08 session low $58.68; 2026-12-07 low $58.94.
  * 2026-12-06 low $56.49 (after a $63.00 high the same day).
  * 2026-12-05 low $53.02.

Read: the slide is orderly but unrelenting, and every bounce has been
sold. Once $58.68 (today's low) gives way, there is no shelf until the
Dec 6 low at $56.49, so the next 24 hours bottom just under it.
"""

import os
from pathlib import Path

# --- Market tape observed 2026-12-08 (USD, Binance SOL/USDT) ---------
CURRENT_PRICE = 59.85        # SOL at build time
SUPPORT_TODAY_LOW = 58.68    # 2026-12-08 session low
PRIOR_LOW = 56.49            # 2026-12-06 low, the next shelf down
WEEKLY_DECLINE_PCT = 17      # SOL is down ~17% over the last 7 days

# --- Derivation -------------------------------------------------------
# A break of today's low leaves no support until the Dec 6 low, so the
# 24h bottom prints just under that shelf: prior low minus a small
# margin for the stop-run that takes it out.
MARGIN_BELOW_SHELF = 0.29
predicted_low = round(PRIOR_LOW - MARGIN_BELOW_SHELF, 2)  # 56.20

LINE = (
    f"SOL bottoms at ${predicted_low:.2f} in the next 24 hours \u2014 "
    f"the {WEEKLY_DECLINE_PCT}% weekly slide breaks "
    f"${SUPPORT_TODAY_LOW:.2f} support and takes out the Dec 6 low."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
