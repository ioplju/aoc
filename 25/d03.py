from pathlib import Path

from tools.tools import time_print_results


def part1_naive(banks: list[list[int]]) -> int:
    """
    Complexity:
        - time: O(b n)
        - space: O(1)
    """
    tot = 0
    for bank in banks:
        max_1 = max_2 = i_1 = i_2 = 0
        for i, bat in enumerate(bank):
            if bat > max_1:
                i_2, max_2 = i_1, max_1
                i_1, max_1 = i, bat
            elif bat > max_2 or i_2 < i_1:
                i_2, max_2 = i, bat
        if i_1 < i_2:
            tot += max_1 * 10 + max_2
        else:
            tot += max_2 * 10 + max_1
    return tot


def select_digits(digits: list[int], count_to_keep: int) -> int:
    """
    Finds the largest number formed by keeping exactly `count_to_keep` digits
    while preserving relative order. Works in arbitrary large base.

    Complexity:
        - time: O(d)
        - space: O(c)
    """
    assert len(digits) >= count_to_keep
    drops_allowed = len(digits) - count_to_keep
    stack: list[int] = []
    for d in digits:
        while drops_allowed > 0 and stack and stack[-1] < d:
            _ = stack.pop()
            drops_allowed -= 1
        if len(stack) < count_to_keep:
            stack.append(d)
        else:
            drops_allowed -= 1
    # TODO: use reduce
    return sum(d * 10**i for i, d in enumerate(reversed(stack)))


def part1(banks: list[list[int]]) -> int:
    """
    Complexity:
        - time: O(b n)
        - space: O(1)
    """
    return sum(select_digits(bank, count_to_keep=2) for bank in banks)


def part2(banks: list[list[int]]) -> int:
    """
    Complexity:
        - time: O(b n)
        - space: O(1)
    """
    return sum(select_digits(bank, count_to_keep=12) for bank in banks)


if __name__ == "__main__":
    DAY = "03"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums: list[list[int]] = [list(map(int, line.rstrip("\n"))) for line in f]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1_naive, nums)
    time_print_results("Part 1 with part2", part1, nums)
    time_print_results("Part 2", part2, nums)
