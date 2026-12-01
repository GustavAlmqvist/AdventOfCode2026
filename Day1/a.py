#We want to find the most common IDs in the file.
#So we need to see if the ID we're currently on has been read before
    #If it has then add 1 to the count
    #If it has not then add it as a new counter.
    
#We then want the top 3 common IDs and multiply those numbers together and return the result.

with open('Day1/input.txt', 'r', encoding="utf-8") as f:
    lines = [line.strip() for line in f]


id_count = {}

for line in lines:
    if line not in id_count:
        id_count[line] = 1
    else: id_count[line] += 1

sorted_dict = sorted(id_count, key=id_count.get, reverse=True)


result = int(sorted_dict[0]) * int(sorted_dict[1]) * int(sorted_dict[2])

print("Result:", result)