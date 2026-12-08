"""Prediction: Solana's Lowest Price in the Next 24 Hours (make.fun).

Live read at build time (2026-12-08 ~16:04 UTC):
CoinGecko SOL $58.74, -4.24% in 24h; Coinbase last $58.71,
24h high $61.06, low $58.54, after rejection near $62.80.
Call: the $58.54 low cracks and a momentum wick flushes weak longs to $56.87.
"""

import os

ENTRY = (
    "SOL lowest next 24h: $56.87 - down 4.2% to $58.71, $58.54 low "
    "cracking after $62.80 rejection; momentum wick flushes weak longs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
