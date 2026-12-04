import operator
from collections.abc import Callable, Sequence
from functools import reduce
from pathlib import Path

from tools.tools import time_print_results


def solve(problem_data: Sequence[Sequence[int]], ops: list[Callable[[int, int], int]]) -> int:
    """
    Complexity:
        - time: O(n m)
        - space: O(1)
    """
    return sum(reduce(ops[i], nums) for i, nums in enumerate(problem_data))


if __name__ == "__main__":
    DAY = "06"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        lines = f.read().splitlines()

    data_p1: list[tuple[int, ...]] = list(
        zip(*(map(int, line.split()) for line in lines[:-1]), strict=True),
    )

    data_p2: list[list[int]] = []
    cols = ["".join(col) for col in zip(*lines[:-1], strict=True)]
    cur_problem_data: list[int] = []
    for col in cols:
        try:
            cur_problem_data.append(int(col))
        except ValueError:
            data_p2.append(cur_problem_data)
            cur_problem_data = []
    data_p2.append(cur_problem_data)

    ops = [operator.mul if c == "*" else operator.add for c in lines[-1].split()]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", solve, data_p1, ops)
    time_print_results("Part 2", solve, data_p2, ops)
