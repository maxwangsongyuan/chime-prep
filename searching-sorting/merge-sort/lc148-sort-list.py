"""
LC 148 - Sort List
Difficulty: Medium
Topics: Linked List, Merge Sort, Two Pointers
LeetCode 75: Yes (Fundamental sorting + linked list)

Given the head of a linked list, return the list after sorting it in ascending order.

Example 1:
Input: head = [4,2,1,3]
Output: [1,2,3,4]

Example 2:
Input: head = [-1,5,3,4,0]
Output: [-1,0,3,4,5]

Example 3:
Input: head = []
Output: []

Constraints:
- The number of nodes in the list is in the range [0, 5 * 10^4]
- -10^5 <= Node.val <= 10^5

Follow-up: Can you sort the linked list in O(n log n) time and O(1) memory (constant space complexity)?

Interview Context:
- Tests understanding of merge sort on linked lists
- Shows why merge sort is superior to quick sort for linked lists
- Demonstrates slow/fast pointer technique for finding middle
- Key advantage: O(1) space vs O(n) for arrays
- Common in top tech company interviews
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def sortList(head: ListNode) -> ListNode:
    """
    Merge sort on linked list - O(n log n) time, O(1) space!

    Time: O(n log n) - divide into log n levels, merge n nodes per level
    Space: O(1) - no extra arrays needed! Only O(log n) recursion stack

    Approach:
    1. Base case: empty or single node is already sorted
    2. Find middle using slow/fast pointers
    3. Split list into two halves
    4. Recursively sort each half
    5. Merge the two sorted halves

    Key insight: For linked lists, merge sort is superior to quick sort!
    - Merge sort: O(n log n) guaranteed, O(1) space
    - Quick sort: Hard to implement efficiently on linked lists
    """
    # Base case: empty or single node
    if not head or not head.next:
        return head

    # Find middle of linked list using slow/fast pointers
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Split list into two halves
    mid = slow.next  # Second half starts here
    slow.next = None  # Cut the list in half

    # Recursively sort both halves
    left = sortList(head)
    right = sortList(mid)

    # Merge the sorted halves
    return merge(left, right)


def merge(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Merge two sorted linked lists.

    Time: O(n + m) where n, m are lengths of l1, l2
    Space: O(1) - only use a dummy node

    Approach: Classic two-pointer merge with dummy head
    """
    dummy = ListNode(0)  # Dummy head for easier handling
    current = dummy

    # Merge lists by comparing values
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    # Attach remaining nodes
    current.next = l1 if l1 else l2

    return dummy.next


def sortList_verbose(head: ListNode) -> ListNode:
    """
    Verbose version with detailed step-by-step logging.
    """
    def print_list(node, label=""):
        """Helper to print list."""
        values = []
        current = node
        while current:
            values.append(str(current.val))
            current = current.next
        print(f"{label}[{' -> '.join(values) if values else 'empty'}]")

    def merge_verbose(l1, l2, depth=0):
        """Merge with logging."""
        indent = "  " * depth
        print(f"{indent}Merging:")
        print_list(l1, f"{indent}  Left:  ")
        print_list(l2, f"{indent}  Right: ")

        dummy = ListNode(0)
        current = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next

        current.next = l1 if l1 else l2

        print_list(dummy.next, f"{indent}  Result: ")
        return dummy.next

    def sort_helper(node, depth=0):
        """Sort with logging."""
        indent = "  " * depth

        if not node or not node.next:
            print_list(node, f"{indent}Base case: ")
            return node

        print(f"{indent}Splitting:")
        print_list(node, f"{indent}  Original: ")

        # Find middle
        slow, fast = node, node.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Split
        mid = slow.next
        slow.next = None

        print_list(node, f"{indent}  Left half:  ")
        print_list(mid, f"{indent}  Right half: ")

        # Recursively sort
        left = sort_helper(node, depth + 1)
        right = sort_helper(mid, depth + 1)

        # Merge
        return merge_verbose(left, right, depth)

    print("=" * 60)
    print("Merge Sort on Linked List - Detailed Walkthrough")
    print("=" * 60)
    print_list(head, "Input list: ")
    print("\nSorting process:")
    print("=" * 60)

    result = sort_helper(head, 0)

    print("\n" + "=" * 60)
    print_list(result, "Final sorted list: ")
    print("=" * 60)

    return result


