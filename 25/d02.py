from pathlib import Path

from tools.common import primes_until
from tools.tools import time_print_results


def invalid_ids(start: int, stop: int, *, repeated_twice_only: bool = False) -> list[int]:
    """
    Complexity:
        - notation
            - La/Lo = log start/stop
            - R = stop - start
            - d = divisor
        - time: O(sqrt(R) Lo^2 log log Lo)
            - primes_until: O(Lo log log Lo) time, O(Lo / log Lo) space
            - count of (d, l) pairs:
                - `sum_over_d (Lo - La)/d + 1 ~= sum_over_d Lo/d`
                - `= Lo sum_over_primes_le_Lo 1/p = O(Lo log log Lo)` (Mertens 2nd theorem)
            - h_start and h_stop calculation cost O(Lo)
            - count C of h for a given pair:
                - since h has a length of `p := pattern_len`, `C <= 9*10^(p-1) < 10^p`
                - the target associated to h is `h r`
                    - with `r = (10^(pd) - 1) / (10^p - 1) = 10^0 + .. + 10^(p(d-1))`
                    - so `r >= 10^(p(d-1))` which is also the step between 2 consecutive targets
                    - since `h r in [start; stop]`, `C <= R/r + 1`
                - so `C <= min(10^p, R/10^(p(d-1)) + 1) <= min(10^p, R/10^(p(d-1))) + 1`
                - one bound grows with p while the other shrink and they meet in `R = 10^(pd)`
                - so `C <= R^(1/d) + 1 <= sqrt(R) + 1`
            - the int/str conversion cost:`O(Lo)`
        - space: O(sqrt(R) Lo log log Lo)
            - which is the size of the output too
    """
    start_str = str(start)
    stop_str = str(stop)
    targets: list[int] = []

    # TODO: cache it
    primes = [2] if repeated_twice_only else primes_until(len(stop_str))
    for divisor in primes:
        min_len = len(start_str) + (
            divisor - (len(start_str) % divisor) if len(start_str) % divisor != 0 else 0
        )
        max_len = len(stop_str) - (len(stop_str) % divisor)

        for l in range(min_len, max_len + 1, divisor):
            pattern_len = l // divisor

            # calculate the starting and ending "half" number
            h_start: int
            if l == len(start_str):
                h_start = int(start_str[:pattern_len])
                # if duplicating the half makes it smaller than the start bound, bump it up
                if int(str(h_start) * divisor) < start:
                    h_start += 1
            else:
                h_start = 10 ** (pattern_len - 1)

            h_stop: int
            if l == len(stop_str):
                h_stop = int(stop_str[:pattern_len])
                # if duplicating the half makes it larger than the stop bound, bump it down
                if int(str(h_stop) * divisor) > stop:
                    h_stop -= 1
            else:
                h_stop = 10**pattern_len - 1

            for h in range(h_start, h_stop + 1):
                targets.append(int(str(h) * divisor))

    return list(set(targets))  # keep unique targets (111111 edge case)


# TODO: alternative version using closed forms: for each digit length, sum the repeated patterns
# as an arithmetic series and use inclusion-exclusion over the prime divisors of the length


def part1(ranges: list[tuple[int, int]]) -> int:
    """
    Complexity:
        - time: O(r sqrt(stop - start) log(stop)^2)
        - space: O(sqrt(stop - start) log stop)
    """
    t = 0
    for r in ranges:
        res = invalid_ids(*r, repeated_twice_only=True)
        for a in res:
            t += a
    return t


def part2(ranges: list[tuple[int, int]]) -> int:
    """
    Complexity:
        - time: O(r sqrt(stop - start) log(stop)^2 log log log stop)
        - space: O(sqrt(stop - start) log(stop) log log log stop)
    """
    t = 0
    for r in ranges:
        res = invalid_ids(*r)
        for a in res:
            t += a
    return t


if __name__ == "__main__":
    DAY = "02"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        ranges: list[tuple[int, int]] = [
            (int(start), int(stop))
            for start, stop in (range_.split("-") for range_ in f.read().rstrip("\n").split(","))
        ]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, ranges)
    time_print_results("Part 2", part2, ranges)
