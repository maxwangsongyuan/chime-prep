"""
Doubly Linked List Template - Practice File

TODO: Implement doubly linked list operations
- Node class with prev and next pointers
- Insert at head
- Insert at tail
- Delete node (O(1) with node reference!)
- Insert after node
- Reverse doubly linked list
- DoublyLinkedList class with dummy nodes
- LRU Cache implementation
- Browser History implementation
"""


class Node:
    """Node for doubly linked list."""
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev


def insert_at_head(head, val):
    """
    Insert node at the beginning.

    Args:
        head: current head of the list
        val: value to insert

    Returns:
        new head of the list
    """
    # TODO: Create new node
    #     new_node = Node(val)

    # TODO: Update pointers
    #     if head:
    #         new_node.next = head
    #         head.prev = new_node

    # TODO: Return new head
    #     return new_node

    pass


def insert_at_tail(head, val):
    """
    Insert node at the end.

    Args:
        head: head of the list
        val: value to insert

    Returns:
        head of the list (unchanged)
    """
    # TODO: Create new node
    #     new_node = Node(val)

    # TODO: Handle empty list
    #     if not head:
    #         return new_node

    # TODO: Traverse to the end
    #     current = head
    #     while current.next:
    #         current = current.next

    # TODO: Update pointers
    #     current.next = new_node
    #     new_node.prev = current

    # TODO: Return original head
    #     return head

    pass


def delete_node(node):
    """
    Delete a node given only the node itself.
    KEY ADVANTAGE: O(1) time with only node reference!

    Args:
        node: node to delete

    Returns:
        None (modifies list in-place)
    """
    # TODO: Handle null node
    #     if not node:
    #         return

    # TODO: Update previous node's next pointer
    #     if node.prev:
    #         node.prev.next = node.next

    # TODO: Update next node's prev pointer
    #     if node.next:
    #         node.next.prev = node.prev

    # TODO: Clean up (optional but good practice)
    #     node.prev = None
    #     node.next = None

    pass


def delete_node_with_head(head, node):
    """
    Delete node and return new head (in case deleted node was head).

    Args:
        head: current head
        node: node to delete

    Returns:
        new head (may be different if deleted head)
    """
    # TODO: Handle deleting head
    #     if node == head:
    #         new_head = head.next
    #         if new_head:
    #             new_head.prev = None
    #         return new_head

    # TODO: Delete non-head node
    #     delete_node(node)
    #     return head

    pass


def insert_after(node, val):
    """
    Insert new node after given node.

    Args:
        node: node to insert after
        val: value to insert

    Returns:
        new node
    """
    # TODO: Handle null node
    #     if not node:
    #         return None

    # TODO: Create new node
    #     new_node = Node(val)

    # TODO: Update new node's pointers
    #     new_node.prev = node
    #     new_node.next = node.next

    # TODO: Update next node's prev pointer (if exists)
    #     if node.next:
    #         node.next.prev = new_node

    # TODO: Update current node's next pointer
    #     node.next = new_node

    # TODO: Return new node
    #     return new_node

    pass


def reverse(head):
    """
    Reverse doubly linked list.

    Args:
        head: head of the list

    Returns:
        new head of reversed list
    """
    # TODO: Handle empty or single node
    #     if not head or not head.next:
    #         return head

    # TODO: Initialize pointers
    #     current = head
    #     new_head = None

    # TODO: Traverse and swap next/prev for each node
    #     while current:
    #         # Swap next and prev
    #         current.prev, current.next = current.next, current.prev
    #
    #         # Move to next node (which is now prev)
    #         new_head = current
    #         current = current.prev

    # TODO: Return new head
    #     return new_head

    pass


def find_node(head, val):
    """
    Find first node with given value.

    Args:
        head: head of the list
        val: value to find

    Returns:
        node with value, or None if not found
    """
    # TODO: Traverse list
    #     current = head
    #     while current:
    #         if current.val == val:
    #             return current
    #         current = current.next

    # TODO: Not found
    #     return None

    pass


