from pathlib import Path

from tools.tools import time_print_results


def get_neighbors(matrix: list[list[int]], i: int, j: int) -> list[tuple[int, int]]:
    neighbors: list[tuple[int, int]] = []
    for i_ in range(max(i - 1, 0), min(i + 1, len(matrix) - 1) + 1):
        for j_ in range(max(j - 1, 0), min(j + 1, len(matrix[0]) - 1) + 1):
            if i != i_ or j != j_:
                neighbors.append((i_, j_))
    return neighbors


def adjacency_count(matrix: list[list[bool]]) -> list[list[int]]:
    """
    Returns a matrix of the same shape which counts the adjacents truthy cases.

    Complexity:
        - time: O(nm)
        - space: O(nm)
    """
    adj: list[list[int]] = [[0] * len(matrix[0]) for _ in range(len(matrix))]
    for i in range(len(adj)):
        for j in range(len(adj[0])):
            if matrix[i][j]:
                for x, y in get_neighbors(adj, i, j):
                    adj[x][y] += 1
    return adj

# TODO: padded flat grid -> simple neighbor offsets

def part1(rolls: list[list[bool]], threshold: int):
    """
    Complexity:
        - time: O(nm)
        - space: O(nm)
    """
    adj = adjacency_count(rolls)
    return sum(
        1
        for i in range(len(rolls))
        for j in range(len(rolls[0]))
        if rolls[i][j] and adj[i][j] < threshold
    )


# TODO: part 1 alternative version counting the neighbors of all cells at once with bit-sliced
# adders on one bitmask per row: O(n m / w) with w the word size


def part2(rolls: list[list[bool]], threshold: int):
    """
    Complexity:
        - time: O(nm)
        - space: O(nm)
    """
    rolls = [list(line) for line in rolls]  # copy
    adj = adjacency_count(rolls)
    removed_count = 0

    # not better with a deque
    todo: list[tuple[int, int]] = [
        (i, j)
        for i in range(len(rolls))
        for j in range(len(rolls[0]))
        if rolls[i][j] and adj[i][j] < threshold
    ]

    while todo:
        i, j = todo.pop()
        if rolls[i][j] and adj[i][j] < threshold:
            removed_count += 1
            rolls[i][j] = False
            neighbors = get_neighbors(adj, i, j)
            for x, y in neighbors:
                adj[x][y] -= 1
                if rolls[x][y]:
                    todo.append((x, y))

    return removed_count


if __name__ == "__main__":
    DAY = "04"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        rolls: list[list[bool]] = [[c == "@" for c in line.rstrip("\n")] for line in f]

    THRESHOLD = 4

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, rolls, THRESHOLD)
    time_print_results("Part 2", part2, rolls, THRESHOLD)
