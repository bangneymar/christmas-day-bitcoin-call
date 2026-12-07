"""Christmas Day Bitcoin Call: write the forecast to /output/entry.txt."""

from pathlib import Path

CRASH = (
    "Bitcoin trades near $46,900 on 7 December after falling from above "
    "$61,000 to $40,782 on 6 December, down over 32% to the lowest since "
    "January 2024. The trigger was a quantum-security scare; the damage was "
    "leverage, with $3.62 billion liquidated Friday and $4.34 billion "
    "Saturday, mostly longs. The 14-day RSI hit 13.2 on 6 December, extreme "
    "oversold, and funding sits near neutral."
)

FLOWS = (
    " Yet US spot ETFs lost about $1.25 billion in two sessions across "
    "twelve straight outflow days, so spot demand has not returned. Supply "
    "is capped at 21 million, 20.12 million mined since the April 2024 "
    "halving."
)

CALL = (
    " Call: Bitcoin closes Christmas Day 2026 at $52,000, range "
    "$44,000-$58,000, confidence 55%. Wrong if ETF outflows run past "
    "12 December or a daily close breaks $40,782."
)

ENTRY = CRASH + FLOWS + CALL


def write_entry(text: str) -> Path:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
