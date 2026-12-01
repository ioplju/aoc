from collections import Counter
from heapq import nsmallest
from math import prod
from pathlib import Path

from tools.tools import time_print_results

THINGS_COUNT = 3

def part1(ids: list[int]) -> int:
    """
    Complexity:
        - time: O(n)
        - space: O(1)
    """
    counter = Counter(ids)
    assert len(counter) >= THINGS_COUNT
    return prod(entry[0] for entry in counter.most_common(THINGS_COUNT))


def part2(ids: list[int]) -> int:
    """
    Complexity:
        - time: O(n)
        - space: O(1)
    """
    counter = Counter(ids)
    assert len(counter) >= THINGS_COUNT
    return prod(nsmallest(THINGS_COUNT, counter, key=lambda k: counter[k]))


if __name__ == "__main__":
    DAY = "01"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums = [int(line) for line in f]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, nums)
    time_print_results("Part 2", part2, nums)
