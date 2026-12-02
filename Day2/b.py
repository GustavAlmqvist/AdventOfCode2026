
wp = "roygbv"
wp_list = list(wp)
max_dist = list("rvbgyo")
with open("Day2/input.txt", "r", encoding="utf-8") as f:
    input = f.readline()
input = sorted(input, key=max_dist.index)
distance = 0
curr = "r"
for c in input:
    distance += (wp_list.index(c) - wp_list.index(curr)) % 6 or 6
    curr = c
print(distance)