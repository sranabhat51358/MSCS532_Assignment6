"""
randomized_select.py

Randomized Selection Algorithm (Quickselect with 3-Way Partition)

Goal:
    Find the k-th smallest element in an unsorted array in expected O(n) time.

How it works:
    1. Pick a random pivot element from the current subarray.
    2. Partition the array into three regions:
         - Elements LESS than the pivot    → left of lt
         - Elements EQUAL to the pivot     → between lt and gt
         - Elements GREATER than the pivot → right of gt
    3. Based on where k falls relative to the three regions,
       recurse only into the relevant subarray.

Why 3-way partitioning?
    Standard 2-way Quickselect degrades to O(n²) on arrays with many
    duplicates because equal elements don't get "resolved" — they keep
    participating in future recursions. 3-way partitioning places ALL
    copies of the pivot in their final positions at once, so duplicates
    are handled efficiently in a single pass.

Time Complexity:
    - Expected: O(n)
    - Worst case (extremely unlucky pivot choices): O(n²) — very rare in practice.

Space Complexity:
    O(n) for the copy of the array; O(log n) average recursion depth.
"""

import random


def three_way_partition(arr: list, low: int, high: int) -> tuple:
    """
    Partition arr[low..high] in-place into three regions around a random pivot:
        1. arr[low .. lt-1]  — all values LESS THAN the pivot
        2. arr[lt  .. gt]    — all values EQUAL TO the pivot
        3. arr[gt+1 .. high] — all values GREATER THAN the pivot

    Uses the Dutch National Flag algorithm (Dijkstra, 1976).

    Three pointers are maintained:
        lt  → boundary of the "less-than" region (grows rightward)
        gt  → boundary of the "greater-than" region (shrinks leftward)
        i   → the current element under examination

    The invariant at every step:
        arr[low..lt-1]  < pivot
        arr[lt..i-1]   == pivot
        arr[gt+1..high] > pivot
        arr[i..gt]     not yet examined

    Args:
        arr  (list): The array to partition (modified in-place).
        low  (int):  Left boundary of the subarray.
        high (int):  Right boundary of the subarray.

    Returns:
        tuple: (lt, gt) — the inclusive boundaries of the equal-to-pivot region.
    """
    # Choose a random pivot index to avoid worst-case behavior on sorted inputs
    pivot_index = random.randint(low, high)
    pivot = arr[pivot_index]

    # Swap the chosen pivot to the start so the algorithm begins cleanly
    arr[low], arr[pivot_index] = arr[pivot_index], arr[low]

    # Initialize the three pointers
    lt = low   # everything left of lt is < pivot
    gt = high  # everything right of gt is > pivot
    i = low + 1  # current element being examined (starts just after pivot)

    while i <= gt:
        if arr[i] < pivot:
            # Current element belongs in the less-than region.
            # Swap it with the element at lt (the first position not yet confirmed < pivot),
            # then advance both lt and i to maintain the invariant.
            arr[i], arr[lt] = arr[lt], arr[i]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            # Current element belongs in the greater-than region.
            # Swap it with the element at gt (the last unexamined position),
            # and shrink gt. Do NOT advance i — the swapped element needs examination.
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            # Current element equals the pivot — it's already in the right region.
            # Just advance i; lt and gt stay put.
            i += 1

    # Return the boundaries of the equal-to-pivot region
    return lt, gt


def quickselect(arr: list, low: int, high: int, k: int):
    """
    Recursively find the k-th smallest element within arr[low..high].

    After partitioning, the equal-to-pivot region [lt..gt] is in its
    final sorted position. We then compare k against these boundaries
    to decide which (strictly smaller) subproblem to recurse into.

    Args:
        arr  (list): The working array (modified in-place).
        low  (int):  Left boundary of the current search range.
        high (int):  Right boundary of the current search range.
        k    (int):  The target index (0-based) of the element to find.

    Returns:
        The k-th smallest element in the original array.
    """
    if low <= high:
        # Partition into three regions and get the boundaries of the pivot region
        lt, gt = three_way_partition(arr, low, high)

        if k < lt:
            # k falls in the less-than region — recurse left
            return quickselect(arr, low, lt - 1, k)
        elif k > gt:
            # k falls in the greater-than region — recurse right
            return quickselect(arr, gt + 1, high, k)
        else:
            # k falls within the equal-to-pivot region — the answer is the pivot itself
            return arr[k]


def randomized_select(arr: list, k: int):
    """
    Public wrapper for Quickselect. Finds the k-th smallest element (0-based).

    Makes a copy of the input array so the caller's data is not modified.

    Args:
        arr (list): The input array to search.
        k   (int):  0-based index of the desired smallest element.
                    e.g., k=0 → minimum, k=len(arr)-1 → maximum.

    Returns:
        The k-th smallest value in arr.

    Raises:
        ValueError: If arr is empty.
        IndexError: If k is out of range [0, len(arr)-1].
    """
    if not arr:
        raise ValueError("Array is empty.")
    if k < 0 or k >= len(arr):
        raise IndexError("k is out of bounds.")

    # Work on a copy so the original array remains unchanged
    return quickselect(arr.copy(), 0, len(arr) - 1, k)


# Example usage
if __name__ == "__main__":
    arr = [5, 5, 5, 5, 5, 5, 5]
    print(randomized_select(arr, 3))
