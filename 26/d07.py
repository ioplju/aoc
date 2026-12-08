from fractions import Fraction
from pathlib import Path

from tools.tools import time_print_results


def substitute(
    equation: dict[str, Fraction], solved_eq: dict[str, dict[str, Fraction]],
) -> dict[str, Fraction]:
    """
    Complexity:
        - time: O(e s)
        - space: O(1)
    """
    new_eq = equation.copy()
    for var, coeff in equation.items():
        if var not in solved_eq:
            continue
        del new_eq[var]
        for substitution_var, substitution_coeff in solved_eq[var].items():
            new_eq[substitution_var] = new_eq.get(substitution_var, 0) + coeff * substitution_coeff
            if new_eq[substitution_var] == 0:
                del new_eq[substitution_var]
    return new_eq


def solve_system(equations: list[dict[str, int]], targets: list[str]) -> dict[str, int]:
    """
    Notes:
        - early exiting once all targets are solved doesn't experimentally improve the perf

    Complexity:
        - notation:
            - n: the equation count
            - s: number of solved equations (equations substituted in others)
            - u_p: variable "used by pivot and in solved" count
            - v: size of an equation (number of variables)
        - time: O((s + u_p) n v) = O(n^3) if the expressions are dense
            - `eq = substitute()`: O(v * s)
            - pivot search: O(v)
            - `solved[pivot] =`: O(v)
            - early exit: O(1)
            - solution update loop: O(u_p)
            - `solved[solved_var] = substitute()`: O(v)
            - `used_in_solved.setdefault()`: O(v)
            - so for each equation: O((s + u_p) v)
        - space: O(s v)
    """
    solved: dict[str, dict[str, Fraction]] = {}
    used_in_solved: dict[str, set[str]] = {}
    for eq in equations:
        # cast ints to fractions and substitute with known variables
        eq = substitute({var: Fraction(coeff) for var, coeff in eq.items()}, solved)

        # find the pivot with the fewest dependencies (better than arbitrary choice)
        pivot = None
        min_deps = len(solved) + 1
        for var in eq:
            dep_count = len(used_in_solved.get(var, ()))
            if var != "" and dep_count < min_deps:
                pivot = var
                min_deps = dep_count
        if pivot is None:
            continue

        solved[pivot] = {
            var: Fraction(-coeff) / eq[pivot] for var, coeff in eq.items() if var != pivot
        }
        for var in solved[pivot]:
            if var != "":
                used_in_solved.setdefault(var, set()).add(pivot)

        # updates solutions in `solved`
        for solved_var in used_in_solved.pop(pivot, set()):
            solution = solved[solved_var]
            if pivot in solution:
                solved[solved_var] = substitute(solution, {pivot: solved[pivot]})
                for var in solved[solved_var]:
                    if var != "":
                        used_in_solved.setdefault(var, set()).add(solved_var)

    return {target: int(solved[target].get("", 0)) for target in targets}


# TODO: solve the system for variable starting points then calculate the answer for each target


def solve(
    equations_x: list[dict[str, int]],
    equations_y: list[dict[str, int]],
    targets: list[str],
) -> dict[str, tuple[int, int]]:
    xs = solve_system(equations_x, targets)
    ys = solve_system(equations_y, targets)
    return {target: (xs[target], ys[target]) for target in targets}


if __name__ == "__main__":
    DAY = "07"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        equations_x: list[dict[str, int]] = []
        equations_y: list[dict[str, int]] = []
        for line in f.read().splitlines():
            if "at" in line:
                target, pos_str = line.split(" is at ")
                x_str, y_str = pos_str.split(",")
                equations_x.append({target: 1, "": -int(x_str)})
                equations_y.append({target: 1, "": -int(y_str)})
            elif "between" in line:
                target, bounds = line.split(" is between ")
                bound1, bound2 = bounds.split(" and ")
                equations_x.append({target: 2, bound1: -1, bound2: -1})
                equations_y.append({target: 2, bound1: -1, bound2: -1})
            else:  # from
                target, offset_anchor_str = line.split(" is ")
                offset_str, anchor = offset_anchor_str.split(" from ")
                x_str, y_str = offset_str.split(",")
                equations_x.append({target: 1, anchor: -1, "": -int(x_str)})
                equations_y.append({target: 1, anchor: -1, "": -int(y_str)})

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1 and 2", solve, equations_x, equations_y, ["SHOVEL", "X"])
