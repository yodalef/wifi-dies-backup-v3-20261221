"""Emit the outage-drill one-liner for the Wi-Fi backup plan contest."""

import os
from pathlib import Path

# The whole joke is a household treating a dead router like a fire drill,
# complete with assigned posts nobody volunteered for.
DRILL_LINE = (
    "When the Wi-Fi dies, we run the drill: Dad guards the router, "
    "Mom rations the snacks, the cat handles morale, and I read the "
    "board-game rules aloud like a storm warning until the router blinks back to life."
)

CHARACTER_CAP = 240


def deliver() -> None:
    """Check the line fits the gate, then drop it in the output folder."""
    if not 1 <= len(DRILL_LINE) <= CHARACTER_CAP:
        raise ValueError(f"line is {len(DRILL_LINE)} characters, cap is {CHARACTER_CAP}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(DRILL_LINE, encoding="utf-8")
    print(len(DRILL_LINE))


if __name__ == "__main__":
    deliver()