class DoublyLinkedList:
    """
    Doubly linked list with dummy head and tail.
    Eliminates null checks for head/tail operations!
    """
    def __init__(self):
        # TODO: Initialize dummy head and tail
        #     self.head = Node(0)  # Dummy head
        #     self.tail = Node(0)  # Dummy tail
        #     self.head.next = self.tail
        #     self.tail.prev = self.head
        #     self.size = 0
        pass

    def add_first(self, val):
        """Add at beginning (after dummy head)."""
        # TODO: Create new node
        #     node = Node(val)

        # TODO: Update new node's pointers
        #     node.prev = self.head
        #     node.next = self.head.next

        # TODO: Update neighboring nodes
        #     self.head.next.prev = node
        #     self.head.next = node

        # TODO: Update size
        #     self.size += 1

        pass

    def add_last(self, val):
        """Add at end (before dummy tail)."""
        # TODO: Create new node
        #     node = Node(val)

        # TODO: Update new node's pointers
        #     node.next = self.tail
        #     node.prev = self.tail.prev

        # TODO: Update neighboring nodes
        #     self.tail.prev.next = node
        #     self.tail.prev = node

        # TODO: Update size
        #     self.size += 1

        pass

    def remove(self, node):
        """Remove given node (guaranteed to exist between dummies)."""
        # TODO: Update neighboring nodes
        #     node.prev.next = node.next
        #     node.next.prev = node.prev

        # TODO: Update size
        #     self.size -= 1

        pass

    def remove_first(self):
        """Remove first real node (after dummy head)."""
        # TODO: Check if list is empty
        #     if self.size == 0:
        #         return None

        # TODO: Get first node
        #     node = self.head.next

        # TODO: Remove it
        #     self.remove(node)

        # TODO: Return removed value
        #     return node.val

        pass

    def remove_last(self):
        """Remove last real node (before dummy tail)."""
        # TODO: Check if list is empty
        #     if self.size == 0:
        #         return None

        # TODO: Get last node
        #     node = self.tail.prev

        # TODO: Remove it
        #     self.remove(node)

        # TODO: Return removed value
        #     return node.val

        pass

    def get_size(self):
        """Return number of nodes."""
        # TODO: Return size
        #     return self.size
        pass

    def to_list(self):
        """Convert to Python list for easy testing."""
        # TODO: Traverse from head.next to tail
        #     result = []
        #     current = self.head.next
        #     while current != self.tail:
        #         result.append(current.val)
        #         current = current.next
        #     return result

        pass


