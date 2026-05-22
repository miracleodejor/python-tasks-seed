#!/usr/bin/env -S python3
"""
Sorting algorithms demonstration with operation counting on arrays of various lengths.
"""

import random
from counting_container import CountingList, CountingOrdered
import sortings


if __name__ == "__main__":
    # Define the algorithms to be evaluated
    algorithms = [
        ("Builtin sort (Timsort)", sortings.builtin_sort),
        ("Bubble sort O(N^2)", sortings.bubble_sort),
        ("Quicksort O(N log N)", sortings.quicksort),
    ]

    # на массивах разной длины
    lengths = [10, 100, 1000]

    for length in lengths:
        print(f"--- Array length: {length} ---")
        
        for name, sort_func in algorithms:
            # Reset static counters prior to each execution to ensure independent metrics
            CountingList.reset_stats()
            CountingOrdered.reset_stats()
            raw_data = list(range(length))
            random.shuffle(raw_data)
            
            # Wrap the raw data in counting containers
            data = CountingList([CountingOrdered(e) for e in raw_data])

            # Execute the sorting algorithm
            sort_func(data)

            # Output the performance metrics
            print(
                f"{name} -> Comparisons: {CountingOrdered.comparisons()}, "
                f"Estimated Swaps: {CountingList.likely_swaps()}"
            )