from pathlib import Path

# DEADLINE DETECTIVE: a time-loop murder mystery. You are the detective and
# the victim is you, years from now — every missed clue costs a year of life.
PITCH = "DEADLINE DETECTIVE: Solve murders where the victim is your future self, and every clue you miss erases a year of your life."

assert 1 <= len(PITCH) <= 140 and PITCH.strip() and "\n" not in PITCH and "\r" not in PITCH

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(PITCH, encoding="utf-8")
