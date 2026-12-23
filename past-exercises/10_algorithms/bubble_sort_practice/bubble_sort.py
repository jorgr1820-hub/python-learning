def bubble_sort(numbers):
    """Sort the list in place using bubble sort and return it."""
    n = len(numbers)
    for i in range(n):
        # After each pass the largest remaining value is already at the end,
        # so the inner loop can stop i positions earlier.
        for j in range(n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers


def bubble_sort_reverse(numbers):
    """Sort the list in place using bubble sort, walking from the end, and return it."""
    n = len(numbers)
    for i in range(n):
        # Walk backwards from the last index down to i + 1, so after each pass
        # the smallest remaining value has moved to position i.
        for j in range(n - 1, i, -1):
            if numbers[j] < numbers[j - 1]:
                numbers[j], numbers[j - 1] = numbers[j - 1], numbers[j]
    return numbers


if __name__ == "__main__":
    print(bubble_sort([5, 2, 8, 1, 4]))
    print(bubble_sort_reverse([9, 4, 7, 2]))
