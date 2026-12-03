from Common import Input
Input.ExectutionTime("start")

def DistanceTo(start: str, end: str):
    order = ["r", "o", "y", "g", "b", "v"]

    start_n = order.index(start)
    end_n = order.index(end)

    return (end_n-start_n) % 6 if end_n != start_n else 6


def FurthestAway(start: str, commands: dict):
    order = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
    
    for i in order[order.index(start)+1:order.index(start)+7][::-1]:
        if commands[i] > 0:
            commands[i] = commands[i] - 1
            return i, commands

path = Input.ReadInput_List("Day 2/Input.txt", "str", "")
curr_location = "r"
total_distance = 0

# The total commands that can be rearranged, and will be reduced as project goes on
commands = {"r": path.count("r"), "o": path.count("o"), "y": path.count("y"), "g": path.count("g"), "b": path.count("b"), "v": path.count("v")}

for p in range(len(path)):
    next_location, commands = FurthestAway(curr_location, commands)
    total_distance += DistanceTo(curr_location, next_location)
    curr_location = next_location

print(f"The total distance is: {total_distance}")

Input.ExectutionTime("end")