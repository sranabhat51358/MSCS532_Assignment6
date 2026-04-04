"""
stack.py

Array-based Stack implementation.

A stack is a linear data structure that follows the
LIFO (Last In, First Out) principle — the last element pushed
onto the stack is the first one to be removed (like a stack of plates).

Classes:
    Stack - Supports push, pop, and peek operations.
"""


class Stack:
    def __init__(self):
        """
        Initialize an empty stack.

        Internally uses a Python list where the end of the list
        acts as the "top" of the stack, enabling O(1) push and pop.
        """
        self.stack = []

    def push(self, value) -> None:
        """
        Add an element to the top of the stack.

        Args:
            value: The element to push.

        Time Complexity: O(1) — appending to the end of a list is constant time.
        """
        self.stack.append(value)

    def pop(self):
        """
        Remove and return the element at the top of the stack.

        Returns:
            The most recently pushed element.

        Raises:
            IndexError: If the stack is empty (stack underflow).

        Time Complexity: O(1) — removing from the end of a list is constant time.
        """
        # Guard against underflow before attempting removal
        if self.is_empty():
            raise IndexError("Stack is empty.")
        return self.stack.pop()

    def peek(self):
        """
        Return the top element without removing it.

        This is useful when you need to inspect the most recent value
        without consuming it (e.g., checking a bracket before deciding to pop).

        Returns:
            The element at the top of the stack.

        Raises:
            IndexError: If the stack is empty.

        Time Complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("Stack is empty.")
        # Index -1 gives the last element (top of the stack)
        return self.stack[-1]

    def is_empty(self) -> bool:
        """
        Check whether the stack has no elements.

        Returns:
            True if the stack is empty, False otherwise.
        """
        return len(self.stack) == 0

    def __str__(self) -> str:
        """Return a string representation of the stack from bottom to top."""
        return str(self.stack)
