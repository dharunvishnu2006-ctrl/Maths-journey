def max_water(heights):

    if len(heights) < 2:
        return 0

    left = 0
    right = len(heights) - 1
    maximum = 0

    while left < right:
        width = right - left
        water = min(heights[left], heights[right]) * width
        maximum = max(maximum, water)

        # Equal heights: move the left pointer.
        # Moving the shorter wall is safe because
        # keeping it cannot produce more water
        # with a smaller width.
        if heights[left] <= heights[right]:
            left += 1
        else:
            right -= 1

    return maximum


# Test 1: Empty list -> 0
print("Test 1:", max_water([]))

# Test 2: One wall -> 0
print("Test 2:", max_water([5]))

# Test 3: All zero -> 0
print("Test 3:", max_water([0, 0, 0]))

# Test 4: Given example -> 8
print("Test 4:", max_water([2, 5, 3, 4]))

# Test 5: Given challenge -> 18
print("Test 5:", max_water([3, 1, 6, 4, 5, 2, 6]))

# Test 6: My breaking test -> 10
print("Test 6:", max_water([5, 5, 5, 5]))