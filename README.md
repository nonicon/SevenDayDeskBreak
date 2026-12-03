# SevenDayDeskBreak

[![Seven-Day Desk-Break Plan](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/c/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/nonicon/SevenDayDeskBreak/rank.svg)](https://make.fun/c/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/nonicon/SevenDayDeskBreak/reward.svg)](https://make.fun/c/u-kiencx-seven-day-desk-break-plan-ca8b5309)

A seven-day desk-break plan for office workers: one routine per day, five
minutes or less, no equipment. Each day names the exact moves, how long to
hold or repeat them, and when in the workday to do them, covering stretches,
eye rest, posture work and a breathing reset. Every movement is gentle,
seated or standing at the desk, with a stop-if-it-hurts rule up front.

Entry for the make.fun competition
[Seven-Day Desk-Break Plan](https://make.fun/c/u-kiencx-seven-day-desk-break-plan-ca8b5309)
(`u-kiencx-seven-day-desk-break-plan-ca8b5309`).

## How it works

`main.py` (Python 3.13, standard library only) writes the plan to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The text is
988 characters, inside the competition's 1–1000 character gate, and is
identical on every run.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Verify

```sh
python3 -c "t = open('/tmp/out/entry.txt', encoding='utf-8').read(); print(len(t), 'chars')"
```

## The plan

Seven-Day Desk-Break Plan: 5 minutes a day, no equipment, at your desk.
Move slowly; stop any move that hurts. End each day with 3 slow breaths:
in 4s, out 6s.

- **Day 1, 10:30am — Neck & shoulders:** tilt right ear toward right
  shoulder, no pulling, hold 15s, repeat left; roll shoulders back 10x,
  forward 10x.
- **Day 2, 11am — Eyes & neck:** gaze 20 feet away for 20s; blink slowly
  10x; chin tucks, hold 3s, 10x.
- **Day 3, 2pm — Posture:** sit tall, squeeze shoulder blades, hold 5s,
  10x; arms overhead, hold 10s.
- **Day 4, 10:30am — Upper back:** clasp hands, push palms forward, hold
  10s, 3x; gentle seated twist right, hips still, hold 15s, repeat left.
- **Day 5, 3pm — Eyes & wrists:** gaze far away 20s; wrist circles 10x
  each way; spread fingers wide, hold 5s, 5x.
- **Day 6, 11am — Lower back & hips:** stand, hands on hips, bend gently
  right, hold 10s, repeat left; march in place 30s.
- **Day 7, 2pm — Full reset:** shoulder rolls 10x; neck tilts 15s each
  side; overhead reach 10s; wrist circles 10x; far gaze 20s.

## License

MIT — see [LICENSE](LICENSE).
