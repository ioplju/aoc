from pathlib import Path
from typing import Callable

from tools.tools import time_print_results


def solve(
    actions: list[Callable[[int], int]],
    max_presses: int | None = None,
    limit: int | None = None,
):
    """
    Complexity:
        - notation
            - r the count of reachable numbers
        - time: O(a r)
        - space: O(r)
    """
    seen: set[int] = {0}
    frontier = [0]
    presses = 0
    while frontier and (max_presses is None or presses < max_presses):
        presses += 1
        new_frontier: list[int] = []
        for n in frontier:
            for a in actions:
                new_n = a(n)
                if (limit is not None and new_n >= limit) or new_n in seen:
                    continue
                seen.add(new_n)
                new_frontier.append(new_n)
        frontier = new_frontier
    return sum(seen)


if __name__ == "__main__":
    DAY = "05"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        buttons = f.read().split()

    actions: list[Callable[[int], int]] = []
    for button in buttons:
        match button[1]:
            case "*":
                actions.append(lambda n, a=button[2:-1]: n * int(a))
            case "/":
                actions.append(lambda n, a=button[2:-1]: int(n / int(a)))
            case "o":
                actions.append(lambda n: int(oct(n)[2:]))
            case "b":
                actions.append(lambda n: int(n // 10))
            case _:
                dash_index = button.find("-")
                if dash_index != -1:
                    actions.append(
                        lambda n, a=button[1:dash_index], b=button[dash_index + 2 : -1]: int(
                            str(n).replace(a, b),
                        ),
                    )
                else:
                    actions.append(lambda n, a=button[1:-1]: n * 10 ** len(a) + int(a))

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", solve, actions, 3, None)
    time_print_results("Part 2", solve, actions, None, 10_000)
