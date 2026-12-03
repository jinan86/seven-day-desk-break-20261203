#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os
import sys
from pathlib import Path

ENTRY = """Seven 5-minute desk breaks, no equipment. Sit tall, feet flat, move slowly.

Day 1, 10:00, 4 min: 1. Look 20 ft away 20 sec, blink 10x. 2. Ear to shoulder 15 sec/side. 3. Breathe in 4, out 6, x4.
Day 2, 11:00, 4 min: 1. Chin tuck 5 sec, x5. 2. Squeeze shoulder blades 5 sec, x5. 3. Reach arms up 10 sec, x2.
Day 3, 10:30, 4 min: 1. Breathe in 4, out 6, x4. 2. Wrist circles 5 each way. 3. Side bend 15 sec/side.
Day 4, 14:00, 4 min: 1. Look 20 ft away, blink 10x. 2. Shoulder rolls 5 each way. 3. Sit tall, palms down 10 sec, x2.
Day 5, 11:00, 4 min: 1. Chin tuck 5 sec, x5. 2. Hands behind back 10 sec, x2. 3. Breathe in 4, out 6, x4.
Day 6, 15:00, 4 min: 1. Look 20 ft away, blink 10x. 2. Ear to shoulder 15 sec/side. 3. Ankle circles 5 each way.
Day 7, 10:00, 5 min: 1. Shoulder rolls 5 each way. 2. Chin tuck 5 sec, x5. 3. Breathe in 4, out 6, x4. 4. Look 20 ft away, blink 10x.

Stop if anything hurts; keep every move slow and gentle."""


def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 1000) or not text.strip():
        print(
            f"gate failed: entry is {len(text)} characters",
            file=sys.stderr,
        )
        return 1
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
