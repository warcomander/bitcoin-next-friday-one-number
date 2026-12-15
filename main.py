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
    # Deterministic and offline: the same line on every run.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
