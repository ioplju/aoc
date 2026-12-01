def primes_until(n: int) -> list[int]:
    """
    Complexity:
        - time: O(n log log n)
        - space: O(n)
    """
    primes: list[int] = []
    composite2prime: dict[int, list[int]] = {}
    p_candidate = 2
    while p_candidate <= n:
        if p_candidate not in composite2prime:
            # new prime found
            composite2prime[p_candidate * p_candidate] = [p_candidate]
            primes.append(p_candidate)
        else:
            for p in composite2prime[p_candidate]:
                # preparation for large numbers
                composite2prime.setdefault(p + p_candidate, []).append(p)
            del composite2prime[p_candidate]  # no longer useful
        p_candidate += 1
    return primes
