

waypoints_path = {
    "r": "o",
    "o": "y",
    "y": "g",
    "g": "b",
    "b": "v",
    "v": "r"
}

distance = 0
program = open("Day2/input.txt").read().strip()

#Part 2
sort_weights = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5
}
rearranged_program = "".join(sorted(program, key=lambda char: sort_weights[char]))


#Part 2
program = rearranged_program

current_waypoint = "r"
for c in program:
    current_waypoint = waypoints_path[current_waypoint]
    distance += 1 
    while current_waypoint != c:
        current_waypoint = waypoints_path[current_waypoint]
        distance += 1

print(distance)