from bisect import bisect_right
from pathlib import Path

from tools.tools import time_print_results


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """
    Assumes ranges to be sorted by their start.
    Complexity:
        - time: O(r)
        - space: O(r)
    """
    if len(ranges) == 0:
        return []

    cur_start, cur_stop = ranges[0]
    merged: list[tuple[int, int]] = []
    for start, stop in ranges[1:]:
        if start <= cur_stop + 1:
            cur_stop = max(cur_stop, stop)
        else:
            merged.append((cur_start, cur_stop))
            cur_start, cur_stop = start, stop
    merged.append((cur_start, cur_stop))
    return merged


def part1(ranges: list[tuple[int, int]], ids: list[int]) -> int:
    """
    Complexity:
        - time: O((r + i) * log r)
        - space: O(r)
    """
    ranges = sorted(ranges)  # by start then stop; O(r log r)
    ranges = merge_ranges(ranges)  # O(r)

    count = 0
    for id_ in ids:  # O(i)
        # first index where haystacks[i][0] > n
        idx_r = bisect_right(ranges, id_, key=lambda x: x[0])  # O(log r)
        if not idx_r:  # < to the start of the lowest range
            continue
        if id_ <= ranges[idx_r - 1][1]:  # within range
            count += 1
    return count


def part1_alt(ranges: list[tuple[int, int]], ids: list[int]) -> int:
    """
    Uses the 2 pointers method.

    Complexity:
        - time: O(r log r + i * log i)
            - including O(i + r) from the 2 pointers method
        - space: O(r + i)
    """
    ranges = sorted(ranges)  # by start then stop; O(r log r)
    ranges = merge_ranges(ranges)  # O(r)
    ids = sorted(ids)  # O(i log i)

    count = 0
    idx_r = 0
    for id_ in ids:
        while idx_r < len(ranges) and ranges[idx_r][0] <= id_:
            idx_r += 1
        if not idx_r:  # < the start of the lowest range
            continue
        i = idx_r - 1

        if id_ <= ranges[i][1]:  # within range
            count += 1
    return count


def part2(ranges: list[tuple[int, int]]) -> int:
    """
    Complexity:
        - time: O(r * log(r))
        - space: O(r)
    """
    ranges = sorted(ranges)  # by start then stop
    ranges = merge_ranges(ranges)
    return sum(stop - start + 1 for start, stop in ranges)


if __name__ == "__main__":
    DAY = "05"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        ranges_blk, ids_blk = f.read().split("\n\n")
        ranges: list[tuple[int, int]] = [
            (int(start), int(stop))
            for start, stop in (line.split("-") for line in ranges_blk.split())
        ]
        ids: list[int] = list(map(int, ids_blk.split()))

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, ranges, ids)
    time_print_results("Part 1: 2 pointers method", part1_alt, ranges, ids)
    time_print_results("Part 2", part2, ranges)
