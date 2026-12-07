def bubble_sort(arr):
    """Sort a list in ascending order using bubble sort with early exit.

    Args:
        arr: List of comparable elements to sort.

    Returns:
        The sorted list.
    """
    # This function has been refactored for better efficiency with early exit.
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def sum_of_squares(numbers):
    """Calculate the sum of squares of all numbers in the given iterable.

    Args:
        numbers: Iterable of numeric values.

    Returns:
        The sum of the squares of all numbers.
    """
    # This function has been simplified using a generator expression with sum().
    return sum(x ** 2 for x in numbers)


if __name__ == "__main__":
    sample_numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Sorted:", bubble_sort(sample_numbers))
    print("Sum of squares:", sum_of_squares([1, 2, 3, 4, 5]))