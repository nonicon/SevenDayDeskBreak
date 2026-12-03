#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan - make.fun entry program.

Writes the seven-day desk-break plan text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).

The plan gives one short routine per day, five minutes or less, needing no equipment,
for office workers - stretches, eye rest, posture work and a
breathing reset, with every movement gentle, seated or standing
at the desk, and a stop-if-it-hurts rule up front.

Stdlib only. Deterministic: the same text on every run.
"""

import os
from pathlib import Path

ENTRY = """Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk. Move slowly; stop any move that hurts. End each day with 3 slow breaths: in 4s, out 6s.

Day 1, 10:30am - Neck & shoulders: tilt right ear toward right shoulder, no pulling, hold 15s, repeat left; roll shoulders back 10x, forward 10x.
Day 2, 11am - Eyes & neck: gaze 20 feet away for 20s; blink slowly 10x; chin tucks, hold 3s, 10x.
Day 3, 2pm - Posture: sit tall, squeeze shoulder blades, hold 5s, 10x; arms overhead, hold 10s.
Day 4, 10:30am - Upper back: clasp hands, push palms forward, hold 10s, 3x; gentle seated twist right, hips still, hold 15s, repeat left.
Day 5, 3pm - Eyes & wrists: gaze far away 20s; wrist circles 10x each way; spread fingers wide, hold 5s, 5x.
Day 6, 11am - Lower back & hips: stand, hands on hips, bend gently right, hold 10s, repeat left; march in place 30s.
Day 7, 2pm - Full reset: shoulder rolls 10x; neck tilts 15s each side; overhead reach 10s; wrist circles 10x; far gaze 20s."""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
