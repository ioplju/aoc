from bisect import bisect_left
from functools import reduce
from itertools import islice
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


def part1_bitmap(bitmap: list[int], row_size: int) -> int:
    """
    Same as part1 but uses a bitmap.

    Complexity:
        - time: O(b^2 r/w)
            - with w the computer word size
        - space: O(1)
    """
    count = 0
    for side_len in range(1, min(len(bitmap), row_size)):
        for start_row_idx in range(len(bitmap) - side_len):
            count += (
                bitmap[start_row_idx]
                & (bitmap[start_row_idx] >> side_len)
                & bitmap[start_row_idx + side_len]
                & (bitmap[start_row_idx + side_len] >> side_len)
            ).bit_count()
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
            for di in range(min(len(map_) - i, j + 1)):
                for dj in range(1, min(len(map_[0]) - j, len(map_) - i - di)):
                    x1, y1 = i + di, j + dj
                    if not map_[x1][y1]:
                        continue
                    x2, y2 = x1 + dj, y1 - di  # bottom point
                    x3, y3 = i + dj, j - di  # left point
                    if map_[x2][y2] and map_[x3][y3]:
                        count += 1
    return count


def part2_sparse(coords: set[tuple[int, int]]) -> int:
    """
    Complexity:
        - notation
            - t: the number of trees on the map
        - time: O(t^2)
        - space: O(t)
    """
    coords_s = sorted(coords)
    count = 0
    for i, (xa, ya) in enumerate(coords_s):
        for xb, yb in islice(coords_s, i + 1, None):
            dx = xb - xa
            if dx > ya:
                break
            dy = yb - ya
            if dy > 0 and (xa + dy, ya - dx) in coords and (xb + dy, yb - dx) in coords:
                count += 1
    return count


if __name__ == "__main__":
    DAY = "03"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        map_ = [[c == "#" for c in line.rstrip()] for line in f]
    bitmap = [reduce(lambda acc, b: acc * 2 + b, row, 0) for row in map_]
    sparse_map = [[j for j, pos in enumerate(row) if pos] for row in map_]
    coords = {(i, j) for i, row in enumerate(sparse_map) for j in row}

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, map_)
    time_print_results("Part 1 alt using bit operations", part1_bitmap, bitmap, len(map_[0]))
    time_print_results("Part 1 alt for sparse inputs", part1_sparse, sparse_map)
    time_print_results("Part 2", part2, map_)
    time_print_results("Part 2 alt for sparse inputs", part2_sparse, coords)
