from itertools import cycle
from pathlib import Path

def find_distance(program):
    waypoints = cycle("roygbv")
    _ = next(waypoints)  # start at the first r
    distance = 0
    for target in program:
        while True:
            distance += 1
            if next(waypoints) == target:
                break
    return distance

program = Path("input").read_text().rstrip()
print(find_distance(program))

def order(c):
    return "rvbgyo".index(c)

rearranged = sorted(program, key=order)
print(find_distance(rearranged))
