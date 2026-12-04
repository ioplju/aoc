from pathlib import Path

from tools.tools import time_print_results


def get_target(code: str, start: int, pattern_len: int) -> str:
    """
    Complexity:
        - time: O(c / p)
        - space: O(c / p)
    """
    for c in code[start::pattern_len]:
        if c != "?":
            return c
    return "?"


def min_instructions_a(code: str) -> int:
    """
    Complexity:
        - time: O(c p_max) = O(c^2)
            - outermost loop: O(p_max)
            - middle loop: O(p)
            - get_targets: O(c / p)
            - innermost loop: O(c / p)
        - space: O(c)
    """
    for pattern_len in range(1, len(code) + 1):
        ok = True
        for i_pattern in range(pattern_len):
            target = get_target(code, i_pattern, pattern_len)
            for c in code[i_pattern::pattern_len]:
                if c not in ("?", target):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return pattern_len
    return len(code)  # unreachable


def min_instructions_b(code: str) -> int:
    """
    min_instructions_a more pythonic but get_target get recomputed for each non-? character

    Complexity:
        - time: O(c^2 log c)
            - outermost loop: O(p_max)
            - middle loop: O(p)
            - innermost loop: O(c / p)
            - get_targets: O(c / p)
            - warning: the total isn't c^2 because the middle loop total is `c^2 / p`
        - space: O(c)
    """
    for pattern_len in range(1, len(code) + 1):
        if all(
            c == "?" or c == get_target(code, i_pattern, pattern_len)
            for i_pattern in range(pattern_len)
            for c in code[i_pattern::pattern_len]
        ):
            return pattern_len
    return len(code)  # unreachable


def min_instructions_c(code: str) -> int:
    """
    Complexity:
        - time: O(c p_max) = O(c^2)
        - space: O(c)
    """
    for pattern_len in range(1, len(code) + 1):
        ok = True
        targets: list[str] = ["?"] * pattern_len
        for i, c in enumerate(code):
            if c == "?":
                continue
            i_pattern = i % pattern_len
            if targets[i_pattern] == "?":
                targets[i_pattern] = c
            elif targets[i_pattern] != c:
                ok = False
                break
        if ok:
            return pattern_len
    return len(code)  # unreachable


# TODO: alternative version using an FFT


def part1(barcodes: list[str]) -> int:
    """
    Complexity:
        - time: O(b c^2)
        - space: O(c)
    """
    count = 0
    for code in barcodes:
        count += min_instructions_a(code)
    return count


if __name__ == "__main__":
    DAY = "04"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        barcodes = f.read().splitlines()
    barcode = "".join(barcodes)

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, barcodes)
    time_print_results("Part 2 A", min_instructions_a, barcode)
    time_print_results("Part 2 B", min_instructions_b, barcode)
    time_print_results("Part 2 C", min_instructions_c, barcode)
