from collections import Counter
from Common import Input

ids = Input.ReadInput_List("Day 1/Input.txt")

top_three = Counter(ids).most_common(3)

print(f"Top Three: \t{top_three[0][0]*top_three[1][0]*top_three[2][0]}")

bottom_three = Counter(ids).most_common()[:-4:-1]

print(f"Bottom Three: \t{bottom_three[0][0]*bottom_three[1][0]*bottom_three[2][0]}")