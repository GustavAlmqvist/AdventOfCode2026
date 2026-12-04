
with open("Day4/input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    input = [line.strip() for line in lines]
    f.close()


total = 0

code = "".join(i.strip() for i in input)

for p in range(1, len(code) + 1):
    if all(len(set(code[s::p]) - {"?"}) in {0, 1} for s in range(p)):
        total += p
        break




print(total)
