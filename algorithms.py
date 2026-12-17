from __future__ import annotations


def sum_divisible_in_range(low, high, k):
    """Return the sum of all integers x in [low, high] divisible by k."""

    if low > high:
        return 0

    first = -((-low) // k)
    last = high // k

    n = last - first + 1

    if n <= 0:
        return 0

    return k * (first + last) * n // 2

print("sum_divisible_in_range(1, 10, 3) :",sum_divisible_in_range(1, 10, 3))



def find_balance_point(weights):
    """Return the smallest index where left sum equals right sum."""

    total = sum(weights)
    left_sum = 0

    for i in range(len(weights)):
        right_sum = total - left_sum - weights[i]

        if left_sum == right_sum:
            return i

        left_sum += weights[i]

    return -1

print("find_balance_point([1, 7, 3, 6, 5, 6]) :",find_balance_point([1, 7, 3, 6, 5, 6]))
print("find_balance_point([5, 3, -3]) :",find_balance_point([5, 3, -3]))
print("find_balance_point([0, 0, 0]) :",find_balance_point([0, 0, 0]))
print("find_balance_point([42]) :",find_balance_point([42]))
print("find_balance_point([1, 2, 3]) :",find_balance_point([1, 2, 3]))
print("find_balance_point([]) :",find_balance_point([]))


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
