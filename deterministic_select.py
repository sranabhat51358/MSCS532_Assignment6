"""
deterministic_select.py

Deterministic Selection Algorithm — Median of Medians

Goal:
    Find the k-th smallest element in an unsorted array with a
    GUARANTEED worst-case O(n) time complexity.

How it works (high-level):
    1. Divide the array into groups of 5 elements.
    2. Find the median of each group using insertion sort.
    3. Recursively apply the same procedure to find the median of those medians.
    4. Use the result as a pivot for partitioning the full array.
    5. Recurse into the partition that must contain the k-th element.

Why groups of 5?
    Choosing groups of exactly 5 is deliberate and mathematically proven.
    It ensures the pivot is always a "good" one — at least 30% of elements
    are guaranteed to be on each side of the pivot. This prevents the
    algorithm from degenerating the way Quickselect can on bad inputs.
    Groups smaller than 5 (e.g., 3) don't provide a strong enough guarantee;
    groups larger than 5 increase the constant factor without improving the bound.

Time Complexity:
    - Worst case: O(n) — guaranteed, unlike randomized Quickselect.
    - In practice, the large constant factor makes it slower than Quickselect
      for typical inputs. It's preferred when worst-case guarantees are required.

Space Complexity:
    O(n) for the sub-lists created during partitioning; O(log n) recursion depth.
"""


def insertion_sort(arr: list) -> list:
    """
    Sort a small list in-place using insertion sort and return it.

    Insertion sort is chosen here (rather than Python's built-in sort)
    because this function is only ever called on groups of at most 5 elements.
    For very small arrays, insertion sort's O(n²) worst case doesn't matter —
    with n ≤ 5, it has a negligible cost and avoids overhead from fancy sorting.

    How it works:
        Iterate from left to right. For each element, shift larger preceding
        elements one position to the right until the correct insertion position
        is found, then place the element there.

    Args:
        arr (list): A small list of comparable elements.

    Returns:
        list: The same list, sorted in ascending order (sorted in-place).
    """
    for i in range(1, len(arr)):
        key = arr[i]   # The element to be inserted into the sorted portion
        j = i - 1
        # Shift elements that are greater than `key` one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        # Place `key` in its correct sorted position
        arr[j + 1] = key
    return arr


def find_median(arr: list):
    """
    Find and return the median of a small list (size ≤ 5).

    The median is the middle value when the list is sorted.
    For a list of length n, the middle index is n // 2 (integer division),
    which gives the lower median for even-length lists.

    A copy of the list is sorted to avoid modifying the caller's data.

    Args:
        arr (list): A small list of comparable elements (typically ≤ 5 items).

    Returns:
        The median element of the list.
    """
    sorted_arr = insertion_sort(arr.copy())  # sort a copy to preserve the original
    return sorted_arr[len(sorted_arr) // 2]  # return the middle element


def partition(arr: list, pivot) -> tuple:
    """
    Partition arr into three separate lists relative to a given pivot value.

    This is a 3-way partition into distinct sublists (unlike an in-place swap).
    Creating new lists is acceptable here because the Median of Medians algorithm
    works with subproblems defined by value ranges, not index ranges.

    Args:
        arr   (list): The list to partition.
        pivot:        The pivot value to partition around.

    Returns:
        tuple: (low, equal, high) where:
            low   — elements strictly less than pivot
            equal — elements exactly equal to pivot
            high  — elements strictly greater than pivot
    """
    low, equal, high = [], [], []

    for x in arr:
        if x < pivot:
            low.append(x)
        elif x > pivot:
            high.append(x)
        else:
            equal.append(x)  # x == pivot

    return low, equal, high


def median_of_medians(arr: list):
    """
    Compute a guaranteed "good" pivot using the Median of Medians strategy.

    A "good" pivot is one that splits the array into roughly balanced halves,
    ensuring that neither the lower nor upper partition is too large.

    Step-by-step:
        1. If the array has ≤ 5 elements, find its median directly (base case).
        2. Otherwise, divide the array into groups of 5 (the last group may be smaller).
        3. Find the median of each group using insertion sort.
        4. Recursively apply median_of_medians to the list of those medians.
           This recursion guarantees we find the "median of medians" — a pivot
           that is larger than at least ~30% of elements and smaller than ~30%,
           bounding the worst-case partition size.

    Args:
        arr (list): The input array.

    Returns:
        An element that serves as an approximately balanced pivot.
    """
    # Base case: for very small arrays, just find the median directly
    if len(arr) <= 5:
        return find_median(arr)

    # Step 1: Split into groups of 5 (the last group may have fewer than 5 elements)
    groups = [arr[i:i + 5] for i in range(0, len(arr), 5)]

    # Step 2: Find the median of each group — each group has at most 5 elements
    medians = [find_median(group) for group in groups]

    # Step 3: Recursively find the median of the collected medians.
    # This gives us a pivot with strong balance guarantees.
    return median_of_medians(medians)


def deterministic_select(arr: list, k: int):
    """
    Find the k-th smallest element (0-based index) using Median of Medians.

    Unlike randomized Quickselect, this algorithm guarantees O(n) worst-case
    time by always choosing a well-balanced pivot. This comes at the cost of
    a larger constant factor (due to the recursive pivot-finding step).

    Args:
        arr (list): The input array (not modified; sublists are created during recursion).
        k   (int):  0-based index of the desired element.
                    e.g., k=0 → minimum, k=len(arr)-1 → maximum.

    Returns:
        The k-th smallest value in arr.

    Raises:
        ValueError: If arr is empty.
        IndexError: If k is out of range [0, len(arr)-1].
    """
    # Input validation: reject empty arrays and invalid k values
    if not arr:
        raise ValueError("Array is empty.")
    if k < 0 or k >= len(arr):
        raise IndexError("k is out of bounds.")

    # Base case optimization: for tiny arrays, Python's sort is faster
    # than the full Median of Medians overhead (constant factor matters here)
    if len(arr) <= 5:
        return sorted(arr)[k]

    # Step 1: Find a well-balanced pivot using Median of Medians
    pivot = median_of_medians(arr)

    # Step 2: Partition the array into three groups relative to the pivot
    low, equal, high = partition(arr, pivot)

    # Step 3: Determine which partition contains the k-th smallest element
    if k < len(low):
        # k is in the lower partition — recurse on the smaller elements
        return deterministic_select(low, k)
    elif k < len(low) + len(equal):
        # k lands in the equal region — the pivot IS the k-th smallest element
        return pivot
    else:
        # k is in the upper partition — adjust k to be relative to the high subarray
        return deterministic_select(high, k - len(low) - len(equal))


# Example usage
if __name__ == "__main__":
    arr = [12, 3, 5, 7, 4, 19, 26]
    k = 3
    print(f"{k}-th smallest element:", deterministic_select(arr, k))
