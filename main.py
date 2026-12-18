import os


def solve(block):
    rows = block.split(b"\n")
    cols = len(rows[0])
    grid = bytearray(b"".join(rows))
    start = grid.index(83)
    goal = grid.index(69)
    grid[start] = 35
    frontier = [start]
    distance = 0
    total = len(grid)
    last_row_start = total - cols
    # Level-by-level BFS on the raw bytes: visited cells become walls, so
    # there is no distance table and no per-cell object anywhere.
    while frontier:
        distance += 1
        following = []
        append = following.append
        for cell in frontier:
            col = cell % cols
            if cell >= cols:
                nxt = cell - cols
                if grid[nxt] != 35:
                    if nxt == goal:
                        return distance
                    grid[nxt] = 35
                    append(nxt)
            if cell < last_row_start:
                nxt = cell + cols
                if grid[nxt] != 35:
                    if nxt == goal:
                        return distance
                    grid[nxt] = 35
                    append(nxt)
            if col:
                nxt = cell - 1
                if grid[nxt] != 35:
                    if nxt == goal:
                        return distance
                    grid[nxt] = 35
                    append(nxt)
            if col + 1 < cols:
                nxt = cell + 1
                if grid[nxt] != 35:
                    if nxt == goal:
                        return distance
                    grid[nxt] = 35
                    append(nxt)
        frontier = following
    return -1


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read().strip(b"\n")
    answers = [str(solve(block)) for block in data.split(b"\n\n")]
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="ascii") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
