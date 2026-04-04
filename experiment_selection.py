"""
experiment_selection.py

Empirical Performance Comparison:
    - Deterministic Selection (Median of Medians)
    - Randomized Selection (Quickselect with 3-Way Partition)

Purpose:
    Algorithms often behave differently in practice than their theoretical
    complexity suggests. This script measures actual wall-clock execution
    time on a variety of input sizes and distributions to reveal how each
    algorithm performs empirically — and where they differ in practice.

Input Distributions Tested:
    - random   : Elements drawn uniformly at random. Typical average case.
    - sorted   : Elements in ascending order. Tests behavior on pre-sorted data.
    - reverse  : Elements in descending order. A common adversarial case.
    - duplicates: Elements chosen from a small set {1,2,3,4,5}. Tests
                  how each algorithm handles heavy duplication.

Key Note:
    Deterministic select guarantees O(n) worst-case but has a higher constant
    factor. Randomized select has O(n) expected time but can degrade to O(n²)
    in theory. This script lets you see which is faster in practice.
"""

import time
import random
from deterministic_select import deterministic_select
from randomized_select import randomized_select


def generate_data(size: int, case_type: str) -> list:
    """
    Generate a test dataset of a given size and distribution.

    Args:
        size      (int): Number of elements in the output list.
        case_type (str): One of "random", "sorted", "reverse", "duplicates".
                         Each tests a different behavioral scenario.

    Returns:
        list: A list of integers with the specified size and distribution.

    Raises:
        ValueError: If case_type is not one of the supported options.
    """
    if case_type == "random":
        # Uniformly random integers — represents the average case
        return [random.randint(0, size) for _ in range(size)]
    elif case_type == "sorted":
        # Already sorted ascending — can expose best or worst case behavior
        return list(range(size))
    elif case_type == "reverse":
        # Sorted descending — a classic adversarial input for naive algorithms
        return list(range(size, 0, -1))
    elif case_type == "duplicates":
        # Only 5 distinct values repeated — tests handling of heavy duplicates.
        # 3-way partitioning shines here; 2-way partitioning would be very slow.
        return [random.choice([1, 2, 3, 4, 5]) for _ in range(size)]
    else:
        raise ValueError("Invalid case type.")


def measure_time(func, arr: list, k: int):
    """
    Run a selection function once and return its wall-clock execution time.

    Uses time.perf_counter() for high-resolution timing (more accurate than
    time.time() for short-duration measurements).

    Args:
        func: A callable with signature func(arr, k) — the selection algorithm.
        arr  (list): The input array to pass to the function.
        k    (int):  The k-th smallest index to search for.

    Returns:
        float: Time taken in seconds (rounded to 6 decimal places).
        str:   An error message string if the function raises an exception.
    """
    try:
        start = time.perf_counter()
        func(arr, k)
        end = time.perf_counter()
        # Round to microseconds for readable output
        return round(end - start, 6)
    except Exception as e:
        # Catch any unexpected runtime errors and report them without crashing
        return f"Error: {str(e)}"


def run_experiments() -> None:
    """
    Run the full benchmark suite across all input sizes and distributions.

    For each (case_type, size) combination:
        1. Generate the test data.
        2. Set k to the median index (size // 2) — a representative, non-trivial target.
        3. Measure the runtime of both algorithms on identical inputs.
        4. Print the results side by side for easy comparison.

    The median index is chosen as the target because it is neither the
    minimum nor the maximum — it exercises the full partitioning logic.
    """
    sizes = [1000, 5000, 10000]                          # input sizes to test
    cases = ["random", "sorted", "reverse", "duplicates"]  # distributions to test

    for case in cases:
        print(f"\n--- Case: {case.upper()} ---")

        for size in sizes:
            arr = generate_data(size, case)
            k = size // 2  # Target the median element

            # Time both algorithms on the same array
            det_time = measure_time(deterministic_select, arr, k)
            rand_time = measure_time(randomized_select, arr, k)

            print(f"Size: {size}")
            print(f"  Deterministic: {det_time}")
            print(f"  Randomized   : {rand_time}")


if __name__ == "__main__":
    run_experiments()
