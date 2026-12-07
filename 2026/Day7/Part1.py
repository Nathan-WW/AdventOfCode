from Common import Input
import re

Input.ExectutionTime("start")

class Map:
    def __init__(self):
        self.points = {}

    def AddPoint(self, ins: str):
        if "is at" in ins:
            match = re.search(r"^([A-Za-z]*).*?(-?\d+),(-?\d+)", ins)
            self.points[match.group(1)] = [int(match.group(2)), int(match.group(3))]
        if "from" in ins:
            match = re.search(r"^([A-Za-z]*).*?(-?\+?\d+),(-?\+?\d+).*?([A-Za-z]*)\W*$", ins)
            if match.group(4) in self.points.keys():
                delta_pos_x = -1 * int(match.group(2)[1:]) if "-" in match.group(2)[0:1] else int(match.group(2)[1:])
                delta_pos_y = -1 * int(match.group(3)[1:]) if "-" in match.group(3)[0:1] else int(match.group(3)[1:])
                self.points[match.group(1)] = [delta_pos_x + self.points[match.group(4)][0], delta_pos_y + self.points[match.group(4)][1]]
            else:
                return False
        if "is between" in ins:
            match = re.search(r"^([A-Za-z]*).*?([A-Za-z]*) and ([A-Za-z]*)\W*$", ins)
            if match.group(2) in self.points.keys() and match.group(3) in self.points.keys():
                self.points[match.group(1)] = self.BetweenPoints(self.points[match.group(2)], self.points[match.group(3)])
            else:
                return False
        return True

    def BetweenPoints(self, pointA: list, pointB: list):
        return [int((pointA[0]+pointB[0])/2), int((pointA[1]+pointB[1])/2)]

def AddPoints(points: list, m: Map):
    missed_points = []
    for p in points:
        if not m.AddPoint(p):
            missed_points.append(p)
    return missed_points

points = Input.ReadInput_List("Day7/Input.txt", "str")
m = Map()

while len(points) > 0:
    new_points = AddPoints(points, m)
    points = new_points
    if "SHOVEL" in m.points.keys():
        break

print(f"The SHOVEL is at {m.points["SHOVEL"]}")

Input.ExectutionTime("end")