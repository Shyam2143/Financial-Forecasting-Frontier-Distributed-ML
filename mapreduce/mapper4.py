import sys

for line in sys.stdin:
    line = line.strip()
    fields = line.split(",")

    if fields[0] == "age":
        continue

    poutcome = fields[15]
    duration = fields[11]

    print("{}\t{}".format(poutcome, duration))