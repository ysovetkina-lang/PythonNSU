with open("input.txt", "r", encoding="utf-8") as fin:
    lines = fin.readlines()

with open("input.txt", "w", encoding="utf-8") as fout:
    for line in lines:
        if line.strip() != "100":
            fout.write(line)