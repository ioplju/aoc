from math import ceil, sqrt
from pathlib import Path

from tools.tools import time_print_results


def solve_naive(seed: str, start: int, length: int):
    """
    Complexity:
        - time: O((start + l)^1.5)
            - O(sqrt(start + l)) steps (n)
            - O(start + l) string building
        - space: O(start + l)
    """
    n = 0
    while len(seed) < start + length:
        seed = seed + seed[2 * n : n - 1 if n != 0 else None : -1]
        n += 1
    return seed[start : start + length]


def solve(seed: str, start: int, length: int):
    """
    Complexity:
        - time: O(l log log (start + l))
            - each new_pos is O(sqrt pos)
            - so each new_pos has a bit count of O(sqrt log pos) = O(1/2 log pos)
            - repeating halving => log
        - space: O(l)
    """
    pos_solved: list[int] = [0] * length
    for i in range(length):
        pos = start + i  # WARN: 1-indexed
        while pos > len(seed):
            # pos <= seed + n(n+1)/2 = total_length_after_nth_expansion
            # <=> n(n+1) >= 2(pos - s)
            # <=> 4n(n+1) + 1  = (2n+1)^2 => 8(pos - s) + 1
            # <=> n >= (sqrt(8(pos - s) + 1) -1)/2
            last_expansion_step_size = ceil((sqrt(8 * (pos - len(seed)) + 1) - 1) / 2)
            length_at_last_expansion = (
                len(seed) + last_expansion_step_size * (last_expansion_step_size + 1) // 2
            )
            pos_in_expansion = pos - length_at_last_expansion + last_expansion_step_size
            pos = 2 * last_expansion_step_size - pos_in_expansion
        pos_solved[i] = pos - 1  # 1 to 0-indexed
    return "".join(seed[i] for i in pos_solved)


if __name__ == "__main__":
    DAY = "08"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        seed = f.readline().rstrip().split(": ")[1]
        start = int(f.readline().rstrip().split(": ")[1])
        length = int(f.readline().rstrip().split(": ")[1])

    PWD_START_OFFSET = 100_000_000_000_000

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", solve, seed, start, length)
    time_print_results("Part 2", solve, seed, start + PWD_START_OFFSET, length)
