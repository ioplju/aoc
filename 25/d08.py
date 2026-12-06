from heapq import heapify, heappop, heappush, heappush_max, heappushpop_max, nlargest
from math import prod
from pathlib import Path

from tools.common import UnionFind
from tools.tools import time_print_results


def part1(positions: list[tuple[int, int, int]], n_shortest: int) -> int:
    """
    Complexity:
        - time: O(p^2 log n)
            - shortest_connections building: O(p^2 log(n))
            - unions: O(n alpha(p))
        - space: O(n + p)
    """
    shortest_connections: list[tuple[int, int, int]] = []  # heap
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            squared_dist = (
                (positions[i][0] - positions[j][0]) ** 2
                + (positions[i][1] - positions[j][1]) ** 2
                + (positions[i][2] - positions[j][2]) ** 2
            )
            if len(shortest_connections) == n_shortest:
                _ = heappushpop_max(shortest_connections, (squared_dist, i, j))
            else:
                heappush_max(shortest_connections, (squared_dist, i, j))

    uf = UnionFind(len(positions))
    for _, i, j in shortest_connections:
        _ = uf.union(i, j)
    return prod(nlargest(3, uf.sizes))


# TODO: part 1 alternative version selecting the n_shortest connections with a quickselect
# (expected O(p^2) time but O(p^2) space) instead of a heap (O(p^2 log n))


def part2_a(positions: list[tuple[int, int, int]]) -> int:
    """
    Uses a similar structure to part1 using the Kruskal algorithm.

    Complexity:
        - time: O(p^2 log p)
            - connection building + sorting: O(p^2 log p)
            - unions: O(p^2 alpha(p))
        - space: O(p^2)
    """
    connections: list[tuple[int, int, int]] = []
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            # the squared distance is cheaper to calculate than a distance
            squared_dist = (
                (positions[i][0] - positions[j][0]) ** 2
                + (positions[i][1] - positions[j][1]) ** 2
                + (positions[i][2] - positions[j][2]) ** 2
            )
            connections.append((squared_dist, i, j))
    connections.sort()

    # Kruskal algorithm
    uf = UnionFind(len(positions))
    last_connection = connections[0][1], connections[0][2]
    for _, i, j in connections:
        if uf.union(i, j):
            last_connection = (i, j)
            if uf.is_merged:
                break

    return positions[last_connection[0]][0] * positions[last_connection[1]][0]


def part2_b(positions: list[tuple[int, int, int]]) -> int:
    """
    Same as A but it sorts lazily connections using a heap.
    It helps because we stop once all positions are connected.

    Complexity:
        - time: O(p^2 log p)
            - connection building + heapifying O(p^2)
            - unions: O(p^2 log p)
        - space: O(p^2)
    """
    connections: list[tuple[int, int, int]] = []
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            # the squared distance is cheaper to calculate than a distance
            squared_dist = (
                (positions[i][0] - positions[j][0]) ** 2
                + (positions[i][1] - positions[j][1]) ** 2
                + (positions[i][2] - positions[j][2]) ** 2
            )
            connections.append((squared_dist, i, j))
    heapify(connections)

    # Kruskal algorithm with lazy sorting
    uf = UnionFind(len(positions))
    last_connection = connections[0][1], connections[0][2]
    while not uf.is_merged:
        _, i, j = heappop(connections)
        if uf.union(i, j):
            last_connection = (i, j)

    return positions[last_connection[0]][0] * positions[last_connection[1]][0]


def part2_c(positions: list[tuple[int, int, int]]) -> int:
    """
    Uses Prim algorithm with a heap.

    Complexity:
        - time: O(p^2 log p)
        - space: O(p^2)
    """
    best_costs_edges: list[tuple[int | float, int, int]] = [(0, 0, 0)]
    best_cost: list[int | float] = [float("inf")] * len(positions)
    best_cost[0] = 0
    heaviest = (-1, 0, 0)
    unprocessed = set(range(len(positions)))
    while unprocessed:
        cost, cur_pos, cur_neighbor = heappop(best_costs_edges)
        if cur_pos not in unprocessed:
            continue
        unprocessed.remove(cur_pos)
        if cost > heaviest[0]:
            heaviest = (cost, cur_pos, cur_neighbor)
        for pos2 in range(len(positions)):
            if pos2 not in unprocessed:
                continue
            cost2 = (
                (positions[cur_pos][0] - positions[pos2][0]) ** 2
                + (positions[cur_pos][1] - positions[pos2][1]) ** 2
                + (positions[cur_pos][2] - positions[pos2][2]) ** 2
            )
            if cost2 < best_cost[pos2]:
                best_cost[pos2] = cost2
                heappush(best_costs_edges, (cost2, pos2, cur_pos))

    return positions[heaviest[1]][0] * positions[heaviest[2]][0]


def part2_d(positions: list[tuple[int, int, int]]) -> int:
    """
    Same as C but it uses an array scan instead of a heap.
    It's better because E = V^2 (c = p^2).

    Complexity:
        - time: O(p^2)
        - space: O(p)
    """
    best_cost: list[int | float] = [float("inf")] * len(positions)
    best_cost[0] = 0
    best_neighbor: list[int] = [0] * len(positions)
    heaviest = (-1, 0, 0)
    unprocessed = set(range(len(positions)))
    while unprocessed:
        cur_pos = min(unprocessed, key=best_cost.__getitem__)
        unprocessed.remove(cur_pos)
        if best_cost[cur_pos] > heaviest[0]:
            heaviest = (best_cost[cur_pos], cur_pos, best_neighbor[cur_pos])
        for pos2 in range(len(positions)):
            if pos2 not in unprocessed:
                continue
            cost = (
                (positions[cur_pos][0] - positions[pos2][0]) ** 2
                + (positions[cur_pos][1] - positions[pos2][1]) ** 2
                + (positions[cur_pos][2] - positions[pos2][2]) ** 2
            )
            if cost < best_cost[pos2]:
                best_cost[pos2] = cost
                best_neighbor[pos2] = cur_pos

    return positions[heaviest[1]][0] * positions[heaviest[2]][0]


if __name__ == "__main__":
    DAY = "08"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        positions: list[tuple[int, int, int]] = [
            (int(x), int(y), int(z)) for x, y, z in (line.split(",") for line in f)
        ]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1", part1, positions, 1_000)
    time_print_results("Part 2: Kruskal", part2_a, positions)
    time_print_results("Part 2: Kruskal (lazy sorting)", part2_b, positions)
    time_print_results("Part 2: Prim (heap)", part2_c, positions)
    time_print_results("Part 2: Prim (array)", part2_d, positions)
