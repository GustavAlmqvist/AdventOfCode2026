#We then want the least 3 common IDs and multiply those numbers together and return the result.

with open('Day1/input.txt', 'r', encoding="utf-8") as f:
    lines = [line.strip() for line in f]

id_count = {}

for line in lines:
    if line not in id_count:
        id_count[line] = 1
    else: id_count[line] += 1

sorted_dict = sorted(id_count, key=id_count.get)


result = int(sorted_dict[0]) * int(sorted_dict[1]) * int(sorted_dict[2])

print("Result:", result)