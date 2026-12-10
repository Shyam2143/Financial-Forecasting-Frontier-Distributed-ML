import sys

for line in sys.stdin:
    line = line.strip()
    fields = line.split(",")

    if fields[0] == "age":
        continue

    age = int(fields[0])
    balance = fields[5]

    if age < 30:
        group = "Below 30"
    elif age < 40:
        group = "30-39"
    elif age < 50:
        group = "40-49"
    elif age < 60:
        group = "50-59"
    else:
        group = "60 and above"

    print("{}\t{}".format(group, balance))