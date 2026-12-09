
def min_eating_speed(piles, h):
    left = 1
    right = max(piles)

    while left < right:
        mid = (left + right) // 2

        hours = sum((p + mid - 1) // mid for p in piles)

        if hours <= h:
            right = mid
        else:
            left = mid + 1

    return left


# Examples
print(min_eating_speed([3, 6, 7, 11], 8))
print(min_eating_speed([30, 11, 23, 4, 20], 5))
print(min_eating_speed([30, 11, 23, 4, 20], 6))

# Hand example
print(min_eating_speed([4, 9], 5))

# Edge cases
print(min_eating_speed([5], 5))
print(min_eating_speed([100], 1))
