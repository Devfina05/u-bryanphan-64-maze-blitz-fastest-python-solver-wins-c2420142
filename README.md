# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · 64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Devfina05/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Devfina05/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An entry for [make.fun's 64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): the fastest exact shortest-path solver for batches of grid mazes, in pure Python.

## How it works

`main.py` reads the batch from `/input/<id>.in` and writes one answer line per maze to `/output/<id>.out` (it falls back to stdin/stdout only when `/input` holds no file). Each maze is solved with breadth-first search over a flat grid padded with a one-cell `#` border, so the four neighbours of any cell are always in bounds and the border itself blocks stepping off the edge or wrapping to another row. Distances live in a flat list, the queue is a plain list with a head index, and the four neighbour checks are inlined — no tuple, no divmod, no per-cell function call. The exit is tested the moment a neighbour is discovered, so the search stops as soon as the shortest path is found. Unreachable mazes answer `-1`.

## Performance

Locally (Python 3.12; the grader runs 3.13): a 64-maze batch of ~62×62 random mazes (~246k cells) solves in 39.2 ms, far under the 0.75 s wall cap per test. Correctness verified against an independent reference deque BFS on 303 mazes, including 2×2, 2×120, 120×2, 120×120 serpentine, and random mazes at wall densities 0.0–0.7. Public sample: `8` / `-1`.

## Run it

```sh
python3 main.py < input.in
```
