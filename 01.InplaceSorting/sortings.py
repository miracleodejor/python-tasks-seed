"""
Sorting algorithms
"""


def builtin_sort(data):
    """
    Standard library sorting algorithm


    :param data: data to sort inplace
    :type data: list[BasicType] or other indexable sequence[BasicType]
    """
    if isinstance(data, list):
        data.sort()
    else:  # assume it is counting container
        # TODO: скормить корректно, или оставить эту идею, и
        # сделать less & swap
        data._array.sort()


def bubble_sort(data):
    """
    O(N^2) in-place sorting algorithm


    :param data: data to sort inplace
    :type data: list[BasicType] or other indexable sequence[BasicType]
    """
    n = len(data)
    if n <= 1:
        return

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        
        if not swapped:
            break


def _quicksort_helper(data, low, high):
    """Internal recursive helper for quicksort (Lomuto partition scheme)"""
    if low < high:
        pi = _partition(data, low, high)
        _quicksort_helper(data, low, pi - 1)
        _quicksort_helper(data, pi + 1, high)


def _partition(data, low, high):
    """Lomuto partition scheme"""
    pivot = data[high]
    i = low - 1

    for j in range(low, high):
        if data[j] <= pivot:
            i += 1
            data[i], data[j] = data[j], data[i]

    data[i + 1], data[high] = data[high], data[i + 1]
    return i + 1


def quicksort(data):
    """
    O(N log N) in-place sorting algorithm


    :param data: data to sort inplace
    :type data: list[BasicType] or other indexable sequence[BasicType]
    """
    if len(data) > 1:
        _quicksort_helper(data, 0, len(data) - 1)