class LRUNode:
    """Node for LRU cache."""
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache using doubly linked list + hash map.

    Structure:
    - Hash map: key → node (O(1) lookup)
    - Doubly linked list: maintains access order
    - Most recent at head, least recent at tail
    """
    def __init__(self, capacity):
        # TODO: Initialize capacity and cache
        #     self.capacity = capacity
        #     self.cache = {}  # key → node

        # TODO: Initialize dummy head and tail
        #     self.head = LRUNode(0, 0)
        #     self.tail = LRUNode(0, 0)
        #     self.head.next = self.tail
        #     self.tail.prev = self.head

        pass

    def _add_to_head(self, node):
        """Add node right after dummy head (most recent)."""
        # TODO: Update new node's pointers
        #     node.prev = self.head
        #     node.next = self.head.next

        # TODO: Update neighboring nodes
        #     self.head.next.prev = node
        #     self.head.next = node

        pass

    def _remove_node(self, node):
        """Remove node from list."""
        # TODO: Update neighboring nodes
        #     node.prev.next = node.next
        #     node.next.prev = node.prev

        pass

    def _move_to_head(self, node):
        """Move existing node to head (mark as recently used)."""
        # TODO: Remove from current position
        #     self._remove_node(node)

        # TODO: Add to head
        #     self._add_to_head(node)

        pass

    def _remove_tail(self):
        """Remove least recently used (before dummy tail)."""
        # TODO: Get LRU node
        #     lru_node = self.tail.prev

        # TODO: Remove it
        #     self._remove_node(lru_node)

        # TODO: Return it
        #     return lru_node

        pass

    def get(self, key):
        """
        Get value and mark as recently used.

        Args:
            key: key to get

        Returns:
            value if found, -1 otherwise
        """
        # TODO: Check if key exists
        #     if key not in self.cache:
        #         return -1

        # TODO: Get node from cache
        #     node = self.cache[key]

        # TODO: Move to head (mark as recently used)
        #     self._move_to_head(node)

        # TODO: Return value
        #     return node.val

        pass

    def put(self, key, val):
        """
        Add/update key-value pair.

        Args:
            key: key to add/update
            val: value to store
        """
        # TODO: Check if key exists (update case)
        #     if key in self.cache:
        #         node = self.cache[key]
        #         node.val = val
        #         self._move_to_head(node)
        #     else:
        #         # Add new key
        #         node = LRUNode(key, val)
        #         self.cache[key] = node
        #         self._add_to_head(node)
        #
        #         # Check capacity
        #         if len(self.cache) > self.capacity:
        #             # Remove LRU
        #             lru = self._remove_tail()
        #             del self.cache[lru.key]

        pass


class BrowserHistory:
    """
    Browser history using doubly linked list.

    Current page is a pointer in the list.
    Can go back (prev) and forward (next).
    """
    def __init__(self, homepage):
        # TODO: Initialize with homepage
        #     self.current = Node(homepage)

        pass

    def visit(self, url):
        """
        Visit new URL (clears forward history).

        Args:
            url: URL to visit
        """
        # TODO: Create new page
        #     new_page = Node(url)

        # TODO: Link to current page
        #     new_page.prev = self.current
        #     self.current.next = new_page

        # TODO: Update current
        #     self.current = new_page

        pass

    def back(self, steps):
        """
        Go back in history.

        Args:
            steps: number of steps to go back

        Returns:
            current URL after going back
        """
        # TODO: Go back up to steps times
        #     while steps > 0 and self.current.prev:
        #         self.current = self.current.prev
        #         steps -= 1

        # TODO: Return current URL
        #     return self.current.val

        pass

    def forward(self, steps):
        """
        Go forward in history.

        Args:
            steps: number of steps to go forward

        Returns:
            current URL after going forward
        """
        # TODO: Go forward up to steps times
        #     while steps > 0 and self.current.next:
        #         self.current = self.current.next
        #         steps -= 1

        # TODO: Return current URL
        #     return self.current.val

        pass


# Helper functions
def create_dll(arr):
    """Create doubly linked list from array."""
    if not arr:
        return None

    head = Node(arr[0])
    current = head

    for val in arr[1:]:
        new_node = Node(val)
        new_node.prev = current
        current.next = new_node
        current = new_node

    return head


def dll_to_list(head):
    """Convert doubly linked list to Python list."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def print_dll(head, label=""):
    """Print doubly linked list."""
    values = dll_to_list(head)
    print(f"{label}{values}")


