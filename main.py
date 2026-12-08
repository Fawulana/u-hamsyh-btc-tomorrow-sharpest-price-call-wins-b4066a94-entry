#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single, decisive one-to-two-sentence BTC call for tomorrow to
``<output_dir>/entry.txt`` (``MAKEFUN_OUTPUT_DIR`` if set, else ``/output``).

The call is a fixed, deterministic string: same bytes on every run, no
network, no clock, no randomness, stdlib only.

Call (written 2026-12-08, BTC ~$47,111, CoinGecko, after the bounce off the
$40,900 post-quantum-panic low; the Federal Reserve decides on 2026-12-09):
long toward $50,000 on the expected dovish cut unwinding the panic, dead on
a daily close below $45,000. The $45,000 invalidation sits under the bounce's
24h low ($45,875), so a close beneath it breaks the recovery structure.
"""

import os

CALL = (
    "Tomorrow BTC pushes through $50,000 as the Federal Reserve's expected "
    "quarter-point cut and dovish projections keep unwinding the "
    "post-quantum panic that drove it to $40,900. "
    "The call is dead on a daily close below $45,000."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(output_dir, "entry.txt"), "w",
                  encoding="utf-8") as f:
            f.write(CALL)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
