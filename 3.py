word = ""
with open("input.txt", "r", encoding="utf-8") as fin:
    for line in fin:
        line = line.rstrip("\r\n")
        if line:
            word += line[0]

with open("output.txt", "w", encoding="utf-8") as fout:
    fout.write(word)