# Test your implementation
if __name__ == "__main__":
    print("Testing Doubly Linked List Operations:")
    print("=" * 60)

    # Test 1: Insert at head
    head1 = None
    head1 = insert_at_head(head1, 3)
    head1 = insert_at_head(head1, 2)
    head1 = insert_at_head(head1, 1)
    assert dll_to_list(head1) == [1, 2, 3]
    print("✓ Test 1: Insert at head → [1, 2, 3]")

    # Test 2: Insert at tail
    head2 = None
    head2 = insert_at_tail(head2, 1)
    head2 = insert_at_tail(head2, 2)
    head2 = insert_at_tail(head2, 3)
    assert dll_to_list(head2) == [1, 2, 3]
    print("✓ Test 2: Insert at tail → [1, 2, 3]")

    # Test 3: Delete node (middle)
    head3 = create_dll([1, 2, 3, 4, 5])
    node_to_delete = head3.next.next  # Node with value 3
    delete_node(node_to_delete)
    assert dll_to_list(head3) == [1, 2, 4, 5]
    print("✓ Test 3: Delete middle node → [1, 2, 4, 5]")

    # Test 4: Delete head
    head4 = create_dll([1, 2, 3])
    head4 = delete_node_with_head(head4, head4)
    assert dll_to_list(head4) == [2, 3]
    print("✓ Test 4: Delete head → [2, 3]")

    # Test 5: Insert after
    head5 = create_dll([1, 2, 4])
    node = head5.next  # Node with value 2
    insert_after(node, 3)
    assert dll_to_list(head5) == [1, 2, 3, 4]
    print("✓ Test 5: Insert after node → [1, 2, 3, 4]")

    # Test 6: Reverse
    head6 = create_dll([1, 2, 3, 4, 5])
    head6 = reverse(head6)
    assert dll_to_list(head6) == [5, 4, 3, 2, 1]
    print("✓ Test 6: Reverse → [5, 4, 3, 2, 1]")

    # Test 7: Find node
    head7 = create_dll([1, 2, 3, 4, 5])
    found = find_node(head7, 3)
    assert found.val == 3
    assert find_node(head7, 10) is None
    print("✓ Test 7: Find node → found value 3")

    # Test 8: DoublyLinkedList class
    dll = DoublyLinkedList()
    dll.add_first(2)
    dll.add_first(1)
    dll.add_last(3)
    dll.add_last(4)
    assert dll.to_list() == [1, 2, 3, 4]
    assert dll.get_size() == 4
    print("✓ Test 8: DoublyLinkedList add operations → [1, 2, 3, 4]")

    # Test 9: DoublyLinkedList remove
    dll2 = DoublyLinkedList()
    dll2.add_last(1)
    dll2.add_last(2)
    dll2.add_last(3)
    val = dll2.remove_first()
    assert val == 1
    assert dll2.to_list() == [2, 3]
    val = dll2.remove_last()
    assert val == 3
    assert dll2.to_list() == [2]
    print("✓ Test 9: DoublyLinkedList remove → correct behavior")

    # Test 10: LRU Cache
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # Evicts key 2
    assert cache.get(2) == -1
    cache.put(4, 4)  # Evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    print("✓ Test 10: LRU Cache → correct eviction")

    # Test 11: LRU Cache update
    cache2 = LRUCache(2)
    cache2.put(1, 1)
    cache2.put(2, 2)
    cache2.put(1, 10)  # Update key 1
    assert cache2.get(1) == 10
    cache2.put(3, 3)  # Evicts key 2 (1 is most recent)
    assert cache2.get(2) == -1
    print("✓ Test 11: LRU Cache update → correct behavior")

    # Test 12: Browser History
    browser = BrowserHistory("leetcode.com")
    browser.visit("google.com")
    browser.visit("facebook.com")
    browser.visit("youtube.com")
    assert browser.back(1) == "facebook.com"
    assert browser.back(1) == "google.com"
    assert browser.forward(1) == "facebook.com"
    browser.visit("linkedin.com")
    assert browser.forward(2) == "linkedin.com"  # Can't go forward
    assert browser.back(2) == "google.com"
    assert browser.back(7) == "leetcode.com"  # Can't go back more
    print("✓ Test 12: Browser History → correct navigation")

    # Test 13: Empty list operations
    head13 = None
    head13 = reverse(head13)
    assert head13 is None
    assert find_node(None, 5) is None
    print("✓ Test 13: Empty list operations")

    # Test 14: Single node
    head14 = create_dll([1])
    head14 = reverse(head14)
    assert dll_to_list(head14) == [1]
    print("✓ Test 14: Single node reverse → [1]")

    # Test 15: Two nodes
    head15 = create_dll([1, 2])
    head15 = reverse(head15)
    assert dll_to_list(head15) == [2, 1]
    print("✓ Test 15: Two nodes reverse → [2, 1]")

    # Test 16: Verify prev pointers after operations
    head16 = create_dll([1, 2, 3])
    # Check prev pointers
    assert head16.prev is None
    assert head16.next.prev == head16
    assert head16.next.next.prev == head16.next
    print("✓ Test 16: Prev pointers correctly maintained")

    # Test 17: Verify prev pointers after reverse
    head17 = create_dll([1, 2, 3])
    head17 = reverse(head17)
    # Check prev pointers
    assert head17.prev is None
    assert head17.next.prev == head17
    assert head17.next.next.prev == head17.next
    print("✓ Test 17: Prev pointers correct after reverse")

    print("\nAll tests passed! 🎉")
