#!/usr/bin/env python3
"""One line said to an alarm clock, written to entry.txt."""

# Draft notes (alarm-clock line, Dec 27):
# 1. Nine minutes, not a round five: that odd snooze interval is the number
#    anyone who has tapped snooze knows by heart at 6:40 in the morning.
# 2. "Please, that's it" is the first lie; the speaker will ask again, and
#    pleading makes the clock a person who might be talked into mercy.
# 3. No breakfast is the classic payment offered half asleep, a real
#    sacrifice traded for minutes that will not feel like rest anyway.
# 4. A three-minute shower is snooze math that never survives hot water,
#    shampoo, and standing still under it doing absolutely nothing.
# 5. Tomorrow-me carries the debt, the scapegoat who supposedly goes to
#    bed early and fixes a schedule tonight-me keeps cheerfully breaking.
# 6. Ending on "I swear" seals the bargain with a promise nobody believes,
#    least of all the person making it with one eye still shut.
# 7. Fragments keep the voice groggy; a polished sentence would sound
#    awake and rehearsed, and no threat to smash the clock is needed.
# 8. Every clause is countable (nine, no breakfast, three) so the panic
#    reads as bad arithmetic, checked to sit well inside the 160 gate.

import os
from pathlib import Path

LINE = (
    "Nine minutes, please, that's it — no breakfast, three-minute shower, "
    "and tomorrow-me goes to bed early, I swear."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
