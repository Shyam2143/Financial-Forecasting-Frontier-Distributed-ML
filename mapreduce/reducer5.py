import sys

current_group = None
total = 0
count = 0

for line in sys.stdin:
    group, balance = line.strip().split("\t")
    balance = float(balance)

    if current_group == group:
        total += balance
        count += 1

    else:
        if current_group is not None:
            print(current_group, total / count, count)

        current_group = group
        total = balance
        count = 1

if current_group is not None:
    print(current_group, total / count, count)