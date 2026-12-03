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

MAX_CHARS = 1000


def validate_entry(text: str) -> str | None:
    """Return an error message if the entry fails a gate, else None."""
    if not text.strip():
        return "gate failed: entry is blank"
    if not 1 <= len(text) <= MAX_CHARS:
        return f"gate failed: entry is {len(text)} characters"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate failed: entry is not valid UTF-8 ({exc})"
    return None


def write_entry(out_dir: Path, text: str) -> Path:
    """Write the entry text as UTF-8 to entry.txt inside out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    return path


def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    text = ENTRY
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    try:
        path = write_entry(out_dir, text)
    except (OSError, UnicodeEncodeError) as exc:
        print(f"gate failed: could not write entry.txt ({exc})", file=sys.stderr)
        return 1
    # Verify the written file round-trips byte-identically.
    try:
        if path.read_text(encoding="utf-8") != text:
            print("gate failed: entry.txt does not match entry", file=sys.stderr)
            return 1
    except (OSError, UnicodeDecodeError) as exc:
        print(f"gate failed: could not read back entry.txt ({exc})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
