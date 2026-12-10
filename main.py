"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads the batch from /input/<id>.in (the only file in /input) and writes one
answer line per maze to /output/<id>.out.  Falls back to stdin/stdout only when
/input holds no file (handy for the public sample check).

Algorithm: breadth-first search over a flat grid padded with a one-cell wall
border, so the four neighbours of any cell are always in bounds and the border
itself blocks stepping off the edge or wrapping to another row.  Distances live
in a flat list, the queue is a plain list with a head index, and the four
neighbour checks are inlined (no tuple, no divmod, no per-cell function call).
The exit is tested the moment a neighbour is discovered, so the search stops
as soon as the shortest path is found instead of expanding the final layer.
"""

import os
import sys

_WALL = 35  # ord('#')


def _bfs(rows, nrows, ncols, sr, sc, er, ec):
    """Shortest 4-directional path length from S to E, or -1."""
    w = ncols + 2
    grid = bytearray(b"#" * w)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += b"#" * w
    g = bytes(grid)
    dist = [-1] * len(grid)
    s = (sr + 1) * w + sc + 1
    e = (er + 1) * w + ec + 1
    q = [s]
    dist[s] = 0
    head = 0
    ap = q.append
    while head < len(q):
        i = q[head]
        head += 1
        d = dist[i] + 1
        nb = i - 1
        if g[nb] != _WALL and dist[nb] < 0:
            if nb == e:
                return d
            dist[nb] = d
            ap(nb)
        nb = i + 1
        if g[nb] != _WALL and dist[nb] < 0:
            if nb == e:
                return d
            dist[nb] = d
            ap(nb)
        nb = i - w
        if g[nb] != _WALL and dist[nb] < 0:
            if nb == e:
                return d
            dist[nb] = d
            ap(nb)
        nb = i + w
        if g[nb] != _WALL and dist[nb] < 0:
            if nb == e:
                return d
            dist[nb] = d
            ap(nb)
    return -1


def solve(data):
    """Parse the whole batch and return the list of answers."""
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        sp = lines[idx].find(b" ")
        nrows = int(lines[idx][:sp])
        ncols = int(lines[idx][sp + 1:])
        idx += 1
        rows = lines[idx:idx + nrows]
        idx += nrows
        sr = sc = er = ec = -1
        for r in range(nrows):
            row = rows[r]
            j = row.find(b"S")
            if j >= 0:
                sr = r
                sc = j
            j = row.find(b"E")
            if j >= 0:
                er = r
                ec = j
        out.append(_bfs(rows, nrows, ncols, sr, sc, er, ec))
    return out


def main():
    in_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        names.sort()
        in_path = os.path.join("/input", names[0])
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        answers = solve(data)
        os.makedirs("/output", exist_ok=True)
        stem = os.path.splitext(os.path.basename(in_path))[0]
        with open(os.path.join("/output", stem + ".out"), "wb") as f:
            f.write("\n".join(map(str, answers)).encode("ascii"))
            f.write(b"\n")
    else:
        data = sys.stdin.buffer.read()
        answers = solve(data)
        sys.stdout.write("\n".join(map(str, answers)))
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
