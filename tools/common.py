def primes_until(n: int) -> list[int]:
    """
    Complexity:
        - time: O(n log log n)
            - each multiple of p between p*p and n is moved `int(n/p) - p + 1`
            - we sum `n / p` over $p < sqrt n`
                - `n * sum_over_p(1/p) = O(n log log sqrt n) = O(n log log n)` (Mertens 2nd theorem)
            - we sum `-p` over `p < sqrt n`
                - `sum_over_p p = O(n / log n)` (using the density `1 / ln x` around x of the primes)
        - space: O(pi n) = O(n / log n)
            - composite2prime: O(pi sqrt n) = O(sqrt(n) / log n)
    """
    primes: list[int] = []
    composite2prime: dict[int, list[int]] = {}
    p_candidate = 2
    while p_candidate <= n:
        if p_candidate not in composite2prime:
            # new prime found
            primes.append(p_candidate)
            # register the smallest composite number not yet marked, of which p_candidate is a factor
            # do it only for at most n
            if p_candidate * p_candidate <= n:
                composite2prime[p_candidate * p_candidate] = [p_candidate]
        else:
            for p in composite2prime[p_candidate]:
                # register new composite numbers before deleting the current entry
                # do it only for at most n
                if (p + p_candidate > n):
                    continue
                composite2prime.setdefault(p + p_candidate, []).append(p)
            del composite2prime[p_candidate]
        p_candidate += 1
    return primes
