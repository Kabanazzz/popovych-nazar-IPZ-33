
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("Sup file")

with open("test.txt", "r", encoding="utf-8") as f:
    print(f.read())