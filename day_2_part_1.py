waypoints = "roygbv"
program = ""
with open("./d2_program.txt") as file:
    program = file.read()
distance = 0
disttotal = 0
for instruction in program:
    distance += 1
    disttotal += 1
    distance = distance % len(waypoints)
    while waypoints[distance] != instruction:
        distance += 1
        disttotal += 1
        distance = distance % len(waypoints)
print(disttotal)