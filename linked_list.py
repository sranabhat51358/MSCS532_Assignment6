"""
linked_list.py

Singly Linked List implementation.

In a singly linked list, each node holds a value and a pointer to the
next node in the sequence. Unlike arrays, elements are NOT stored in
contiguous memory — each node can live anywhere in memory and is
connected only through its `next` pointer.

Classes:
    Node       - A single element in the linked list.
    LinkedList - Manages the chain of nodes via a `head` pointer.
"""


class Node:
    def __init__(self, data):
        """
        Initialize a single linked list node.

        Args:
            data: The value to store in this node.

        Attributes:
            data: The actual value held by this node.
            next: A pointer to the next node in the list.
                  Initialized to None, meaning this node is currently the tail.
        """
        self.data = data
        # By default, a newly created node points to nothing (it's isolated)
        self.next = None


class LinkedList:
    def __init__(self):
        """
        Initialize an empty linked list.

        Attributes:
            head: A pointer to the first node in the list.
                  None indicates the list is empty.
        """
        # head is None when the list has no nodes yet
        self.head = None

    def insert_at_head(self, data) -> None:
        """
        Insert a new node at the beginning of the list.

        The new node's `next` pointer is set to the current head,
        and then `head` is updated to point to the new node.

        Args:
            data: The value to store in the new node.

        Time Complexity: O(1) — no traversal needed; head is directly updated.
        """
        new_node = Node(data)
        # Link the new node to the existing first node (or None if list is empty)
        new_node.next = self.head
        # The new node is now the first node in the list
        self.head = new_node

    def insert_at_tail(self, data) -> None:
        """
        Insert a new node at the end of the list.

        Traverses the entire list to find the last node,
        then attaches the new node after it.

        Args:
            data: The value to store in the new node.

        Time Complexity: O(n) — must walk to the end of the list.
        """
        new_node = Node(data)

        # If the list is empty, the new node becomes the head directly
        if not self.head:
            self.head = new_node
            return

        # Walk through the list until we reach the last node (next is None)
        temp = self.head
        while temp.next:
            temp = temp.next
        # Attach the new node after the current last node
        temp.next = new_node

    def delete(self, key) -> None:
        """
        Delete the first node whose data matches the given key.

        If the key is not found, the list is left unchanged (silent no-op).

        Args:
            key: The value to search for and remove.

        Time Complexity: O(n) — in the worst case, must traverse the whole list.
        """
        temp = self.head

        # Special case: the node to delete is the head node
        if temp and temp.data == key:
            # Update head to skip the first node, effectively removing it
            self.head = temp.next
            return

        # General case: search for the node while keeping track of the previous node
        # We need `prev` so we can re-link around the deleted node
        prev = None
        while temp and temp.data != key:
            prev = temp       # remember the node before the one we're examining
            temp = temp.next  # move forward to the next node

        # If temp is None, we reached the end without finding the key — do nothing
        if temp is None:
            return

        # Re-link: skip over `temp` by connecting `prev` directly to `temp.next`
        prev.next = temp.next

    def traverse(self) -> list:
        """
        Collect all node values into a Python list and return it.

        Walks the list from head to tail, appending each node's data.
        Does not modify the list.

        Returns:
            list: All elements in order from head to tail.

        Time Complexity: O(n) — visits every node once.
        """
        elements = []
        temp = self.head
        while temp:
            elements.append(temp.data)
            temp = temp.next  # advance to the next node
        return elements

    def __str__(self) -> str:
        """Return a visual arrow-linked representation of the list."""
        return " -> ".join(map(str, self.traverse()))
