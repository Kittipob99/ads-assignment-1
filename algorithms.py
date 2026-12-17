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
print("sum_divisible_in_range")
print("")
print("sum_divisible_in_range(1, 10, 3) :",sum_divisible_in_range(1, 10, 3))
print("")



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
print("find_balance_point")
print("")
print("find_balance_point([1, 7, 3, 6, 5, 6]) :",find_balance_point([1, 7, 3, 6, 5, 6]))
print("find_balance_point([5, 3, -3]) :",find_balance_point([5, 3, -3]))
print("find_balance_point([0, 0, 0]) :",find_balance_point([0, 0, 0]))
print("find_balance_point([42]) :",find_balance_point([42]))
print("find_balance_point([1, 2, 3]) :",find_balance_point([1, 2, 3]))
print("find_balance_point([]) :",find_balance_point([]))
print("")



def has_schedule_conflict(slots):
    """Return True if any two time slots overlap."""

    if len(slots) < 2:
        return False

    # Sort slots by their start time
    slots = sorted(slots)

    # Compare each slot with the previous slot
    for i in range(1, len(slots)):
        if slots[i][0] < slots[i - 1][1]:
            return True

    return False
print("has_schedule_conflict")
print("")
print(has_schedule_conflict([(5, 8), (1, 3), (3, 5)]))
print(has_schedule_conflict([(1, 4), (3, 6)]))
print(has_schedule_conflict([(1, 10), (3, 5)]))
print(has_schedule_conflict([(2, 4), (2, 4)]))
print(has_schedule_conflict([]))
print(has_schedule_conflict([(1, 5)]))
print(has_schedule_conflict([(-5, -1), (-3, 2)]))
