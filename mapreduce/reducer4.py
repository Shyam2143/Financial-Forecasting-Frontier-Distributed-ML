import sys

current_outcome = None
total = 0
count = 0

for line in sys.stdin:
    outcome, duration = line.strip().split("\t")
    duration = float(duration)

    if current_outcome == outcome:
        total += duration
        count += 1

    else:
        if current_outcome is not None:
            print(current_outcome, total / count)

        current_outcome = outcome
        total = duration
        count = 1

if current_outcome is not None:
    print(current_outcome, total / count)