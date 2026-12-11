with open("input.txt", "r",encoding="utf-8") as fin:
    text = fin.read()
with open("output.txt","w", encoding="utf-8") as fout:
    fout.write(text.upper())