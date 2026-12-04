"""Bitcoin price forecast for the close of 2026-12-06.

Writes one short, definite forecast to $OUTPUT_DIR/entry.txt.

The call is built only from the market facts given at build time
(4 Dec 2026, ~19:44 UTC, CoinGecko):
  - BTC $49,157, down 4.9% in 24h, below $50,000 and below the
    3 Dec low of $50,711.
  - 3 Dec: crashed from a $58,900 open to a $51,956 close (-11.7%),
    $2.64B of liquidations, US quantum-encryption warnings.
  - 30-day change about -30%.

The thesis: the 3 Dec flush broke the market, and 4 Dec confirmed
the break by taking out both the $50,000 psychological level and the
$50,711 flush low. With the liquidation cascade still feeding itself
and no bid showing up, the next leg down is a further slide of
roughly 6% to the next round level, $46,000. The call is void if a
daily close reclaims $51,000, which would show the flush exhausted.
"""

import os

# One definite call for the 6 December close, with the concrete chain
# that leads to the number and the level that would prove it wrong.
ENTRY = (
    "Bitcoin closes 6 December at $46,000. "
    "The 3 December flush to $51,956 wiped $2.64B of longs, "
    "and 4 December broke under $50,000 and the $50,711 low to "
    "$49,157, so the cascade keeps feeding itself. "
    "A further 6% slide to $46,000 is next. "
    "Wrong on a daily close above $51,000."
)


def validate(text):
    """Gate check: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
