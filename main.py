"""Minimum Spanning Tree Blitz: fastest exact solver.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the exact total weight of its minimum spanning tree, or -1 when the graph
is not connected, to /output/<id>.out.

Algorithm: Kruskal's algorithm over exact Python integers.
Edges are sorted by weight, then scanned once with an iterative
union-find (path halving + union by size). Loops are dropped while
parsing; repeated edges are kept, the sort decides between them.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    # Triples (u, v, w) in file order; drop loops (u == v), they can
    # never join a spanning tree. Keep repeated edges: the lightest
    # copy wins in the sort, exactly as Kruskal requires.
    it = iter(nums)
    next(it)
    next(it)
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    stem = os.path.splitext(names[0])[0]
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
