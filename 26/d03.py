from bisect import bisect_left
from pathlib import Path

from tools.tools import time_print_results


def part1(map_: list[list[bool]]) -> int:
    """
    Complexity:
        - time: O(n m + t min(n, m))
            - with t the number of trees on the map
        - space: O(1)
    """
    count = 0
    for i in range(len(map_) - 1):
        for j in range(len(map_[0]) - 1):
            if not map_[i][j]:
                continue
            for k in range(1, min(len(map_[0]) - j, len(map_) - i)):
                if map_[i][j + k] and map_[i + k][j] and map_[i + k][j + k]:
                    count += 1
    return count


def part1_sparse(sparse_map: list[list[int]]) -> int:
    """
    Complexity:
        - time: O(n + t min(n, m) log m)
        - space: O(1)
    """
    count = 0
    for i, row in enumerate(sparse_map):
        for a in range(len(row)):
            for b in range(a + 1, len(row)):
                k = row[b] - row[a]
                if i + k >= len(sparse_map):
                    break
                below_row = sparse_map[i + k]
                left = bisect_left(below_row, row[a])
                if left == len(below_row) or below_row[left] != row[a]:
                    continue
                right = bisect_left(below_row, row[b], lo=left)
                if right < len(below_row) and below_row[right] == row[b]:
                    count += 1
    return count


# TODO: part 1 alternative version using one bitmask per row (popcount of
# `top & (top >> k) & bottom & (bottom >> k)` for each square side k)


def part2(map_: list[list[bool]]) -> int:
    """
    Complexity:
        - time: O(t n m)
            - with t the number of trees on the map
        - space: O(1)
    """
    count = 0
    for i in range(len(map_) - 1):
        for j in range(len(map_[0]) - 1):
            if not map_[i][j]:
                continue
            # TODO: smarter bounds ?
            for di in range(len(map_) - i):
                for dj in range(1, len(map_[0]) - j):
                    x1, y1 = i + di, j + dj
                    if not map_[x1][y1]:
                        continue
                    x2, y2 = x1 + dj, y1 - di  # bottom point
                    x3, y3 = i + dj, j - di  # left point
                    if (
                        x2 >= len(map_) or y3 < 0
                    ):  # bottom/left point not too far at the bottom/left
                        continue
                    if map_[x2][y2] and map_[x3][y3]:
                        count += 1
    return count


def part2_sparse(coords: set[tuple[int, int]]) -> int:
    """
    Complexity:
        - time: O(t^2)
            - with t the number of trees on the map
        - space: O(1)
    """
    # TODO: sort by xb (t log t) + early exit
    count = 0
    for xa, ya in coords:
        for xb, yb in coords:
            dx, dy = xb - xa, yb - ya
            if dx < 0 or dy <= 0:
                continue
            if (xa + dy, ya - dx) in coords and (xb + dy, yb - dx) in coords:
                count += 1
    return count


if __name__ == "__main__":
    DAY = "03"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        map_ = [[c == "#" for c in line.rstrip()] for line in f]
    sparse_map = [[j for j, pos in enumerate(row) if pos] for row in map_]
    coords = {(i, j) for i, row in enumerate(sparse_map) for j in row}

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, map_)
    time_print_results("Part 1 alt for sparse inputs", part1_sparse, sparse_map)
    time_print_results("Part 2", part2, map_)
    time_print_results("Part 2 alt for sparse inputs", part2_sparse, coords)
