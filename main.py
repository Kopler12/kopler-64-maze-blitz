"""Fast exact shortest-path solver for batches of 2D grid mazes.

Reads the batch from /input/<id>.in (the only file in /input) and writes
one line per maze to /output/<id>.out: the minimum number of
4-directional steps from 'S' to 'E', or -1 if 'E' cannot be reached.
When /input holds no .in file (e.g. the public sample check), it reads
standard input and prints the answers instead.

Breadth-first search over a flat grid padded with walls, so neighbours
never need a bounds check. Standard library only, no network.
"""

# Padding the grid with a wall border keeps the hot loop branch-free.

import os
import sys

# Byte translation table: open cells ('.', 'S', 'E') -> 0, walls ('#') -> 1.
# Any other byte also maps to 1 (wall); the input only holds those four.
_TABLE = bytes(0 if c in b".SE" else 1 for c in range(256))


def _bfs(rows, nrows, ncols, start, goal):
    """Shortest 4-directional path length from start to goal, or -1.

    Level-by-level BFS. `seen` is a bytearray that starts all-wall and
    takes each row's translated bytes (wall 1, open 0) by slice assignment,
    so the padded border stays a wall and neighbours need no bounds check.
    """
    width = ncols + 2
    size = (nrows + 2) * width
    seen = bytearray(b"\x01" * size)
    for r in range(nrows):
        base = (r + 1) * width + 1
        seen[base:base + ncols] = rows[r].translate(_TABLE)
    seen[start] = 1
    frontier = [start]
    level = 0
    while frontier:
        level += 1
        nxt = []
        append = nxt.append
        for cur in frontier:
            nb = cur - width
            if not seen[nb]:
                if nb == goal:
                    return level
                seen[nb] = 1
                append(nb)
            nb = cur + width
            if not seen[nb]:
                if nb == goal:
                    return level
                seen[nb] = 1
                append(nb)
            nb = cur - 1
            if not seen[nb]:
                if nb == goal:
                    return level
                seen[nb] = 1
                append(nb)
            nb = cur + 1
            if not seen[nb]:
                if nb == goal:
                    return level
                seen[nb] = 1
                append(nb)
        frontier = nxt
    return -1


def solve(raw):
    """Parse the whole input batch and return the list of answers."""
    lines = raw.split(b"\n")
    pos = 0
    total = int(lines[pos])
    pos += 1
    answers = []
    for _ in range(total):
        parts = lines[pos].split(b" ")
        pos += 1
        nrows = int(parts[0])
        ncols = int(parts[1])
        rows = lines[pos:pos + nrows]
        pos += nrows
        width = ncols + 2
        start = -1
        goal = -1
        for r in range(nrows):
            row = rows[r]
            j = row.find(b"S")
            if j >= 0:
                start = (r + 1) * width + 1 + j
            j = row.find(b"E")
            if j >= 0:
                goal = (r + 1) * width + 1 + j
        answers.append(_bfs(rows, nrows, ncols, start, goal))
    return answers


def main():
    # The mounts stand in for themselves in the environment: in the
    # container they are /input and /output; under grade-local's process
    # driver they arrive as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            break
    if in_path is None:
        raw = sys.stdin.buffer.read()
        file_mode = False
    else:
        with open(in_path, "rb") as f:
            raw = f.read()
        file_mode = True
    answers = solve(raw)
    text = "\n".join(str(a) for a in answers) + "\n"
    if file_mode:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(text.encode("ascii"))
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
