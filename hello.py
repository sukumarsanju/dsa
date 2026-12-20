def has_pair_with_sum(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1

    return False


print(has_pair_with_sum([1, 2, 4, 7, 11], 9))  # True
