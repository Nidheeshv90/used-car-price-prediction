def find_pairs(nums, target):
    if len(nums) <= 1:
        return []

    num_set = set()
    pairs = set()

    for num in nums:
        complement = target - num
        if complement in num_set:
            # Sort the pair to avoid duplicates
            pair = tuple(sorted((num, complement)))
            pairs.add(pair)
        num_set.add(num)

    return list(pairs)


# Example usage:
nums = [2, 4, 3, 5, 6, -1]
target = 5
print(find_pairs(nums, target))  # Output: [(2, 3), (-1, 6)]