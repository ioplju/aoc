from pathlib import Path

from tools.tools import time_print_results


def solve(splitters: list[list[bool]], entry: int) -> tuple[int, int]:
    """
    Complexity:
        - notation
            - splitters is a matrix of d rows and n columns
        - time: O(d n)
        - space: O(n)
    """
    beams = [(entry, 1)]
    split_count = 0
    for depth in range(len(splitters)):
        new_beams: list[tuple[int, int]] = []
        for i_beam, count in beams:
            if splitters[depth][i_beam]:
                split_count += 1
                # left beam
                if i_beam != 0 and not splitters[depth][i_beam - 1]:
                    # we add or not the b - 1 beam at the right place
                    if not new_beams or new_beams[-1][0] < i_beam - 1:
                        new_beams.append((i_beam - 1, count))
                    else:  # new_beams[-1][0] == b - 1
                        new_beams[-1] = (new_beams[-1][0], new_beams[-1][1] + count)
                # right beam
                if i_beam != len(splitters[0]) - 1 and not splitters[depth][i_beam + 1]:
                    new_beams.append((i_beam + 1, count))
            elif not new_beams or new_beams[-1][0] != i_beam:
                new_beams.append((i_beam, count))
            else:
                new_beams[-1] = (new_beams[-1][0], new_beams[-1][1] + count)
        beams = new_beams
    return split_count, sum(count for _, count in beams)


# TODO: alternative version using a memoized DFS which jumps to the next splitter of a column
# (bisect on the splitter rows of each column): O(s log s) with s the number of splitters


if __name__ == "__main__":
    DAY = "07"
    with Path(__file__).with_name(f"d{DAY}.in").open() as f:
        lines = f.read().splitlines()
    entry = lines[0].index("S")
    splitters: list[list[bool]] = [[c == "^" for c in line] for line in lines[1:]]

    print(f"----- Day {DAY} -----")
    time_print_results("Part 1 and 2", solve, splitters, entry)
