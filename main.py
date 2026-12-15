"""Write the single forecast line for the Bitcoin Next Friday entry."""

from pathlib import Path

# The call: a $463M liquidation cascade, 85% longs, just broke $46,000
# with no spot bid underneath to catch it.
FORECAST = (
    "Bitcoin ends Friday, Dec 18 at $44,386 because $463M of "
    "liquidations, 85% longs, just broke $46,000 with no spot bid "
    "underneath to catch it."
)


def main() -> None:
    # Guard the gate: one line, inside the character cap, never blank.
    assert FORECAST.strip() and len(FORECAST) <= 160
    assert "\n" not in FORECAST
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
