"""Two-pointer example: find whether a sorted list has a pair summing to target."""


def has_pair_with_sum(numbers: list[int], target: int) -> bool:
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


if __name__ == "__main__":
    print(has_pair_with_sum([1, 2, 4, 7, 11], 9))  # True
