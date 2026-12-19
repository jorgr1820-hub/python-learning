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


if __name__ == "__main__":
    print(bubble_sort([5, 2, 8, 1, 4]))
