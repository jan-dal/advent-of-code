TREE = "#"
GROUND = "."

trees = []

test1 = """#####
#####
#####
#####
#####
"""

test2 = """#.#.#
.....
#.#.#
.....
#.#.#
"""


rtest1 = """#.###
.##.#
##.##
.#.#.
.##.#
"""

rtest2 = """#...#
.....
.....
.....
#...#
"""

rtest3 = """.#...
....#
.....
#....
...#.
"""

rtest4 = """..#..
.....
#...#
.....
..#..
"""

rtest5 = """....#..
.......
#......
.......
......#
.......
..#....
"""

raw_input = ""

with open("input", "r") as f:
    raw_input = f.read()

def parse_trees(raw):
    trees = []
    for row in raw.split("\n")[:-1]:
        trees.append(list(row.strip()))
    return trees

def count_squares(trees):
    def is_square(x0, x1, y0, y1):
        b = (0 <= x0 < w) and (0 <= x1 < w) and (0 <= y0 < h) and (0 <= y1 < h) 
        return b and (trees[y0][x0] == TREE) and (trees[y1][x0] == TREE) and (trees[y0][x1] == TREE) and (trees[y1][x1] == TREE) 

    cnt = 0
    
    for y in range(h):
        for x in range(w):

            if trees[y][x] == TREE:

                for ty in range(y + 1, h):
                    
                    if trees[ty][x] == TREE:
                        d = ty - y
                        cnt += 1 if is_square(x, x + d, y, y + d) else 0
    return cnt

def count_rsquares(trees):
    h = len(trees)
    w = len(trees[0])
    def is_rsquare(x, y, dx, dy):
        p0 = (x, y)
        p1 = (x + dx, y + dy)
        p2 = (x + dx + dy, y + dy - dx)
        p3 = (x + dy, y - dx)
        s = [p0, p1, p2, p3]
        b = all([(0 <= x < w) and (0 <= y < h) for (x, y) in s])
        if not b: return False
        t = all([trees[y][x] == TREE for (x, y) in s])
        return b and t

    cnt = 0

    for y in range(h):
        for x in range(w):

            if trees[y][x] == TREE:
                for ty in range(y + 1, h):
                    for tx in range(x + 1):
                        dy = ty - y
                        dx = tx - x
                        if is_rsquare(x, y, dx, dy):
                            cnt += 1
    return cnt



def run(tests):
    for test in tests:
        trees = parse_trees(test)
        print(count_rsquares(trees))

rtests = [rtest1, rtest2, rtest3, rtest4, rtest5]

# run(rtests)

run([raw_input])
