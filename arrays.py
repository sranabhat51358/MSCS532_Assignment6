"""
arrays.py

Implementation of basic Array and Matrix data structures.

Note:
    Python lists are used internally, but operations are designed
    to mimic the behavior of static arrays (e.g., bounds checking,
    explicit index-based access and mutation).

Classes:
    Array  - A dynamic array with insert, delete, and access operations.
    Matrix - A 2D grid of values initialized to zero.
"""


class Array:
    def __init__(self):
        """
        Initialize an empty array.

        Internally, self.data is a Python list that simulates
        a contiguous block of memory like a static array.
        """
        self.data = []

    def insert(self, index: int, value) -> None:
        """
        Insert a value at the given index, shifting elements to the right.

        Args:
            index (int): Position at which to insert. Must be in [0, len(data)].
            value: The value to insert.

        Raises:
            IndexError: If index is out of the valid insertion range.

        Time Complexity: O(n) — all elements after the index must shift right.
        """
        # Reject any index that falls outside the valid range [0, len(data)]
        if index < 0 or index > len(self.data):
            raise IndexError("Index out of bounds.")
        self.data.insert(index, value)

    def delete(self, index: int):
        """
        Remove and return the element at the given index.

        Args:
            index (int): Position of the element to delete. Must be in [0, len(data)-1].

        Returns:
            The removed element.

        Raises:
            IndexError: If index is out of bounds.

        Time Complexity: O(n) — elements after the removed index must shift left.
        """
        # Reject invalid indices, including negative and out-of-range ones
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds.")
        return self.data.pop(index)

    def access(self, index: int):
        """
        Return the element at the given index without modifying the array.

        Args:
            index (int): Position to access. Must be in [0, len(data)-1].

        Returns:
            The element at the given position.

        Raises:
            IndexError: If index is out of bounds.

        Time Complexity: O(1) — direct index lookup in a list.
        """
        # Validate bounds before accessing to avoid silent off-by-one bugs
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds.")
        return self.data[index]

    def __str__(self) -> str:
        """Return a string representation of the array contents."""
        return str(self.data)


class Matrix:
    def __init__(self, rows: int, cols: int):
        """
        Initialize a rows x cols matrix filled with zeros.

        Args:
            rows (int): Number of rows.
            cols (int): Number of columns.

        Note:
            Uses a list-of-lists structure where self.data[i][j]
            represents the element at row i, column j.
            No bounds checking is performed on set() or get().
        """
        self.rows = rows
        self.cols = cols
        # Build a 2D grid: rows lists each containing `cols` zeros
        self.data = [[0 for _ in range(cols)] for _ in range(rows)]

    def set(self, i: int, j: int, value) -> None:
        """
        Set the value at position (row i, column j).

        Args:
            i (int): Row index (0-based).
            j (int): Column index (0-based).
            value: Value to assign.

        Note:
            No bounds checking is performed. Passing an out-of-range
            index will raise a native Python IndexError.
        """
        self.data[i][j] = value

    def get(self, i: int, j: int):
        """
        Retrieve the value at position (row i, column j).

        Args:
            i (int): Row index (0-based).
            j (int): Column index (0-based).

        Returns:
            The value stored at (i, j).

        Note:
            No bounds checking is performed. Passing an out-of-range
            index will raise a native Python IndexError.
        """
        return self.data[i][j]

    def __str__(self) -> str:
        """Return each row on its own line for readable matrix display."""
        return "\n".join(str(row) for row in self.data)
