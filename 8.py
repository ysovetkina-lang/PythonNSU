days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt", "r", encoding="utf-8") as fin:
    steps = [int(x) for x in fin.read().split()]

with open("output.txt", "w", encoding="utf-8") as fout:
    start = 0
    for days in days_in_month:
        average = sum(steps[start:start + days]) / days
        fout.write(f"{average}\n")
        start += days