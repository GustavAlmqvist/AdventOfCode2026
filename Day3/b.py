"""
If we find a Tree (#) we save that index and row, keep going horizontally until we find the next Tree
We save the x-coordinates of these trees and check if the same x-coordinates are valid for another row (y-value)
Problem A defines it as a square so we can set the Y-position to be checked based on the X-distance between the Trees on the row we're currently at.
If that is the case we increase the count of squares.
According to the example the same Trees can be used for multiple squares so we do not need to remove them.

Plan:
Initial pass to save coordinates of the Trees
Pass through saved coordinates and add to counter if formula above is satisfied.
"""


def get_input(file: str = "Day3/input.txt") -> list:
    with open(file, "r", encoding="utf-8") as f:
        input = f.readlines()
        input = [i.strip() for i in input]
        f.close()
    return input

def find_coordinates(input):
    tree_coordinates = []
    y_c = 0
    for y in input:
        x_c = 0
        for x in y:
            if x == "#": tree_coordinates.append((x_c,y_c))
            x_c += 1
        y_c += 1
    return tree_coordinates

def calc_trees(coordinate_list):
    sum = 0
    for x1, y1 in coordinate_list:
        for x2, y2 in coordinate_list:
            if x1 == x2 and y1 < y2:
                diff = y2 - y1
                if (x1+diff, y1) in coordinate_list and (x1+diff, y2) in coordinate_list:
                    sum += 1 
    
    return sum

def calc_rotated_trees(coordinate_list):
    sum = 0
    for x1, y1 in coordinate_list:
        for x2, y2 in coordinate_list:
            if x1 <= x2 and y1 < y2:
                diff_y = y2 - y1
                diff_x = x2 - x1
                if (x2-diff_y, y2+diff_x) in coordinate_list and (x1-diff_y, y1+diff_x) in coordinate_list:
                    sum += 1
    
    return sum


print(calc_rotated_trees(find_coordinates(get_input())))
