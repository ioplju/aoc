def primes_until(n: int) -> list[int]:
    """
    Complexity:
        - time: O(n log log n)
            - each multiple of p between p*p and n is moved `int(n/p) - p + 1`
            - we sum `n / p` over `p < sqrt n`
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
                if p + p_candidate > n:
                    continue
                composite2prime.setdefault(p + p_candidate, []).append(p)
            del composite2prime[p_candidate]
        p_candidate += 1
    return primes


class UnionFind:
    """
    Union-Find structure with path compression and union by size.

    Space complexity: O(n)
    """

    def __init__(self, n: int):
        self.parents: list[int] = list(range(n))
        self.sizes: list[int] = [1] * n  # a merged node has a size of 0
        self.is_merged: bool = n <= 1  # all elements are in one tree

    def find(self, i: int) -> int:
        """
        Complexity:
            - time: O(alpha(n)) amortized (inverse Ackermann function)
            - space: O(1)
        """
        current = i
        while current != self.parents[current]:
            current = self.parents[current]

        root = current
        current = i
        while current != root:
            next_ = self.parents[current]
            self.parents[current] = root
            current = next_

        return root

    def union(self, i: int, j: int) -> bool:
        """
        Union the trees containing respectively i and j.

        Returns whether or not a union has been done.

        Complexity:
            - time: O(alpha(n)) amortized (inverse Ackermann function)
            - space: O(1)
        """
        if self.is_merged:
            return False

        root_i, root_j = self.find(i), self.find(j)

        if root_i == root_j:
            return False

        # attach the smaller tree to the larger tree
        if self.sizes[root_i] < self.sizes[root_j]:
            root_i, root_j = root_j, root_i
        self.parents[root_j] = root_i
        self.sizes[root_i] += self.sizes[root_j]
        self.sizes[root_j] = 0

        if self.sizes[root_i] == len(self.sizes):
            self.is_merged = True
        return True
