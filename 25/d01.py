from pathlib import Path

from tools.tools import time_print_results


def solve(rotations: list[int], start: int, size: int) -> tuple[int, int]:
    """
    Complexity:
        - time: O(r)
        - space: O(1)
    """
    through_zero_count = 0
    zero_count = 0
    pos = start
    for r in rotations:
        was_zero = pos == 0
        turns, pos = divmod(pos + r, size)
        through_zero_count += abs(turns)
        if pos == 0:
            zero_count += 1
            through_zero_count += 1
        # adjustment for edge cases
        if (turns < 0 and was_zero) or (turns > 0 and pos == 0):
            through_zero_count -= 1
    return zero_count, through_zero_count

# TODO: closed form ?

if __name__ == "__main__":
    DAY = "01"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        nums: list[int] = [(-1 if line[0] == "L" else 1) * int(line[1:]) for line in f]

    DIAL_START_POS = 50
    DIAL_SIZE = 100

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1 and 2", solve, nums, DIAL_START_POS, DIAL_SIZE)
