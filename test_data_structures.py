"""
test_data_structures.py

Functional tests for all data structures implemented in this assignment:
    - Array  (arrays.py)
    - Matrix (arrays.py)
    - Stack  (stack.py)
    - Queue  (queue.py)
    - LinkedList (linked_list.py)

Each test function covers:
    - Normal operation (insert, delete, access, traverse)
    - Realistic usage scenarios (e.g., undo operations, task scheduling)
    - Edge cases and error handling (e.g., overflow, underflow, missing elements)

Run this file directly to execute all tests:
    $ python test_data_structures.py
"""

from arrays import Array, Matrix
from stack import Stack
from queue import Queue
from linked_list import LinkedList


# ---------------------------
# ARRAY TESTING
# ---------------------------
def test_array():
    """
    Test the Array class with a mix of normal operations and edge cases.

    Covers:
        - Sequential insertions to build the array.
        - Insertion in the middle (verifies shifting behavior).
        - Deletion from an arbitrary position.
        - Access at the first and last valid indices.
        - Out-of-bounds access to confirm IndexError is raised.
    """
    print("\n=== ARRAY TESTING ===")

    arr = Array()

    # Insert 10 elements at consecutive positions: [0, 10, 20, ..., 90]
    for i in range(10):
        arr.insert(i, i * 10)

    print("Initial Array:", arr)

    # Insert 999 in the middle — all elements at index ≥ 5 should shift right
    arr.insert(5, 999)
    print("After inserting 999 at index 5:", arr)

    # Delete the element at index 3 — the array should shrink by one
    arr.delete(3)
    print("After deleting index 3:", arr)

    # Access the first and last elements to verify boundary access works
    print("First element:", arr.access(0))
    print("Last element:", arr.access(len(arr.data) - 1))

    # Edge case: accessing a non-existent index should raise IndexError
    try:
        arr.access(100)
    except Exception as e:
        print("Handled exception (access):", e)


# ---------------------------
# MATRIX TESTING
# ---------------------------
def test_matrix():
    """
    Test the Matrix class with a multiplication-table fill and element access.

    Covers:
        - Initializing a matrix to all zeros.
        - Setting each cell with computed values (multiplication table).
        - Retrieving a specific cell value by (row, col) index.
    """
    print("\n=== MATRIX TESTING ===")

    rows, cols = 3, 3
    mat = Matrix(rows, cols)

    # Fill the matrix with a multiplication table: mat[i][j] = (i+1) * (j+1)
    # e.g., mat[0][0] = 1, mat[1][2] = 6, mat[2][2] = 9
    for i in range(rows):
        for j in range(cols):
            mat.set(i, j, (i + 1) * (j + 1))

    print("Matrix:\n", mat)

    # Spot-check: element at (2,2) should be (2+1)*(2+1) = 9
    print("Element (2,2):", mat.get(2, 2))


# ---------------------------
# STACK TESTING (Real Scenario)
# ---------------------------
def test_stack():
    """
    Test the Stack class using an "undo operations" simulation.

    In many applications (e.g., text editors), actions are pushed onto a stack
    and then undone in reverse order by popping. This mirrors the LIFO behavior.

    Covers:
        - Pushing multiple actions onto the stack.
        - Popping all elements in reverse insertion order (LIFO verification).
        - Attempting to pop from an empty stack (underflow error handling).
    """
    print("\n=== STACK TESTING (Undo Operation Simulation) ===")

    stack = Stack()

    actions = ["open file", "edit line", "save file", "close file"]

    # Simulate a sequence of user actions being pushed onto the undo history
    for action in actions:
        stack.push(action)

    print("Stack after operations:", stack)

    # Simulate undo: pop in reverse order (most recent action undone first)
    print("\nPerforming Undo Operations:")
    while not stack.is_empty():
        print("Undo:", stack.pop())

    # Edge case: undo on an empty stack — should raise IndexError (stack underflow)
    try:
        stack.pop()
    except Exception as e:
        print("Handled exception (stack underflow):", e)


# ---------------------------
# QUEUE TESTING (Task Scheduling)
# ---------------------------
def test_queue():
    """
    Test the Queue class using a task-scheduling simulation.

    In a task scheduler, tasks are added to the rear of a queue and processed
    from the front in the order they arrive — a classic FIFO use case.

    Covers:
        - Enqueueing multiple tasks.
        - Dequeueing all tasks in the order they were added (FIFO verification).
        - Attempting to dequeue from an empty queue (underflow error handling).
    """
    print("\n=== QUEUE TESTING (Task Scheduling Simulation) ===")

    queue = Queue()

    tasks = ["Task1", "Task2", "Task3", "Task4"]

    # Add tasks to the queue in arrival order
    for task in tasks:
        queue.enqueue(task)

    print("Queue after enqueuing tasks:", queue)

    # Process tasks in FIFO order — Task1 should be processed first
    print("\nProcessing tasks:")
    while not queue.is_empty():
        print("Processing:", queue.dequeue())

    # Edge case: dequeue on an empty queue — should raise IndexError (queue underflow)
    try:
        queue.dequeue()
    except Exception as e:
        print("Handled exception (queue underflow):", e)


# ---------------------------
# LINKED LIST TESTING
# ---------------------------
def test_linked_list():
    """
    Test the LinkedList class with insertions, deletions, and traversal.

    Covers:
        - Building a list by inserting at the tail.
        - Inserting at the head (should become the new first element).
        - Deleting a node from the middle.
        - Attempting to delete a non-existent value (should be a silent no-op).
        - Explicit traversal to verify the final state of the list.
    """
    print("\n=== LINKED LIST TESTING ===")

    ll = LinkedList()

    # Build the list by inserting at the tail: 10 -> 20 -> 30 -> 40 -> 50
    for i in range(1, 6):
        ll.insert_at_tail(i * 10)

    print("Initial Linked List:", ll)

    # Insert at head: 5 should now be the first element
    ll.insert_at_head(5)
    print("After inserting at head:", ll)

    # Delete 30 from the middle: should re-link 20 directly to 40
    ll.delete(30)
    print("After deleting 30:", ll)

    # Delete a value that doesn't exist — should silently do nothing
    ll.delete(100)
    print("After attempting to delete non-existing element:", ll)

    # Traverse and print the list as a Python list for explicit verification
    print("Traversed List:", ll.traverse())


# ---------------------------
# MAIN DRIVER
# ---------------------------
if __name__ == "__main__":
    # Run all test functions in order
    test_array()
    test_matrix()
    test_stack()
    test_queue()
    test_linked_list()
