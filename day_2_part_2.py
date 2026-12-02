def main():
    program = ""
    with open("./d2_program.txt") as file:
        program = file.read()
    r = program.count("r")
    o = program.count("o")
    y = program.count("y")
    g = program.count("g")
    b = program.count("b")
    v = program.count("v")
    newprogram=f"{"r"*r}{"v"*v}{"b"*b}{"g"*g}{"y"*y}{"o"*o}"
    print(findDistance(newprogram))

def findDistance(program):
    waypoints = "roygbv"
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
    return disttotal

main()