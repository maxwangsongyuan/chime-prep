"""
Linked List Basics Template - Practice File

TODO: Implement linked list operations
- Basic traversal and length
- Insert at head/tail/position
- Delete at head/tail/position/by value
- Reverse list (iterative and recursive)
- Find middle (slow/fast pointers)
- Detect cycle (Floyd's algorithm)
- Find cycle start
- Remove nth from end
- Merge two sorted lists
- Check if palindrome
- Find intersection
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def traverse(head):
    """
    Basic traversal - visit all nodes.

    Args:
        head: head of linked list

    Returns:
        list of values in order
    """
    # TODO: Traverse and collect values
    #     result = []
    #     current = head
    #
    #     while current:
    #         result.append(current.val)
    #         current = current.next
    #
    #     return result

    pass


def get_length(head):
    """
    Get length of linked list.

    Args:
        head: head of linked list

    Returns:
        number of nodes
    """
    # TODO: Count nodes
    #     length = 0
    #     current = head
    #
    #     while current:
    #         length += 1
    #         current = current.next
    #
    #     return length

    pass


def insert_at_head(head, val):
    """
    Insert node at head.

    Args:
        head: current head
        val: value to insert

    Returns:
        new head
    """
    # TODO: Create new node and point to old head
    #     new_node = ListNode(val)
    #     new_node.next = head
    #     return new_node

    pass


def insert_at_tail(head, val):
    """
    Insert node at tail.

    Args:
        head: head of list
        val: value to insert

    Returns:
        head (same head, list modified)
    """
    # TODO: Handle empty list
    #     if not head:
    #         return ListNode(val)

    # TODO: Traverse to end and insert
    #     current = head
    #     while current.next:
    #         current = current.next
    #
    #     current.next = ListNode(val)
    #     return head

    pass


def insert_at_position(head, val, position):
    """
    Insert node at specific position (0-indexed).

    Args:
        head: head of list
        val: value to insert
        position: index to insert at

    Returns:
        new head
    """
    # TODO: Handle insert at head (position 0)
    #     if position == 0:
    #         return insert_at_head(head, val)

    # TODO: Traverse to position-1 and insert
    #     current = head
    #     for _ in range(position - 1):
    #         if not current:
    #             return head  # Position out of bounds
    #         current = current.next
    #
    #     if not current:
    #         return head
    #
    #     # Insert after current
    #     new_node = ListNode(val)
    #     new_node.next = current.next
    #     current.next = new_node
    #
    #     return head

    pass


def delete_at_head(head):
    """
    Delete node at head.

    Args:
        head: current head

    Returns:
        new head
    """
    # TODO: Handle empty list
    #     if not head:
    #         return None

    # TODO: Return next node as new head
    #     return head.next

    pass


def delete_at_tail(head):
    """
    Delete node at tail.

    Args:
        head: head of list

    Returns:
        head (possibly None if was single node)
    """
    # TODO: Handle empty or single node
    #     if not head or not head.next:
    #         return None

    # TODO: Traverse to second-to-last node
    #     current = head
    #     while current.next.next:
    #         current = current.next
    #
    #     # Remove last node
    #     current.next = None
    #     return head

    pass


def delete_at_position(head, position):
    """
    Delete node at specific position (0-indexed).

    Args:
        head: head of list
        position: index to delete

    Returns:
        new head
    """
    # TODO: Handle delete at head
    #     if position == 0:
    #         return delete_at_head(head)

    # TODO: Traverse to position-1 and skip next node
    #     current = head
    #     for _ in range(position - 1):
    #         if not current or not current.next:
    #             return head  # Position out of bounds
    #         current = current.next
    #
    #     if not current or not current.next:
    #         return head
    #
    #     # Skip next node
    #     current.next = current.next.next
    #     return head

    pass


def delete_by_value(head, val):
    """
    Delete first node with given value.

    Args:
        head: head of list
        val: value to delete

    Returns:
        new head
    """
    # TODO: Handle empty list
    #     if not head:
    #         return None

    # TODO: Handle delete at head
    #     if head.val == val:
    #         return head.next

    # TODO: Find node before target and skip target
    #     current = head
    #     while current.next:
    #         if current.next.val == val:
    #             current.next = current.next.next
    #             return head
    #         current = current.next
    #
    #     return head  # Value not found

    pass


def reverse_iterative(head):
    """
    Reverse linked list iteratively.

    Args:
        head: head of list

    Returns:
        new head (old tail)
    """
    # TODO: Use three pointers: prev, current, next
    #     prev = None
    #     current = head
    #
    #     while current:
    #         # Save next node
    #         next_node = current.next
    #
    #         # Reverse pointer
    #         current.next = prev
    #
    #         # Move pointers forward
    #         prev = current
    #         current = next_node
    #
    #     return prev  # New head

    pass


def reverse_recursive(head):
    """
    Reverse linked list recursively.

    Args:
        head: head of list

    Returns:
        new head
    """
    # TODO: Base case - empty or single node
    #     if not head or not head.next:
    #         return head

    # TODO: Reverse rest of list
    #     new_head = reverse_recursive(head.next)

    # TODO: Reverse current node's pointer
    #     head.next.next = head
    #     head.next = None

    # TODO: Return new head
    #     return new_head

    pass


def find_middle(head):
    """
    Find middle node using slow/fast pointers.

    Args:
        head: head of list

    Returns:
        middle node (for even length, returns second middle)
    """
    # TODO: Initialize slow and fast pointers
    #     slow = fast = head

    # TODO: Move slow 1 step, fast 2 steps
    #     while fast and fast.next:
    #         slow = slow.next
    #         fast = fast.next.next

    # TODO: Return slow (middle node)
    #     return slow

    pass


def has_cycle(head):
    """
    Detect if linked list has a cycle using Floyd's algorithm.

    Args:
        head: head of list

    Returns:
        True if cycle exists, False otherwise
    """
    # TODO: Handle empty or single node
    #     if not head or not head.next:
    #         return False

    # TODO: Initialize slow and fast pointers
    #     slow = head
    #     fast = head.next

    # TODO: Move pointers until they meet or fast reaches end
    #     while slow != fast:
    #         if not fast or not fast.next:
    #             return False
    #         slow = slow.next
    #         fast = fast.next.next

    # TODO: Return True if they met
    #     return True

    pass


def detect_cycle(head):
    """
    Find the node where cycle begins.

    Args:
        head: head of list

    Returns:
        node where cycle starts, or None if no cycle
    """
    # TODO: Handle empty or single node
    #     if not head or not head.next:
    #         return None

    # TODO: Detect cycle using slow/fast pointers
    #     slow = fast = head
    #
    #     while fast and fast.next:
    #         slow = slow.next
    #         fast = fast.next.next
    #
    #         if slow == fast:
    #             # Cycle found, find start
    #             slow = head
    #             while slow != fast:
    #                 slow = slow.next
    #                 fast = fast.next
    #             return slow

    # TODO: No cycle found
    #     return None

    pass


def remove_nth_from_end(head, n):
    """
    Remove nth node from end using two pointers.

    Args:
        head: head of list
        n: position from end (1-indexed)

    Returns:
        new head
    """
    # TODO: Use dummy head to handle edge cases
    #     dummy = ListNode(0)
    #     dummy.next = head
    #     slow = fast = dummy

    # TODO: Move fast n+1 steps ahead
    #     for _ in range(n + 1):
    #         if not fast:
    #             return head  # n out of bounds
    #         fast = fast.next

    # TODO: Move both until fast reaches end
    #     while fast:
    #         slow = slow.next
    #         fast = fast.next

    # TODO: slow is now before node to delete
    #     slow.next = slow.next.next

    # TODO: Return new head
    #     return dummy.next

    pass


def merge_two_lists(l1, l2):
    """
    Merge two sorted linked lists.

    Args:
        l1: head of first sorted list
        l2: head of second sorted list

    Returns:
        head of merged sorted list
    """
    # TODO: Use dummy head for clean code
    #     dummy = ListNode(0)
    #     current = dummy

    # TODO: Compare and attach smaller node
    #     while l1 and l2:
    #         if l1.val <= l2.val:
    #             current.next = l1
    #             l1 = l1.next
    #         else:
    #             current.next = l2
    #             l2 = l2.next
    #         current = current.next

    # TODO: Attach remaining nodes
    #     current.next = l1 if l1 else l2

    # TODO: Return merged list
    #     return dummy.next

    pass


def is_palindrome(head):
    """
    Check if linked list is palindrome.

    Args:
        head: head of list

    Returns:
        True if palindrome, False otherwise
    """
    # TODO: Find middle using slow/fast pointers
    #     slow = fast = head
    #     while fast and fast.next:
    #         slow = slow.next
    #         fast = fast.next.next

    # TODO: Reverse second half
    #     second_half = reverse_iterative(slow)

    # TODO: Compare first half with reversed second half
    #     first_half = head
    #     while second_half:
    #         if first_half.val != second_half.val:
    #             return False
    #         first_half = first_half.next
    #         second_half = second_half.next

    # TODO: Return True if all matched
    #     return True

    pass


def get_intersection_node(headA, headB):
    """
    Find intersection node of two linked lists.

    Args:
        headA: head of first list
        headB: head of second list

    Returns:
        intersection node or None
    """
    # TODO: Handle empty lists
    #     if not headA or not headB:
    #         return None

    # TODO: Initialize two pointers
    #     pA, pB = headA, headB

    # TODO: Traverse both lists
    #     # When pA reaches end, switch to headB
    #     # When pB reaches end, switch to headA
    #     # They will meet at intersection or both reach None
    #     while pA != pB:
    #         pA = pA.next if pA else headB
    #         pB = pB.next if pB else headA

    # TODO: Return intersection node (or None)
    #     return pA

    pass


def remove_duplicates_sorted(head):
    """
    Remove duplicates from sorted linked list.

    Args:
        head: head of sorted list

    Returns:
        head of list with duplicates removed
    """
    # TODO: Handle empty list
    #     if not head:
    #         return None

    # TODO: Traverse and skip duplicates
    #     current = head
    #     while current and current.next:
    #         if current.val == current.next.val:
    #             # Skip duplicate
    #             current.next = current.next.next
    #         else:
    #             current = current.next

    # TODO: Return head
    #     return head

    pass


def partition_list(head, x):
    """
    Partition list: nodes < x before nodes >= x.

    Args:
        head: head of list
        x: partition value

    Returns:
        new head of partitioned list
    """
    # TODO: Create two dummy heads
    #     before_head = ListNode(0)
    #     after_head = ListNode(0)
    #     before = before_head
    #     after = after_head

    # TODO: Partition nodes
    #     current = head
    #     while current:
    #         if current.val < x:
    #             before.next = current
    #             before = before.next
    #         else:
    #             after.next = current
    #             after = after.next
    #         current = current.next

    # TODO: Connect two lists
    #     after.next = None  # Important: end the list
    #     before.next = after_head.next

    # TODO: Return new head
    #     return before_head.next

    pass


# Helper functions for testing
def create_linked_list(arr):
    """Create linked list from array."""
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_array(head):
    """Convert linked list to array."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def create_cycle(head, pos):
    """Create cycle in linked list at position pos."""
    if pos == -1 or not head:
        return head

    tail = head
    cycle_node = None
    index = 0

    while tail.next:
        if index == pos:
            cycle_node = tail
        tail = tail.next
        index += 1

    if index == pos:
        cycle_node = tail

    if cycle_node:
        tail.next = cycle_node

    return head


