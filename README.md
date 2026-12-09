# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kopler12/kopler-64-maze-blitz/rank.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Kopler12/kopler-64-maze-blitz/reward.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of 2D grid mazes, written in
Python 3.13 with the standard library only. Entry for the
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
competition on make.fun.

## How it works

`main.py` reads a batch of mazes from `/input/<id>.in` and writes one line
per maze to `/output/<id>.out`: the minimum number of 4-directional steps
from `S` to `E`, or `-1` if `E` cannot be reached.

Each maze is solved with a level-by-level breadth-first search over a flat
grid padded with a wall border, so neighbours never need a bounds check.
The visited map is a single `bytearray` that starts all-wall and takes each
row's translated bytes by slice assignment, keeping the hot loop to one
lookup per neighbour. No network, no dependencies.

When `/input` holds no `.in` file, the program reads standard input and
prints the answers instead (handy for the public sample check).

## Try the sample

```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

Expected output:

```text
8
-1
```

## License

MIT — see [LICENSE](LICENSE).
