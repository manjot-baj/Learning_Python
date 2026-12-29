def two_sum_indices(nums, target):
    seen = {}  # maps value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []  # No pair found


def two_sum_values(nums, target):
    seen = set()

    for num in nums:
        complement = target - num
        if complement in seen:
            return (complement, num)
        seen.add(num)

    return None


# Example
nums = [2, 7, 11, 15]

print(two_sum_indices(nums, 9))
# Output: [0, 1]  (because nums[0] + nums[1] == 2 + 7 == 9)

print(two_sum_values(nums, 9))
# Output: (2, 7)
