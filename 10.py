days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def day_of_year(date_str):
    day, month = map(int, date_str.split("."))
    return sum(days_in_month[:month - 1]) + day

result = []
with open("input.txt", "r", encoding="utf-8") as fin:
    today = day_of_year(fin.readline().strip())
    n = int(fin.readline())
    for _ in range(n):
        cell, date = fin.readline().split()
        if today - day_of_year(date) > 3:
            result.append(cell)

with open("output.txt", "w", encoding="utf-8") as fout:
    for cell in result:
        fout.write(cell + "\n")