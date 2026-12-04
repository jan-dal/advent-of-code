from collections import Counter

waypoints = "roygbv"

wtop = dict([(l, p) for p, l in enumerate(waypoints)])

program = open("input", "r").readline().strip()
# program = "roygbvroygbvroygbv"

def count_distance(program):
    pos = 0
    cnt = 0
    for nw in program:
        npos = wtop[nw] 
        cnt += len(waypoints) if npos == pos else (npos - pos) % len(waypoints) 
        pos = npos
    return cnt


def improve_program(program):
    freq = Counter(program)
    start = waypoints[0]
    new_program = ""

    for i in range(0, -len(waypoints), -1):
        w = waypoints[i]
        new_program += w * freq[w]
        freq[w] = 0

    return new_program

print(count_distance(program))

improved = improve_program(program)

print(count_distance(improved))
