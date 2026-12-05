#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Deterministic, no network, no reads outside this repo.
Writes the plan text to $OUTPUT_PATH, or /output/entry.txt.
"""

import os

PLAN = """7-Day Desk-Break Plan: 5 min a day, no equipment, at your desk. Move slowly, sit tall, stop if anything hurts.

Mon 10:30 Neck & shoulders: ear-to-shoulder tilt 10s each side x2; shoulder rolls 5 forward, 5 back; chin tucks 5s x3.
Tue 11:00 Eyes & breath: gaze 20 ft away 20s x3; slow blinks x10; breathe in 4s, out 6s x5.
Wed 14:30 Back & posture: seated, hands on knees, arch then round spine gently, 5s each x4; stand, reach overhead 10s x2.
Thu 10:30 Wrists & hands: wrist circles 5 each way; spread fingers 5s x3; shake hands 10s.
Fri 15:00 Legs & hips: stand, march in place 30s; calf raises x10 slow; seated knee lifts x5 each side.
Sat 09:30 Full reset: 1 min Mon tilts + 1 min Tue breathing + 1 min Wed arch; end with 20s eye rest.
Sun 16:00 Rest & reset: 5 slow breaths (in 4s, out 6s); gaze far away 20s x3; shoulder rolls 5 each way. Repeat next week.

Daily finish: 20s looking far away + 3 slow breaths (in 4s, out 6s)."""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
