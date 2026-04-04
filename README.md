# MSCS532 Assignment 6 — Data Structures and Selection Algorithms

A Python implementation of fundamental data structures and selection algorithms with empirical performance analysis.

---

## Project Structure

```
MSCS532_Assignment6/
│
├── arrays.py                # Array and Matrix implementations
├── stack.py                 # Stack (LIFO) implementation
├── queue.py                 # Queue (FIFO) implementation
├── linked_list.py           # Singly Linked List implementation
│
├── randomized_select.py     # Quickselect with 3-Way Partition
├── deterministic_select.py  # Median of Medians (worst-case O(n))
│
├── test_data_structures.py  # Functional tests for all data structures
└── experiment_selection.py  # Performance benchmarks for selection algorithms
```

---

## How to Run

### Prerequisites
- Python 3.6 or higher
- No external libraries required

### Clone project
```bash
git clone https://github.com/sranabhat51358/MSCS532_Assignment6.git
```

### Run Data Structure Tests
```bash
python3 test_data_structures.py
```

This runs functional tests covering normal operations, real-world simulations (undo operations, task scheduling), and edge cases (underflow, out-of-bounds access) for all four data structures.

**Expected output:**
```
=== ARRAY TESTING ===
Initial Array: [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
After inserting 999 at index 5: [0, 10, 20, 30, 40, 999, 50, 60, 70, 80, 90]
...

=== STACK TESTING (Undo Operation Simulation) ===
Undo: close file
Undo: save file
...

=== QUEUE TESTING (Task Scheduling Simulation) ===
Processing: Task1
Processing: Task2
...

=== LINKED LIST TESTING ===
Initial Linked List: 10 -> 20 -> 30 -> 40 -> 50
...
```

### Run Selection Algorithm Benchmarks
```bash
python3 experiment_selection.py
```

This compares the wall-clock execution time of Deterministic and Randomized selection across four input distributions (random, sorted, reverse, duplicates) at sizes 1,000 / 5,000 / 10,000.

**Expected output:**
```
--- Case: RANDOM ---
Size: 1000
  Deterministic: 0.000426
  Randomized   : 0.000329
...

--- Case: DUPLICATES ---
Size: 10000
  Deterministic: 0.001792
  Randomized   : 0.001609
```