# Test your implementation
if __name__ == "__main__":
    # Test 1: Traverse
    head1 = create_linked_list([1, 2, 3, 4, 5])
    assert traverse(head1) == [1, 2, 3, 4, 5]
    print("✓ Test 1: Traverse → [1, 2, 3, 4, 5]")

    # Test 2: Get Length
    head2 = create_linked_list([1, 2, 3])
    assert get_length(head2) == 3
    print("✓ Test 2: Get Length → 3")

    # Test 3: Insert at Head
    head3 = create_linked_list([2, 3, 4])
    head3 = insert_at_head(head3, 1)
    assert linked_list_to_array(head3) == [1, 2, 3, 4]
    print("✓ Test 3: Insert at Head → [1, 2, 3, 4]")

    # Test 4: Insert at Tail
    head4 = create_linked_list([1, 2, 3])
    head4 = insert_at_tail(head4, 4)
    assert linked_list_to_array(head4) == [1, 2, 3, 4]
    print("✓ Test 4: Insert at Tail → [1, 2, 3, 4]")

    # Test 5: Insert at Position
    head5 = create_linked_list([1, 2, 4])
    head5 = insert_at_position(head5, 3, 2)
    assert linked_list_to_array(head5) == [1, 2, 3, 4]
    print("✓ Test 5: Insert at Position → [1, 2, 3, 4]")

    # Test 6: Delete at Head
    head6 = create_linked_list([1, 2, 3])
    head6 = delete_at_head(head6)
    assert linked_list_to_array(head6) == [2, 3]
    print("✓ Test 6: Delete at Head → [2, 3]")

    # Test 7: Delete at Tail
    head7 = create_linked_list([1, 2, 3])
    head7 = delete_at_tail(head7)
    assert linked_list_to_array(head7) == [1, 2]
    print("✓ Test 7: Delete at Tail → [1, 2]")

    # Test 8: Delete at Position
    head8 = create_linked_list([1, 2, 3, 4])
    head8 = delete_at_position(head8, 2)
    assert linked_list_to_array(head8) == [1, 2, 4]
    print("✓ Test 8: Delete at Position → [1, 2, 4]")

    # Test 9: Delete by Value
    head9 = create_linked_list([1, 2, 3, 4])
    head9 = delete_by_value(head9, 3)
    assert linked_list_to_array(head9) == [1, 2, 4]
    print("✓ Test 9: Delete by Value → [1, 2, 4]")

    # Test 10: Reverse Iterative
    head10 = create_linked_list([1, 2, 3, 4, 5])
    head10 = reverse_iterative(head10)
    assert linked_list_to_array(head10) == [5, 4, 3, 2, 1]
    print("✓ Test 10: Reverse Iterative → [5, 4, 3, 2, 1]")

    # Test 11: Reverse Recursive
    head11 = create_linked_list([1, 2, 3, 4, 5])
    head11 = reverse_recursive(head11)
    assert linked_list_to_array(head11) == [5, 4, 3, 2, 1]
    print("✓ Test 11: Reverse Recursive → [5, 4, 3, 2, 1]")

    # Test 12: Find Middle (odd length)
    head12 = create_linked_list([1, 2, 3, 4, 5])
    middle = find_middle(head12)
    assert middle.val == 3
    print("✓ Test 12: Find Middle (odd) → 3")

    # Test 13: Find Middle (even length)
    head13 = create_linked_list([1, 2, 3, 4])
    middle = find_middle(head13)
    assert middle.val == 3  # Second middle
    print("✓ Test 13: Find Middle (even) → 3")

    # Test 14: Has Cycle (no cycle)
    head14 = create_linked_list([1, 2, 3, 4])
    assert has_cycle(head14) == False
    print("✓ Test 14: Has Cycle (no) → False")

    # Test 15: Has Cycle (has cycle)
    head15 = create_linked_list([3, 2, 0, -4])
    create_cycle(head15, 1)  # Tail connects to node at index 1
    assert has_cycle(head15) == True
    print("✓ Test 15: Has Cycle (yes) → True")

    # Test 16: Detect Cycle Start
    head16 = create_linked_list([3, 2, 0, -4])
    cycle_node = head16.next  # Save node at index 1
    create_cycle(head16, 1)
    detected = detect_cycle(head16)
    assert detected == cycle_node
    print("✓ Test 16: Detect Cycle Start → node at index 1")

    # Test 17: Remove Nth from End
    head17 = create_linked_list([1, 2, 3, 4, 5])
    head17 = remove_nth_from_end(head17, 2)
    assert linked_list_to_array(head17) == [1, 2, 3, 5]
    print("✓ Test 17: Remove Nth from End → [1, 2, 3, 5]")

    # Test 18: Merge Two Sorted Lists
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    merged = merge_two_lists(l1, l2)
    assert linked_list_to_array(merged) == [1, 1, 2, 3, 4, 4]
    print("✓ Test 18: Merge Two Lists → [1, 1, 2, 3, 4, 4]")

    # Test 19: Is Palindrome (yes)
    head19 = create_linked_list([1, 2, 2, 1])
    assert is_palindrome(head19) == True
    print("✓ Test 19: Is Palindrome (yes) → True")

    # Test 20: Is Palindrome (no)
    head20 = create_linked_list([1, 2, 3])
    assert is_palindrome(head20) == False
    print("✓ Test 20: Is Palindrome (no) → False")

    # Test 21: Get Intersection Node
    # Create intersection: [4,1,8,4,5] and [5,6,1,8,4,5]
    common = create_linked_list([8, 4, 5])
    headA = ListNode(4)
    headA.next = ListNode(1)
    headA.next.next = common

    headB = ListNode(5)
    headB.next = ListNode(6)
    headB.next.next = ListNode(1)
    headB.next.next.next = common

    intersection = get_intersection_node(headA, headB)
    assert intersection == common
    print("✓ Test 21: Get Intersection Node → node with value 8")

    # Test 22: Remove Duplicates from Sorted List
    head22 = create_linked_list([1, 1, 2, 3, 3])
    head22 = remove_duplicates_sorted(head22)
    assert linked_list_to_array(head22) == [1, 2, 3]
    print("✓ Test 22: Remove Duplicates → [1, 2, 3]")

    # Test 23: Partition List
    head23 = create_linked_list([1, 4, 3, 2, 5, 2])
    head23 = partition_list(head23, 3)
    result = linked_list_to_array(head23)
    # All values < 3 should come before values >= 3
    idx = 0
    while idx < len(result) and result[idx] < 3:
        idx += 1
    assert all(x >= 3 for x in result[idx:])
    print("✓ Test 23: Partition List (x=3) → values < 3 before values >= 3")

    # Test 24: Empty List
    head24 = create_linked_list([])
    assert get_length(head24) == 0
    assert traverse(head24) == []
    print("✓ Test 24: Empty List → length 0, traverse []")

    # Test 25: Single Node
    head25 = create_linked_list([1])
    assert get_length(head25) == 1
    middle = find_middle(head25)
    assert middle.val == 1
    print("✓ Test 25: Single Node → length 1, middle is itself")

    print("\nAll tests passed! 🎉")
