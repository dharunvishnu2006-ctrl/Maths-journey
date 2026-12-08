def longestOnes(nums, k):
    left = 0
    zeros = 0
    max_length = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length


# Test 1
nums = [1, 0, 1, 1, 0, 1, 0, 1]
print(longestOnes(nums, 1))  # Expected: 4
print(longestOnes(nums, 2))  # Expected: 6

# Test 2: Edge cases
print(longestOnes([1, 1, 1, 1], 2))  # Expected: 4
print(longestOnes([0, 0, 0, 0], 2))  # Expected: 2

# Test 3: Own test
print(longestOnes([0, 0, 1, 1, 1, 0], 1))  # Expected: 4
