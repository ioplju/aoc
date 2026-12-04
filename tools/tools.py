from time import perf_counter
from typing import Any, Callable

REPEAT_COUNT = 20


def time_print_results(description: str, solver: Callable[..., Any], *args: Any) -> None:
    elapsed_ms = 0.0
    res: Any = None
    for _ in range(REPEAT_COUNT):
        start = perf_counter()
        res2 = solver(*args)
        elapsed_ms += (perf_counter() - start) * 1000
        if res is not None:
            assert res2 == res
        res = res2

    print(f"-- {description} --")
    print(f"Result: {res}")
    print(f"Time: {elapsed_ms / REPEAT_COUNT:.1f} ms")
