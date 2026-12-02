from collections import Counter
from pathlib import Path

from tools.tools import time_print_results

PATTERN = "roygbv"


def part1(instructions: list[int]) -> int:
    """
    Complexity:
        - time: O(i)
        - space: O(1)
    """
    # d = len(PATTERN) * repeated_count + pos
    repeated_count = 0
    pos = 0
    for i in instructions:
        if i <= pos:
            repeated_count += 1
        pos = i
    return len(PATTERN) * repeated_count + pos


def part2(instructions: list[int]) -> int:
    """
    Complexity:
        - time: O(i)
        - space: O(1)
    """
    counter = Counter(instructions)
    d = 0
    pos = len(PATTERN)  # we consider "r" as the end of the pattern for easier calculations
    for p_idx in range(len(PATTERN), 0, -1):
        count = counter[0 if p_idx == len(PATTERN) else p_idx]  # "r" is stored as 0
        if not count:
            continue
        d += len(PATTERN) * count - (pos - p_idx)
        pos = p_idx
    return d


if __name__ == "__main__":
    DAY = "02"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums = [PATTERN.index(c) for c in f.read().rstrip("\n")]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, nums)
    time_print_results("Part 2", part2, nums)
