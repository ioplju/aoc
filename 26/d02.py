from collections import Counter
from pathlib import Path

from tools.tools import time_print_results


def part1(instructions: list[int], pattern: str) -> int:
    """
    Complexity:
        - time: O(i)
        - space: O(1)
    """
    # d = len(pattern) * repeated_count + pos
    repeated_count = 0
    pos = 0
    for i in instructions:
        if i <= pos:
            repeated_count += 1
        pos = i
    return len(pattern) * repeated_count + pos


def part2(instructions: list[int], pattern: str) -> int:
    """
    Complexity:
        - time: O(i + p)
        - space: O(p)
    """
    counter = Counter(instructions)
    # we consider "r" as the end of the pattern for convenience
    counter[len(pattern)] = counter[0]
    del counter[0]

    dist = 0
    pos = len(pattern)
    for p_idx in range(len(pattern), 0, -1):
        count = counter[p_idx]
        if count:
            dist += len(pattern) * count - (pos - p_idx)
            pos = p_idx
    return dist


def part2_alt(instructions: list[int], pattern: str) -> int:
    """
    Same idea using a closed-form formula.

    Complexity:
        - time: O(i)
        - space: O(1)
    """
    return len(pattern) * (len(instructions) - 1) + min(
        filter(None, instructions),
        default=len(pattern),
    )


if __name__ == "__main__":
    DAY = "02"
    PATTERN = "roygbv"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums = [PATTERN.index(c) for c in f.read().rstrip("\n")]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, nums, PATTERN)
    time_print_results("Part 2", part2, nums, PATTERN)
    time_print_results("Part 2, closed-form", part2_alt, nums, PATTERN)
