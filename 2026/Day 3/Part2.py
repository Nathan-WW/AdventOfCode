from Common import Input
import math
import numpy as np

Input.ExectutionTime("start")

def CheckSquare(submap, size):
    total = 0
    for r in range(0, size-1):
        if submap[0][r] == "#" and submap[size-1-r][0] == "#" and submap[r][size-1] == "#" and submap[size-1][size-1-r] == "#":
            total += 1
    return total

tree_map = np.array(Input.ReadInput_List("Day 3/Input.txt", "matrix", ""))
# tree_map[Y][X]
map_size = len(tree_map)
total = 0

# Go through each cell in the first quardrent of the map
for y in range(map_size):
    for x in range(map_size):
        # Then go through all possible square sizes for that cell
        for s in range(2, map_size-max(x, y)+1):
            total += CheckSquare(tree_map[y:y+s, x:x+s], s)
                
print(f"The total square is: {total}")

Input.ExectutionTime("end")