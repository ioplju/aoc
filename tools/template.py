import heapq
import re
import sys
from collections import Counter, OrderedDict, defaultdict, deque
from functools import cache
from itertools import (
    accumulate,
    batched,
    chain,
    combinations,
    combinations_with_replacement,
    cycle,
    groupby,
    islice,
    pairwise,
    permutations,
    starmap,
    tee,
    zip_longest,
)
from math import *
from pathlib import Path
from tools.tools import time_print_results
from tools.common import primes_until, UnionFind

sys.setrecursionlimit(1_000_000_000)


def part1(a):
    pass


def part2(a):
    pass


if __name__ == "__main__":
    DAY = "00"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums = [list(map(int, line.split())) for line in f]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, nums)
    time_print_results("Part 2", part2, nums)
