"""Write the single forecast line for the Bitcoin Next Friday entry."""

from pathlib import Path

# The call: an exact Friday price, held down by the post-Fed ETF exit.
FORECAST = (
    "Bitcoin ends Friday, Dec 18 at $46,842 because ETF buyers pulled "
    "$238M in two sessions after the Fed hike, leaving no bid under "
    "the $51k rejection."
)


def main() -> None:
    # Deterministic and offline: the same line on every run.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
