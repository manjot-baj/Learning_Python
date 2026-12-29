def count_occurrences(nums: list[int], max_val: int) -> list[int]:
    freq = [0] * (max_val + 1)

    print(freq, "Outside the Loop")
    for num in nums:
        print(num, "num")
        freq[num] += 1
        print(freq, "Inside the Loop")

    return freq


# Example: values in range 0..5
nums = [2, 1, 2, 5, 2, 1, 0]
counts = count_occurrences(nums, max_val=5)

# print(counts, "count_occurrences")

for value, count in enumerate(counts):
    if count > 0:
        print(f"{value} appears {count} time(s)")
