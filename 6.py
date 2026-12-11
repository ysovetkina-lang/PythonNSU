with open("input.txt", "r", encoding="utf-8") as fin:
    first = fin.readline()
    rest = fin.readlines()

try:
    n = int(first)
    if len(rest) == n:
        answer = "YES"
    else:
        answer = "NO"
except ValueError:
    answer = "ERROR"

with open("output.txt", "w", encoding="utf-8") as fout:
    fout.write(answer)
)