from collections import Counter
from heapq import nsmallest
from math import prod
from pathlib import Path

from tools.tools import time_print_results


def solve(ids: list[int], things_count: int) -> tuple[int, int]:
    """
    Complexity:
        - notation:
            - d: distinct id count
        - time: O(i + d log min(d, t))
            - counter building: O(i)
            - heap_based most_common/nsmallest: O(d log min(d, t))
        - space: O(d)
    """
    counter = Counter(ids)
    assert len(counter) >= things_count
    return prod(entry[0] for entry in counter.most_common(things_count)), prod(
        nsmallest(things_count, counter, key=lambda k: counter[k]),
    )


if __name__ == "__main__":
    DAY = "01"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums = [int(line) for line in f]

    THINGS_COUNT = 3

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1 and 2", solve, nums, THINGS_COUNT)
