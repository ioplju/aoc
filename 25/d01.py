from pathlib import Path

from tools.tools import time_print_results

DIAL_START_POS = 50
DIAL_SIZE = 100


def part1(rotations: list[int]) -> int:
    """
    Complexity:
        - time: O(r)
        - space: O(1)
    """
    count = 0
    pos = DIAL_START_POS
    for r in rotations:
        pos = (pos + r) % DIAL_SIZE
        if pos == 0:
            count += 1
    return count


def part2(rotations: list[int]) -> int:
    """
    Complexity:
        - time: O(r)
        - space: O(1)
    """
    count = 0
    pos = DIAL_START_POS
    for r in rotations:
        was_zero = pos == 0
        turns, pos = divmod(pos + r, DIAL_SIZE)
        count += abs(turns)
        if pos == 0:
            count += 1
        # adjustment for edge cases
        if (turns < 0 and was_zero) or (turns > 0 and pos == 0):
            count -= 1
    return count


if __name__ == "__main__":
    DAY = "01"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums: list[int] = [(-1 if line[0] == "L" else 1) * int(line[1:]) for line in f]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, nums)
    time_print_results("Part 2", part2, nums)
