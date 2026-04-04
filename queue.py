"""
queue.py

Array-based Queue implementation.

A queue is a linear data structure that follows the
FIFO (First In, First Out) principle — the first element enqueued
is the first one to be removed (like a line of people waiting).

Classes:
    Queue - Supports enqueue, dequeue, and front operations.
"""


class Queue:
    def __init__(self):
        """
        Initialize an empty queue.

        Internally uses a Python list where:
          - The END of the list is the rear (new elements are added here).
          - The FRONT of the list is index 0 (elements are removed from here).
        """
        self.queue = []

    def enqueue(self, value) -> None:
        """
        Add an element to the rear of the queue.

        Args:
            value: The element to add.

        Time Complexity: O(1) amortized — list.append() is amortized constant time.
        """
        self.queue.append(value)

    def dequeue(self):
        """
        Remove and return the element at the front of the queue.

        Returns:
            The oldest (first-inserted) element in the queue.

        Raises:
            IndexError: If the queue is empty (queue underflow).

        Time Complexity: O(n) — list.pop(0) removes the first element,
        which forces all remaining elements to shift one position to the left.
        For a high-performance queue, consider using collections.deque instead.
        """
        # Guard against underflow before attempting removal
        if self.is_empty():
            raise IndexError("Queue is empty.")
        # pop(0) removes from the front, causing O(n) shifting of remaining elements
        return self.queue.pop(0)

    def front(self):
        """
        Return the front element without removing it.

        Useful for inspecting the next element to be processed
        without actually dequeuing it.

        Returns:
            The element at the front of the queue.

        Raises:
            IndexError: If the queue is empty.

        Time Complexity: O(1) — direct index access.
        """
        if self.is_empty():
            raise IndexError("Queue is empty.")
        return self.queue[0]

    def is_empty(self) -> bool:
        """
        Check whether the queue has no elements.

        Returns:
            True if the queue is empty, False otherwise.
        """
        return len(self.queue) == 0

    def __str__(self) -> str:
        """Return a string representation of the queue from front to rear."""
        return str(self.queue)
