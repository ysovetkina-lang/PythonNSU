try:
    with open("input.txt", "r", encoding="utf-8") as fin:
        nums = [int(x) for x in fin.read().split()]
    a, b, c = nums
    answer = str(a / b + c)
except ValueError:
    answer = "data error"
except ZeroDivisionError:
    answer = "division by 0"

with open("output.txt", "w", encoding="utf-8") as fout:
    fout.write(answer)