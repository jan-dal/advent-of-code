import regex as re

raw_input = ""

with open("input", "r") as f:
    raw_input = f.read().strip()


def parse(s):
    g = dict()
    for line in s.split("\n"):
        node, ng = line.split("-")
        ng = list(map(int, ng.split(",")))
        node = int(node)

        if not node in g:
            g[node] = ng
        else:
            g[node] += ng
        
        for n in ng:
            if not n in g:
                g[n] = [node]
            else:
                g[n].append(node)

    return g

def bfs(g, start=1, skey=None):
    explore = [(start, 0)]
    seen = set()

    while len(explore) > 0:
        (node, depth) = explore[0]
        explore = explore[1:]
        
        if node == skey: break

        if node not in seen:
            seen.add(node)
            explore += [(n, depth + 1) for n in g[node]]

    return depth

def find_mid(g):
    nd = dict()
    for n in g.keys():
        nd[n] = bfs(g, start=n)
    return sorted(nd.items(), key=lambda x: x[1])[0][0]


def discrete_triangulate(known, target, g):
    def points(p, d):
        return set([(p[0] + x, p[1] + y) for x in range(-d, d+1) for y in range(-d, d+1) if abs(x) + abs(y) == d])

    result = set()
    for i, (ids, p) in enumerate(known):
        d = bfs(g, start=ids, skey=target)
        s = points(p, d)

        if i == 0:
            result = s
        else:
            result &= s

    return result

def resolve_point(known, target, g):
    tp = discrete_triangulate(known, target, g)
    max_node = max(g.keys())
    n = 1
    while len(tp) != 1 and n <= max_node:
        r = discrete_triangulate(known, n, g)
        if len(r) == 1:
            tp &= discrete_triangulate([[n, r.pop()]], target, g)
        n += 1

    return tp

g = parse(raw_input)

known = [
    [1, (47, 30)],
    [2, (29, 59)],
    [3, (56, 35)]
]

print(resolve_point(known, 2026, g))




