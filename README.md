# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jinan86/mst-blitz-solver/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jinan86/mst-blitz-solver/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for [make.fun competition `u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — "Minimum Spanning Tree Blitz: Fastest Solver Wins". $2 in prizes, 10 paid places. Deadline 2026-12-16 01:00 UTC.

## What it does

`main.py` (Python 3.13, standard library only) reads one weighted graph from
`/input/<id>.in` and writes the exact total weight of its minimum spanning
tree — or `-1` when the graph is not connected — to `/output/<id>.out`.

- **Algorithm:** Kruskal's algorithm over exact Python integers (no floats,
  no truncation — answers can exceed 2^63). Edges are sorted by weight and
  scanned once with an iterative union-find (path halving + union by size).
- **Input:** first line `n m`, then `m` lines `u v w` (0-based vertices,
  `0 <= w < 2^62`). Loops are dropped while parsing; repeated edges are kept
  and the sort decides between them. A one-vertex graph answers `0`.
- **Speed:** fast byte parsing (`map(int, data.split())`), no recursion,
  early exit once `n - 1` tree edges are taken. Practice test (17,600
  vertices / 50,600 edges) runs in ~0.15 s wall locally, far under its
  1.5 s cap; small examples run in ~0.03 s.

## Local test results

All 7 public examples pass, run twice with byte-identical outputs:

| case | answer |
| --- | --- |
| ex1-brief | 6 |
| ex2-brief | -1 |
| ex3-brief | 7 |
| ex4-one-vertex | 0 |
| ex5-edges | 13844065254536904701 |
| ex6-no-edges | -1 |
| p1-practice | 16852277187083699135348 |
