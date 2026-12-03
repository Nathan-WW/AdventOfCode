from Common import Input
Input.ExectutionTime("start")

def DistanceTo(start: str, end: str):
    order = ["r", "o", "y", "g", "b", "v"]

    start_n = order.index(start)
    end_n = order.index(end)

    return (end_n-start_n) % 6 if end_n != start_n else 6

path = Input.ReadInput_List("Day 2/Input.txt", "str", "")
curr_location = "r"
total_distance = 0

for p in path:
    total_distance += DistanceTo(curr_location, p)
    curr_location = p

print(f"The total distance is: {total_distance}")

Input.ExectutionTime("end")