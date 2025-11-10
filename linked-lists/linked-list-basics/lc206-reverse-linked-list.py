"""
LC 206 - Reverse Linked List
Difficulty: Easy
Topics: Linked List, Recursion
LeetCode 75: Yes (Fundamental linked list problem)

Given the head of a singly linked list, reverse the list, and return the reversed list.

Example 1:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Example 2:
Input: head = [1,2]
Output: [2,1]

Example 3:
Input: head = []
Output: []

Constraints:
- The number of nodes in the list is the range [0, 5000]
- -5000 <= Node.val <= 5000

Follow-up: Can you solve it both iteratively and recursively?

Interview Context:
- One of the MOST COMMON linked list interview questions
- Tests understanding of pointer manipulation
- Gateway to more complex linked list problems
- Asked by: Google, Amazon, Microsoft, Facebook, Apple (ALL top companies)
- Often used as warm-up before harder problems
- Expected to solve in < 5 minutes in real interviews
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverseList_iterative(head: ListNode) -> ListNode:
    """
    Solution 1: Iterative approach (THREE POINTERS)

    Time: O(n) - visit each node once
    Space: O(1) - only use three pointers

    Approach:
    Use three pointers: prev, current, next
    - prev: tracks the reversed portion
    - current: node we're currently processing
    - next: temporary storage for next node

    Key insight:
    At each step, we reverse ONE pointer: current.next = prev
    Then move all pointers forward: prev → current → next

    Visual walkthrough:
    Initial: None <- 1 -> 2 -> 3 -> 4 -> 5 -> None
                   prev curr

    Step 1: None <- 1    2 -> 3 -> 4 -> 5 -> None
                   prev curr next
                        (reverse current.next to prev)

    Step 2: None <- 1 <- 2    3 -> 4 -> 5 -> None
                        prev curr next

    Step 3: None <- 1 <- 2 <- 3    4 -> 5 -> None
                             prev curr next

    Final:  None <- 1 <- 2 <- 3 <- 4 <- 5    None
                                       prev curr
                                       (return prev)

    Why THREE pointers?
    - prev: we need to point current.next to prev
    - current: the node we're reversing
    - next: we need to save next node BEFORE we break the link!
    """
    prev = None
    current = head

    while current:
        # Step 1: Save next node (before we break the link!)
        next_node = current.next

        # Step 2: Reverse the pointer
        current.next = prev

        # Step 3: Move prev and current forward
        prev = current
        current = next_node

    # When loop ends, prev is the new head
    return prev


def reverseList_recursive(head: ListNode) -> ListNode:
    """
    Solution 2: Recursive approach

    Time: O(n) - visit each node once
    Space: O(n) - recursion call stack (n function calls)

    Approach:
    Recursively reverse from the end, fixing pointers on the way back up

    Key insight:
    1. Recurse to the end of the list
    2. On the way back, reverse each pointer
    3. The last node becomes the new head (returned all the way up)

    Visual walkthrough:
    Original: 1 -> 2 -> 3 -> 4 -> 5 -> None

    Call stack going DOWN:
    reverse(1 -> 2 -> 3 -> 4 -> 5)
      reverse(2 -> 3 -> 4 -> 5)
        reverse(3 -> 4 -> 5)
          reverse(4 -> 5)
            reverse(5) ← base case! return 5

    Coming back UP:
    reverse(4 -> 5):
      5.next.next = 4  (make 5 point back to 4)
      4.next = None    (break forward link)
      return 5

    reverse(3 -> 4):
      4.next.next = 3
      3.next = None
      return 5

    ... and so on

    Final: None <- 1 <- 2 <- 3 <- 4 <- 5
    Return: 5 (new head)
    """
    # Base case: empty list or single node
    if not head or not head.next:
        return head

    # Recursively reverse the rest of the list
    # new_head will be the last node (becomes new head)
    new_head = reverseList_recursive(head.next)

    # Reverse the pointer between head and head.next
    # head.next is now the last node in reversed portion
    # Make it point back to head
    head.next.next = head

    # Break the original forward link
    head.next = None

    # Return the new head (propagates up the call stack)
    return new_head


def reverseList_verbose(head: ListNode) -> ListNode:
    """
    Verbose iterative version with detailed step-by-step logging.
    """
    def print_list(node, label=""):
        """Helper to print list."""
        values = []
        current = node
        # Prevent infinite loops in case of cycles
        seen = set()
        while current and id(current) not in seen:
            values.append(str(current.val))
            seen.add(id(current))
            current = current.next
        print(f"{label}[{' -> '.join(values) if values else 'empty'}]")

    print("=" * 60)
    print("Reversing Linked List - Iterative Approach")
    print("=" * 60)
    print_list(head, "Original list: ")
    print()

    if not head:
        print("Empty list - nothing to reverse")
        return None

    if not head.next:
        print("Single node - already reversed")
        return head

    print("Step-by-step reversal:")
    print("-" * 60)

    prev = None
    current = head
    step = 1

    while current:
        print(f"\nStep {step}:")
        print(f"  Current node value: {current.val}")
        print(f"  Previous: {prev.val if prev else 'None'}")

        # Save next
        next_node = current.next
        print(f"  Next: {next_node.val if next_node else 'None'}")

        # Reverse pointer
        current.next = prev
        print(f"  Action: Point {current.val}.next to {prev.val if prev else 'None'}")

        # Move pointers
        prev = current
        current = next_node
        print(f"  Move pointers forward")

        # Show current state
        print(f"  Reversed portion: ", end="")
        temp = prev
        reversed_vals = []
        seen = set()
        while temp and id(temp) not in seen:
            reversed_vals.append(str(temp.val))
            seen.add(id(temp))
            temp = temp.next if temp.next and id(temp.next) in seen else None
        print("[" + " <- ".join(reversed_vals) + "]")

        step += 1

    print("\n" + "=" * 60)
    print_list(prev, "Final reversed list: ")
    print("=" * 60)

    return prev


def reverseList_recursive_verbose(head: ListNode, depth=0) -> ListNode:
    """
    Verbose recursive version with detailed call stack visualization.
    """
    indent = "  " * depth

    # Base case
    if not head or not head.next:
        if head:
            print(f"{indent}Base case reached: node {head.val}")
            print(f"{indent}Returning {head.val} as new head")
        else:
            print(f"{indent}Base case: empty list")
        return head

    print(f"{indent}Processing node {head.val}")
    print(f"{indent}Recursing on rest of list...")

    # Recursive call
    new_head = reverseList_recursive_verbose(head.next, depth + 1)

    print(f"{indent}Back at node {head.val}")
    print(f"{indent}Reversing pointer: {head.next.val}.next = {head.val}")

    # Reverse pointer
    head.next.next = head
    head.next = None

    print(f"{indent}Returning new_head = {new_head.val}")

    return new_head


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
    # Prevent infinite loops
    seen = set()
    while current and id(current) not in seen:
        result.append(current.val)
        seen.add(id(current))
        current = current.next
    return result


# Test cases
if __name__ == "__main__":
    print("Testing Reverse Linked List:")
    print("=" * 60)

    # Test 1: Standard case [1,2,3,4,5]
    head1 = create_linked_list([1, 2, 3, 4, 5])
    reversed1 = reverseList_iterative(head1)
    assert linked_list_to_array(reversed1) == [5, 4, 3, 2, 1]
    print("✓ Test 1 (iterative): [1,2,3,4,5] → [5,4,3,2,1]")

    # Test 2: Standard case with recursive
    head2 = create_linked_list([1, 2, 3, 4, 5])
    reversed2 = reverseList_recursive(head2)
    assert linked_list_to_array(reversed2) == [5, 4, 3, 2, 1]
    print("✓ Test 2 (recursive): [1,2,3,4,5] → [5,4,3,2,1]")

    # Test 3: Two elements
    head3 = create_linked_list([1, 2])
    reversed3 = reverseList_iterative(head3)
    assert linked_list_to_array(reversed3) == [2, 1]
    print("✓ Test 3 (iterative): [1,2] → [2,1]")

    # Test 4: Two elements recursive
    head4 = create_linked_list([1, 2])
    reversed4 = reverseList_recursive(head4)
    assert linked_list_to_array(reversed4) == [2, 1]
    print("✓ Test 4 (recursive): [1,2] → [2,1]")

    # Test 5: Empty list
    head5 = create_linked_list([])
    reversed5 = reverseList_iterative(head5)
    assert linked_list_to_array(reversed5) == []
    print("✓ Test 5 (iterative): Empty list → []")

    # Test 6: Empty list recursive
    head6 = create_linked_list([])
    reversed6 = reverseList_recursive(head6)
    assert linked_list_to_array(reversed6) == []
    print("✓ Test 6 (recursive): Empty list → []")

    # Test 7: Single element
    head7 = create_linked_list([1])
    reversed7 = reverseList_iterative(head7)
    assert linked_list_to_array(reversed7) == [1]
    print("✓ Test 7 (iterative): Single element [1] → [1]")

    # Test 8: Single element recursive
    head8 = create_linked_list([1])
    reversed8 = reverseList_recursive(head8)
    assert linked_list_to_array(reversed8) == [1]
    print("✓ Test 8 (recursive): Single element [1] → [1]")

    # Test 9: Three elements
    head9 = create_linked_list([1, 2, 3])
    reversed9 = reverseList_iterative(head9)
    assert linked_list_to_array(reversed9) == [3, 2, 1]
    print("✓ Test 9 (iterative): [1,2,3] → [3,2,1]")

    # Test 10: Three elements recursive
    head10 = create_linked_list([1, 2, 3])
    reversed10 = reverseList_recursive(head10)
    assert linked_list_to_array(reversed10) == [3, 2, 1]
    print("✓ Test 10 (recursive): [1,2,3] → [3,2,1]")

    # Test 11: Negative numbers
    head11 = create_linked_list([-5, -2, 0, 3, 7])
    reversed11 = reverseList_iterative(head11)
    assert linked_list_to_array(reversed11) == [7, 3, 0, -2, -5]
    print("✓ Test 11 (iterative): Negative numbers → [7,3,0,-2,-5]")

    # Test 12: Large list
    large_list = list(range(1, 101))
    head12 = create_linked_list(large_list)
    reversed12 = reverseList_iterative(head12)
    assert linked_list_to_array(reversed12) == list(range(100, 0, -1))
    print("✓ Test 12 (iterative): Large list (100 elements) → correctly reversed")

    # Test 13: Large list recursive (be careful with stack depth!)
    large_list = list(range(1, 51))  # Smaller for recursion
    head13 = create_linked_list(large_list)
    reversed13 = reverseList_recursive(head13)
    assert linked_list_to_array(reversed13) == list(range(50, 0, -1))
    print("✓ Test 13 (recursive): Large list (50 elements) → correctly reversed")

    # Detailed walkthroughs
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - ITERATIVE")
    print("=" * 60)

    head_demo1 = create_linked_list([1, 2, 3, 4])
    reverseList_verbose(head_demo1)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - RECURSIVE")
    print("=" * 60)

    head_demo2 = create_linked_list([1, 2, 3, 4])
    print("\nCall stack visualization:")
    print("-" * 60)
    result = reverseList_recursive_verbose(head_demo2)
    print("\n" + "=" * 60)
    print(f"Final result: {linked_list_to_array(result)}")
    print("=" * 60)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("\nIterative Approach:")
    print("  Time Complexity: O(n)")
    print("    - Visit each node exactly once")
    print("    - Perform constant work per node (pointer updates)")
    print("  Space Complexity: O(1)")
    print("    - Only use three pointers (prev, current, next)")
    print("    - No additional data structures needed")
    print("    - BEST space complexity!")

    print("\nRecursive Approach:")
    print("  Time Complexity: O(n)")
    print("    - Visit each node exactly once")
    print("    - Perform constant work per node")
    print("  Space Complexity: O(n)")
    print("    - Recursion call stack depth = n")
    print("    - Each function call uses constant space")
    print("    - Total: O(n) stack space")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)

    print("\n1. Iterative - The Three Pointer Technique:")
    print("   Why do we need THREE pointers?")
    print("   • prev: we need to reverse current.next to point HERE")
    print("   • current: the node we're currently processing")
    print("   • next: MUST save before we break current.next!")
    print()
    print("   Common mistake: Only using two pointers")
    print("   ❌ current.next = prev")
    print("      current = current.next  # current.next is now prev! WRONG!")
    print()
    print("   ✓ Correct:")
    print("      next_node = current.next  # Save first!")
    print("      current.next = prev       # Then reverse")
    print("      current = next_node       # Then move")

    print("\n2. Recursive - Understanding the Magic:")
    print("   The recursion does TWO things:")
    print("   • Going DOWN: recurse to the end")
    print("   • Coming UP: reverse pointers")
    print()
    print("   Base case: last node (or empty)")
    print("   • This becomes the new head")
    print("   • Returned all the way up")
    print()
    print("   Recursive step:")
    print("   • new_head = reverse(head.next)  # new_head is fixed!")
    print("   • head.next.next = head          # reverse pointer")
    print("   • head.next = None               # break old link")
    print("   • return new_head                # propagate up")

    print("\n3. Which Approach to Use?")
    print("   Iterative is BETTER for interviews:")
    print("   ✓ O(1) space vs O(n)")
    print("   ✓ No risk of stack overflow")
    print("   ✓ More efficient in practice")
    print("   ✓ Shows better understanding of pointers")
    print()
    print("   But know BOTH:")
    print("   • Interviewers often ask for both solutions")
    print("   • Recursive shows recursion understanding")
    print("   • Some follow-ups require recursive thinking")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)

    print("\n❌ Mistake 1: Not saving next node")
    print("   current.next = prev")
    print("   current = current.next  # current.next is now prev!")
    print()
    print("✓ Correct:")
    print("   next_node = current.next  # Save first!")
    print("   current.next = prev")
    print("   current = next_node")

    print("\n❌ Mistake 2: Returning current instead of prev")
    print("   When loop ends, current is None!")
    print("   Must return prev (last valid node)")

    print("\n❌ Mistake 3: Forgetting to break old link in recursive")
    print("   head.next.next = head")
    print("   # Forgot: head.next = None")
    print("   # This creates a cycle!")

    print("\n❌ Mistake 4: Wrong base case in recursive")
    print("   if not head:  # Missing second condition!")
    print("       return head")
    print()
    print("✓ Correct:")
    print("   if not head or not head.next:")
    print("       return head")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start with iterative approach (O(1) space is better)")
    print("• Draw the pointers on whiteboard/paper")
    print("• Walk through with example: [1,2,3]")
    print("• Handle edge cases: empty list, single node")
    print("• If asked for recursive, explain the call stack")
    print("• Mention trade-offs: space complexity difference")
    print("• Code carefully - easy to mix up pointer order!")
    print("• Test with 2-3 node list to catch bugs")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)

    print("\nQ: Can you do it recursively?")
    print("A: Yes! [show recursive solution above]")

    print("\nQ: What's the space complexity of each approach?")
    print("A: Iterative is O(1), recursive is O(n) due to call stack")

    print("\nQ: How would you reverse only part of the list?")
    print("A: LC 92 - Reverse between positions m and n")
    print("   Same technique but track start/end boundaries")

    print("\nQ: Can you reverse in groups of k?")
    print("A: LC 25 - Reverse Nodes in k-Group")
    print("   More complex: reverse k nodes, then recursively rest")

    print("\nQ: What if it's a doubly linked list?")
    print("A: Same idea but also swap prev pointers")
    print("   node.prev, node.next = node.next, node.prev")

    print("\nQ: How would you reverse and print without modifying?")
    print("A: Use recursion to print:")
    print("   def print_reverse(head):")
    print("       if head:")
    print("           print_reverse(head.next)")
    print("           print(head.val)")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 92: Reverse Linked List II (reverse between positions)")
    print("• LC 25: Reverse Nodes in k-Group (harder variant)")
    print("• LC 234: Palindrome Linked List (uses reversal)")
    print("• LC 143: Reorder List (reverse second half)")
    print("• LC 2: Add Two Numbers (reverse and addition)")

    print("\n" + "=" * 60)
    print("Why This Problem is ESSENTIAL:")
    print("=" * 60)
    print("1. Tests fundamental pointer manipulation")
    print("2. Building block for many other problems")
    print("3. Asked in 90%+ of interviews that have linked lists")
    print("4. Gateway to harder problems (LC 92, LC 25)")
    print("5. Shows understanding of recursion vs iteration")
    print("6. Demonstrates space complexity awareness")
    print("\n→ MUST be able to code this in under 5 minutes!")
    print("→ Know BOTH iterative and recursive solutions!")
    print("→ Understand the three-pointer technique completely!")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