# Helper functions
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
    """Convert linked list to array for easy comparison."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# Test cases
if __name__ == "__main__":
    print("Testing Merge Sort on Linked List:")
    print("=" * 60)

    # Test 1: Standard case
    head1 = create_linked_list([4, 2, 1, 3])
    sorted1 = sortList(head1)
    assert linked_list_to_array(sorted1) == [1, 2, 3, 4]
    print("✓ Test 1: [4,2,1,3] → [1,2,3,4]")

    # Test 2: Multiple elements
    head2 = create_linked_list([-1, 5, 3, 4, 0])
    sorted2 = sortList(head2)
    assert linked_list_to_array(sorted2) == [-1, 0, 3, 4, 5]
    print("✓ Test 2: [-1,5,3,4,0] → [-1,0,3,4,5]")

    # Test 3: Empty list
    head3 = create_linked_list([])
    sorted3 = sortList(head3)
    assert linked_list_to_array(sorted3) == []
    print("✓ Test 3: Empty list → []")

    # Test 4: Single element
    head4 = create_linked_list([1])
    sorted4 = sortList(head4)
    assert linked_list_to_array(sorted4) == [1]
    print("✓ Test 4: Single element [1] → [1]")

    # Test 5: Two elements (reversed)
    head5 = create_linked_list([2, 1])
    sorted5 = sortList(head5)
    assert linked_list_to_array(sorted5) == [1, 2]
    print("✓ Test 5: Two elements [2,1] → [1,2]")

    # Test 6: Already sorted
    head6 = create_linked_list([1, 2, 3, 4, 5])
    sorted6 = sortList(head6)
    assert linked_list_to_array(sorted6) == [1, 2, 3, 4, 5]
    print("✓ Test 6: Already sorted → [1,2,3,4,5]")

    # Test 7: Reverse sorted
    head7 = create_linked_list([5, 4, 3, 2, 1])
    sorted7 = sortList(head7)
    assert linked_list_to_array(sorted7) == [1, 2, 3, 4, 5]
    print("✓ Test 7: Reverse sorted [5,4,3,2,1] → [1,2,3,4,5]")

    # Test 8: Duplicates
    head8 = create_linked_list([3, 1, 4, 1, 5, 9, 2, 6, 5])
    sorted8 = sortList(head8)
    assert linked_list_to_array(sorted8) == [1, 1, 2, 3, 4, 5, 5, 6, 9]
    print("✓ Test 8: With duplicates → [1,1,2,3,4,5,5,6,9]")

    # Test 9: All same values
    head9 = create_linked_list([5, 5, 5, 5, 5])
    sorted9 = sortList(head9)
    assert linked_list_to_array(sorted9) == [5, 5, 5, 5, 5]
    print("✓ Test 9: All same values → [5,5,5,5,5]")

    # Test 10: Negative numbers
    head10 = create_linked_list([-5, 2, -3, 0, 4, -1])
    sorted10 = sortList(head10)
    assert linked_list_to_array(sorted10) == [-5, -3, -1, 0, 2, 4]
    print("✓ Test 10: Negative numbers → [-5,-3,-1,0,2,4]")

    # Test 11: Large list
    import random
    large_arr = [random.randint(-100, 100) for _ in range(100)]
    head11 = create_linked_list(large_arr)
    sorted11 = sortList(head11)
    assert linked_list_to_array(sorted11) == sorted(large_arr)
    print("✓ Test 11: Large list (100 elements) → correctly sorted")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    head_demo = create_linked_list([4, 2, 1, 3])
    sortList_verbose(head_demo)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n log n)")
    print("  - Divide: Find middle using slow/fast → O(n)")
    print("  - Recursion depth: log n levels")
    print("  - Merge at each level: O(n) total work")
    print("  - Total: O(n) × log n = O(n log n)")
    print("\nSpace Complexity: O(1) for extra space!")
    print("  - No temporary arrays needed (unlike array merge sort)")
    print("  - Only O(log n) recursion call stack")
    print("  - This is the KEY advantage of merge sort on linked lists!")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Finding Middle with Slow/Fast Pointers:")
    print("   - Slow moves 1 step, fast moves 2 steps")
    print("   - When fast reaches end, slow is at middle")
    print("   - Initialize: slow = head, fast = head.next")
    print("   - WHY head.next? Ensures slow ends at left middle for even-length lists")
    print("\n2. Splitting the List:")
    print("   - mid = slow.next (start of right half)")
    print("   - slow.next = None (cut the list)")
    print("   - This creates two independent lists for recursion")
    print("\n3. Merging Sorted Lists:")
    print("   - Use dummy head for easier handling")
    print("   - Compare node values, attach smaller one")
    print("   - Use <= for stability (maintain relative order)")
    print("   - Attach remaining nodes at the end")
    print("\n4. Base Case:")
    print("   - Empty list (head == None) → return None")
    print("   - Single node (head.next == None) → return head")

    print("\n" + "=" * 60)
    print("Why Merge Sort for Linked Lists?")
    print("=" * 60)
    print("✓ Merge Sort advantages:")
    print("  • O(n log n) guaranteed (no worst case)")
    print("  • O(1) extra space (no arrays needed!)")
    print("  • Stable sort (preserves order of equal elements)")
    print("  • Natural fit for linked lists (no random access needed)")
    print("\n✗ Quick Sort disadvantages for linked lists:")
    print("  • Harder to pick good pivot (no random access)")
    print("  • Partition operation is complex")
    print("  • O(n²) worst case still possible")
    print("  • Not stable")
    print("\n✗ Heap Sort disadvantages for linked lists:")
    print("  • Requires random access (O(n) to access kth element)")
    print("  • Not natural for linked list structure")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ fast = head instead of head.next → wrong middle for even length")
    print("✓ fast = head.next → ensures left middle")
    print("\n❌ Not cutting the list (slow.next = None) → infinite recursion")
    print("✓ Always set slow.next = None to split")
    print("\n❌ Forgetting base case → stack overflow")
    print("✓ Check if not head or not head.next")
    print("\n❌ Using < instead of <= in merge → loses stability")
    print("✓ Use <= to maintain relative order")
    print("\n❌ Not using dummy head → complex edge case handling")
    print("✓ Dummy head simplifies code")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Mention O(1) space advantage over array merge sort")
    print("• Explain slow/fast pointer technique for finding middle")
    print("• Discuss why merge sort is better than quick sort for linked lists")
    print("• Walk through base case and recursion clearly")
    print("• Test with odd and even length lists")
    print("• Consider edge cases: empty, single node, two nodes")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: Can you achieve O(1) space?")
    print("A: Yes! This solution already does. No extra arrays needed.")
    print("   Only O(log n) recursion stack, which is optimal.")
    print("\nQ: What if we can't modify the original list?")
    print("A: Create new nodes during merge instead of reusing existing ones.")
    print("   Space becomes O(n) for new list + O(log n) for stack.")
    print("\nQ: How would you sort in descending order?")
    print("A: Change merge comparison from <= to >= (or reverse at end).")
    print("\nQ: What about doubly linked list?")
    print("A: Same algorithm works. Just update prev pointers during merge.")
    print("\nQ: Can you do bottom-up merge sort (iterative)?")
    print("A: Yes! Merge pairs, then 4s, then 8s, etc. O(1) stack space.")
    print("   More complex to implement but eliminates recursion.")

    print("\n" + "=" * 60)
    print("Comparison: Merge Sort vs Other Sorts on Linked Lists")
    print("=" * 60)
    print("| Algorithm    | Time (worst) | Space  | Stable | Difficulty |")
    print("|--------------|--------------|--------|--------|------------|")
    print("| Merge Sort   | O(n log n)   | O(1)*  | Yes    | Medium     |")
    print("| Quick Sort   | O(n²)        | O(1)*  | No     | Hard       |")
    print("| Insertion    | O(n²)        | O(1)   | Yes    | Easy       |")
    print("| Bubble Sort  | O(n²)        | O(1)   | Yes    | Easy       |")
    print("\n* Plus O(log n) recursion stack")
    print("\nVerdict: Merge sort is the BEST choice for linked lists!")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 21: Merge Two Sorted Lists (building block)")
    print("• LC 23: Merge k Sorted Lists (extension)")
    print("• LC 147: Insertion Sort List (O(n²) comparison)")
    print("• LC 328: Odd Even Linked List (list manipulation)")
    print("• LC 143: Reorder List (slow/fast pointers)")
