"""Minimum Spanning Tree Blitz -- exact Kruskal solver.

Reads the single graph in /input/<id>.in and writes the exact MST total
weight, or -1 when the graph is disconnected, to /output/<id>.out.
"""

import os


def solve():
    in_dir = "/input"
    out_dir = "/output"
    fname = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, fname), "rb") as fh:
        raw = fh.read()

    vals = list(map(int, raw.split()))
    n = vals[0]
    m = vals[1] if len(vals) > 1 else 0

    # Pack each usable edge as (weight, u, v); loops are useless for a
    # spanning tree and are skipped here. Duplicate edges are kept, the
    # sort settles which copy is used.
    edges = [
        (w, u, v)
        for u, v, w in zip(vals[2::3], vals[3::3], vals[4::3])
        if u != v
    ]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    find_parent = parent  # local binding: the find loop below hits it hard
    total = 0
    used = 0
    target = n - 1

    for w, a, b in edges:
        # Find with path halving, inlined for speed.
        ra = a
        while find_parent[ra] != ra:
            find_parent[ra] = find_parent[find_parent[ra]]
            ra = find_parent[ra]
        rb = b
        while find_parent[rb] != rb:
            find_parent[rb] = find_parent[find_parent[rb]]
            rb = find_parent[rb]
        if ra == rb:
            continue
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        find_parent[rb] = ra
        size[ra] += size[rb]
        total += w
        used += 1
        if used == target:
            break

    if n == 1:
        result = 0
    elif used == target:
        result = total
    else:
        result = -1

    stem = fname.rsplit(".", 1)[0]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(result))
        fh.write("\n")


if __name__ == "__main__":
    solve()
