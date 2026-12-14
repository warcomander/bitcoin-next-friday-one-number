"""Write the single forecast line for the Bitcoin Next Friday entry."""

from pathlib import Path

# The call: Friday's BoJ hike to 1.50% lands on a market where whales
# already distributed 40,000 BTC into the bounce — no bid underneath.
FORECAST = (
    "Bitcoin ends Friday, Dec 18 at $45,612 because Friday's BoJ hike to "
    "1.50% hits a market where whales already distributed 40,000 BTC "
    "into the bounce."
)


def main() -> None:
    # Deterministic and offline: the same line on every run.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
