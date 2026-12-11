import os

os.makedirs("simple", exist_ok=True)

with open("input.txt", "r", encoding="utf-8") as fin:
    lines = fin.readlines()

with open(os.path.join("simple", "output.txt"), "w", encoding="utf-8") as fout:
    for line in lines[1::2]:
        fout.write(line)