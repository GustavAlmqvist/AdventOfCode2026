#We want to read a string from input.txt
#For a hardcoded string "roygbv"
#We want to calculate the steps necessary from current position in input-string
#To the next in the input-string.
#The number of steps is based on how many distance from current to next in the hardcoded string.
#E.g if step 1 is r and step 2 is y the distance is 2 o-y.

#The steps can be repeats, meaning a full cycle.
#So we need to traverse two strings and save the distance in each step.

#We should return the total distance travelled.

wp = "roygbv"
wp_list = list(wp)
with open("Day2/input.txt", "r", encoding="utf-8") as f:
    input = f.readline()

distance = 0
curr = "r"
for c in input:
    distance += (wp_list.index(c) - wp_list.index(curr)) % 6 or 6
    curr = c
print(distance)