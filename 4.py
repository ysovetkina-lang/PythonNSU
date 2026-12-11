with open("input.txt", "r", encoding="utf-8") as fin, \
     open("output.txt", "w", encoding="utf-8") as fout:
    for line in fin:
        if len(line.rstrip("\r\n")) > 20:
            fout.write(line)