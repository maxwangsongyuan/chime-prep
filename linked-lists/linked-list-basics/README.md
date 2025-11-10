# Linked List Basics

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is a Linked List?

A **linked list** is a linear data structure where elements (nodes) are stored in separate objects, each containing:
- **Data** (value)
- **Pointer** to the next node (and previous node for doubly linked lists)

**Key characteristics**:
- **Dynamic size**: Can grow/shrink at runtime
- **Sequential access**: Must traverse from head to reach any node
- **Efficient insertions/deletions**: O(1) at known position
- **No random access**: O(n) to access kth element

```
Singly Linked List:
[1] → [2] → [3] → [4] → None
 ↑
head

Each node: class ListNode:
              val: int
              next: ListNode
```

## Arrays vs Linked Lists

| Feature | Array | Linked List |
|---------|-------|-------------|
| **Access** | O(1) random access | O(n) sequential only |
| **Search** | O(n) unsorted, O(log n) sorted | O(n) always |
| **Insert at head** | O(n) - shift all | O(1) |
| **Insert at tail** | O(1) with size | O(n) without tail pointer |
| **Insert at middle** | O(n) - shift elements | O(1) after traversal |
| **Delete at head** | O(n) - shift all | O(1) |
| **Delete at middle** | O(n) - shift elements | O(1) after traversal |
| **Memory** | Contiguous, cache-friendly | Scattered, extra pointer overhead |
| **Size** | Fixed (or expensive reallocation) | Dynamic |

## When to Use Linked Lists

✅ **Use Linked Lists when**:
- Frequent insertions/deletions at beginning
- Size unknown or frequently changing
- Don't need random access
- Implementing stacks, queues, or LRU cache
- Need O(1) insert/delete after finding position

❌ **Use Arrays when**:
- Need random access (access by index)
- Frequent access to elements by position
- Memory locality important (cache performance)
- Binary search needed
- Size is relatively stable

## Core Patterns & Operations

### Pattern 1: Traversal

```python
def traverse(head):
    """
    Basic traversal - visit all nodes.

    Time: O(n)
    Space: O(1)
    """
    current = head
    while current:
        # Process current node
        print(current.val)
        current = current.next
```

### Pattern 2: Dummy Head

```python
def operation_with_dummy(head):
    """
    Dummy head simplifies edge cases.

    Use when:
    - Modifying head node
    - Inserting before head
    - Building new list

    Eliminates special handling for head node!
    """
    dummy = ListNode(0)
    dummy.next = head

    # Now can treat head like any other node
    # ... operations ...

    return dummy.next  # Return new head
```

**Why dummy head?**
```
Without dummy:
  head = [1] → [2] → [3]
  If deleting 1, must update head reference
  Special case!

With dummy:
  dummy → [1] → [2] → [3]
     ↑
   head
  Can delete 1 like any other node
  Just return dummy.next
```

### Pattern 3: Slow/Fast Pointers (Floyd's Algorithm)

```python
def find_middle(head):
    """
    Find middle node using slow/fast pointers.

    Time: O(n)
    Space: O(1)

    Slow moves 1 step, fast moves 2 steps.
    When fast reaches end, slow is at middle.
    """
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow  # Middle node
```

**Applications**:
- Find middle of list
- Detect cycles
- Find cycle start
- Check if palindrome
- Reorder list

### Pattern 4: Two Pointers with Gap

```python
def remove_nth_from_end(head, n):
    """
    Remove nth node from end using two pointers.

    Time: O(n)
    Space: O(1)

    Maintain gap of n between fast and slow.
    When fast reaches end, slow is at (n+1)th from end.
    """
    dummy = ListNode(0)
    dummy.next = head
    slow = fast = dummy

    # Move fast n+1 steps ahead
    for _ in range(n + 1):
        fast = fast.next

    # Move both until fast reaches end
    while fast:
        slow = slow.next
        fast = fast.next

    # slow is now before node to delete
    slow.next = slow.next.next

    return dummy.next
```

### Pattern 5: Reversal (Iterative)

```python
def reverse_iterative(head):
    """
    Reverse linked list iteratively.

    Time: O(n)
    Space: O(1)

    Three pointers: prev, current, next_node
    """
    prev = None
    current = head

    while current:
        # Save next node
        next_node = current.next

        # Reverse pointer
        current.next = prev

        # Move pointers forward
        prev = current
        current = next_node

    return prev  # New head
```

**Visual**:
```
Before:  None ← [1] → [2] → [3] → None
                ↑
              curr

Step 1:  None ← [1]   [2] → [3] → None
                ↑      ↑
              prev   curr

Step 2:  None ← [1] ← [2]   [3] → None
                      ↑      ↑
                    prev   curr

Step 3:  None ← [1] ← [2] ← [3]   None
                            ↑      ↑
                          prev   curr

Result:  None ← [1] ← [2] ← [3]
                            ↑
                          head
```

### Pattern 6: Reversal (Recursive)

```python
def reverse_recursive(head):
    """
    Reverse linked list recursively.

    Time: O(n)
    Space: O(n) - recursion stack

    Elegant but uses stack space.
    """
    # Base case: empty or single node
    if not head or not head.next:
        return head

    # Reverse rest of list
    new_head = reverse_recursive(head.next)

    # Reverse current node's pointer
    head.next.next = head
    head.next = None

    return new_head
```

### Pattern 7: Cycle Detection (Floyd's Algorithm)

```python
def has_cycle(head):
    """
    Detect if linked list has a cycle.

    Time: O(n)
    Space: O(1)

    If there's a cycle, slow and fast will eventually meet.
    """
    if not head or not head.next:
        return False

    slow = head
    fast = head.next

    while slow != fast:
        if not fast or not fast.next:
            return False
        slow = slow.next
        fast = fast.next.next

    return True
```

**Finding cycle start**:
```python
def detect_cycle(head):
    """
    Find the node where cycle begins.

    After slow and fast meet:
    1. Reset slow to head
    2. Move both one step at a time
    3. They meet at cycle start

    Mathematical proof: distance from head to cycle start
    equals distance from meeting point to cycle start.
    """
    if not head or not head.next:
        return None

    slow = fast = head

    # Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            # Cycle found, find start
            slow = head
            while slow != fast:
                slow = slow.next
                fast = fast.next
            return slow

    return None
```

### Pattern 8: Merging Two Sorted Lists

```python
def merge_two_lists(l1, l2):
    """
    Merge two sorted linked lists.

    Time: O(n + m)
    Space: O(1)

    Use dummy head for clean code.
    """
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

    # Attach remaining nodes
    current.next = l1 if l1 else l2

    return dummy.next
```

---

## Common Operations Templates

### Insert at Head

```python
def insert_at_head(head, val):
    """
    Insert node at beginning.

    Time: O(1)
    Space: O(1)
    """
    new_node = ListNode(val)
    new_node.next = head
    return new_node  # New head
```

### Insert at Tail

```python
def insert_at_tail(head, val):
    """
    Insert node at end.

    Time: O(n) - must traverse to end
    Space: O(1)

    With tail pointer: O(1)
    """
    new_node = ListNode(val)

    if not head:
        return new_node

    current = head
    while current.next:
        current = current.next

    current.next = new_node
    return head
```

### Insert at Position

```python
def insert_at_position(head, val, position):
    """
    Insert node at specific position (0-indexed).

    Time: O(n)
    Space: O(1)
    """
    if position == 0:
        return insert_at_head(head, val)

    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    # Move to position before insertion point
    for _ in range(position):
        if not current.next:
            break
        current = current.next

    # Insert new node
    new_node = ListNode(val)
    new_node.next = current.next
    current.next = new_node

    return dummy.next
```

### Delete Node at Head

```python
def delete_head(head):
    """
    Delete first node.

    Time: O(1)
    Space: O(1)
    """
    if not head:
        return None

    return head.next
```

### Delete Node by Value

```python
def delete_by_value(head, val):
    """
    Delete first node with given value.

    Time: O(n)
    Space: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    while current.next:
        if current.next.val == val:
            current.next = current.next.next
            break
        current = current.next

    return dummy.next
```

### Delete Node at Position

```python
def delete_at_position(head, position):
    """
    Delete node at specific position (0-indexed).

    Time: O(n)
    Space: O(1)
    """
    if position == 0:
        return delete_head(head)

    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    # Move to position before deletion point
    for _ in range(position):
        if not current.next:
            return dummy.next
        current = current.next

    # Delete node
    if current.next:
        current.next = current.next.next

    return dummy.next
```

---

## LeetCode Problems by Pattern

### Basic Operations (Easy)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 83 | Remove Duplicates from Sorted List | Traversal | Skip duplicate nodes |
| 203 | Remove Linked List Elements | Traversal + Dummy | Delete all with value |
| 237 | Delete Node in Linked List | Trick | Copy next val, delete next |
| 876 | Middle of Linked List | Slow/Fast | Classic slow/fast |

### Reversal (Easy-Medium)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 206 | Reverse Linked List | Reversal | Most fundamental |
| 92 | Reverse Linked List II | Partial Reversal | Reverse from m to n |
| 25 | Reverse Nodes in k-Group | Advanced Reversal | Hard - reverse k at a time |

### Cycle Detection (Easy-Medium)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 141 | Linked List Cycle | Floyd's | Detect cycle |
| 142 | Linked List Cycle II | Floyd's + Math | Find cycle start |
| 287 | Find Duplicate Number | Floyd's on Array | Array as linked list |

### Merging (Easy-Medium)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 21 | Merge Two Sorted Lists | Merge | Building block |
| 23 | Merge k Sorted Lists | Heap/Divide & Conquer | Hard - extend merge |
| 2 | Add Two Numbers | Traversal + Carry | Simulate addition |

### Two Pointers (Easy-Medium)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 19 | Remove Nth Node From End | Two Pointers | Gap of n |
| 61 | Rotate List | Find Length + Pointers | Move tail to head |
| 143 | Reorder List | Slow/Fast + Reverse + Merge | Multiple patterns |
| 234 | Palindrome Linked List | Slow/Fast + Reverse | Check palindrome |

### Advanced (Medium-Hard)
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 138 | Copy List with Random Pointer | Hash Map / Interleaving | Deep copy with extra pointer |
| 146 | LRU Cache | Doubly Linked List + Hash | Design problem |
| 328 | Odd Even Linked List | Rearrange | Group odd/even indices |
| 160 | Intersection of Two Lists | Two Pointers | Find merge point |

---

## Time & Space Complexity

### Access and Search
- **Access kth element**: O(n) - must traverse from head
  - Arrays: O(1) random access
  - Why? No index-based access in linked lists

- **Search for value**: O(n) - linear scan
  - Even if sorted, can't use binary search (no random access)

### Insertion
- **Insert at head**: O(1)
  ```python
  new_node.next = head
  head = new_node
  ```

- **Insert at tail**:
  - O(n) without tail pointer - must traverse to end
  - O(1) with tail pointer - direct access

- **Insert at position k**: O(k) - traverse to position

- **Insert after given node**: O(1) - node reference already known
  ```python
  new_node.next = node.next
  node.next = new_node
  ```

### Deletion
- **Delete at head**: O(1)
  ```python
  head = head.next
  ```

- **Delete at tail**: O(n) - must find second-to-last node
  - Even with tail pointer, need previous node

- **Delete at position k**: O(k) - traverse to position

- **Delete after given node**: O(1) - node reference known
  ```python
  node.next = node.next.next
  ```

### Memory Overhead
- **Per node**: Extra pointer (4-8 bytes on 32/64-bit systems)
- **Total**: n × (data_size + pointer_size)
- **vs Array**: No overhead, but may waste space if over-allocated

---

## Common Patterns Summary

| Pattern | Technique | Time | Space | Use Case |
|---------|-----------|------|-------|----------|
| Traversal | Single pointer | O(n) | O(1) | Visit all nodes |
| Dummy Head | Sentinel node | O(n) | O(1) | Simplify head operations |
| Slow/Fast Pointers | Two pointers, different speeds | O(n) | O(1) | Find middle, detect cycle |
| Two Pointers (Gap) | Maintain distance | O(n) | O(1) | Nth from end |
| Reversal (Iterative) | Three pointers | O(n) | O(1) | Reverse list |
| Reversal (Recursive) | Call stack | O(n) | O(n) | Reverse list (elegant) |
| Merging | Two pointers | O(n+m) | O(1) | Merge sorted lists |
| Hash Map | Extra storage | O(n) | O(n) | Clone with random pointer |

---

## Common Mistakes

### 1. Not Handling Empty List
```python
# ❌ Wrong: crashes on empty list
def get_length(head):
    count = 0
    current = head
    while current:  # OK
        count += 1
        current = current.next
    return count

# ✓ Correct: already handles it
# While loop naturally handles empty list (head == None)
```

### 2. Not Handling Single Node
```python
# ❌ Wrong: doesn't handle single node
def reverse(head):
    current = head
    while current.next:  # Fails if only one node
        # ...

# ✓ Correct: check for both
if not head or not head.next:
    return head
```

### 3. Losing Reference to Head
```python
# ❌ Wrong: lose head reference
def traverse(head):
    while head:
        print(head.val)
        head = head.next  # Modifying head directly!
    return head  # Now head is None!

# ✓ Correct: use separate pointer
def traverse(head):
    current = head
    while current:
        print(current.val)
        current = current.next
    return head  # Head unchanged
```

### 4. Not Using Dummy Head When Helpful
```python
# ❌ Wrong: complex edge case handling
def delete_by_value(head, val):
    # Special case for head
    if head and head.val == val:
        return head.next

    current = head
    while current and current.next:
        if current.next.val == val:
            current.next = current.next.next
            break
        current = current.next
    return head

# ✓ Correct: dummy head simplifies
def delete_by_value(head, val):
    dummy = ListNode(0)
    dummy.next = head
    current = dummy

    while current.next:
        if current.next.val == val:
            current.next = current.next.next
            break
        current = current.next

    return dummy.next  # No special case needed!
```

### 5. Off-by-One in Pointer Movement
```python
# ❌ Wrong: off by one
def remove_nth_from_end(head, n):
    fast = head
    for _ in range(n):  # Should be n+1 to position slow before target
        fast = fast.next
    slow = head
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next  # Now slow is AT node to delete, not BEFORE

# ✓ Correct: gap of n+1
for _ in range(n + 1):  # Position slow BEFORE node to delete
    fast = fast.next
```

### 6. Forgetting to Check Both fast and fast.next
```python
# ❌ Wrong: may crash
while fast:
    slow = slow.next
    fast = fast.next.next  # fast.next might be None!

# ✓ Correct: check both
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

---

## Interview Tips

### Before You Code
1. **Clarify the problem**:
   - Singly or doubly linked?
   - Do you have access to tail pointer?
   - Can list be empty?
   - Can there be cycles?
   - Should I modify in-place or create new list?

2. **Draw the list**:
   - Visual representation helps immensely
   - Draw pointer movements step by step
   - Mark positions of all pointers (slow, fast, prev, etc.)

3. **Consider edge cases**:
   - Empty list (head == None)
   - Single node (head.next == None)
   - Two nodes
   - All nodes have same value
   - Cycles (if relevant)

### During Implementation
1. **Use dummy head** when:
   - Modifying the head node
   - Building a new list
   - Deleting nodes by value
   - Merging lists

2. **Name variables clearly**:
   ```python
   # ✓ Good
   dummy = ListNode(0)
   current = dummy
   slow = head
   fast = head

   # ❌ Bad
   d = ListNode(0)
   p = d
   s = head
   f = head
   ```

3. **Test mentally** before running:
   - Walk through with 0 nodes
   - Walk through with 1 node
   - Walk through with 2 nodes
   - Walk through with 5 nodes

### Pro Tips
- **Slow/fast pointers**: Initialize as `slow = fast = head` or `slow = head, fast = head.next` depending on problem
- **Finding middle**: Use `slow = head, fast = head.next` to get left middle for even-length lists
- **Reversal**: Practice drawing the pointer movements - it's all about reassigning `next`
- **Dummy head**: When in doubt, use it. Makes code cleaner.
- **Cycle detection**: If list might have cycle, Floyd's algorithm is the way

---

## Why These Patterns Work

### Slow/Fast Pointers for Finding Middle
```
List: [1] → [2] → [3] → [4] → [5]
       ↑
     slow
       ↑
      fast

Step 1:  slow at 2, fast at 3
Step 2:  slow at 3, fast at 5
Step 3:  slow at 4, fast at None (fast.next)

When fast reaches end, slow is at middle!

Why? Fast moves 2× speed, so covers 2× distance.
When fast covers full list, slow covers half.
```

### Floyd's Cycle Detection
```
If no cycle: fast will reach None
If cycle exists: fast will "lap" slow inside the cycle

Why they must meet?
- In the cycle, fast catches up to slow by 1 node each step
- Eventually the gap closes
- Mathematical guarantee!
```

### Dummy Head Eliminates Edge Cases
```
Without dummy:
  head = [1] → [2] → [3]

  To delete 1: head = head.next (special case!)
  To delete 2: current.next = current.next.next (normal case)

With dummy:
  dummy → [1] → [2] → [3]

  To delete 1: current.next = current.next.next (same as deleting 2!)
  To delete 2: current.next = current.next.next (same!)

All operations uniform → simpler code!
```

---

## Related Techniques

**Linked Lists relate to**:
- **Stacks**: Can be implemented with linked list (push/pop at head)
- **Queues**: Can be implemented with linked list (enqueue at tail, dequeue at head)
- **Hash Tables**: Often use linked lists for chaining in collision resolution
- **LRU Cache**: Combines hash map + doubly linked list
- **Trees**: Trees are linked structures (each node has pointers to children)
- **Graphs**: Adjacency list representation uses linked lists

---

## Template Checklist

Before starting a linked list problem, ask:

1. ✓ Can the list be empty?
2. ✓ Can the list have only one node?
3. ✓ Should I use a dummy head?
4. ✓ Do I need to preserve the original list?
5. ✓ Is there a cycle possible?
6. ✓ Do I need to find the middle? (slow/fast)
7. ✓ Do I need to access nth from end? (two pointers with gap)
8. ✓ Am I building a new list or modifying existing?

---

*Common interview follow-up*: "Can you do this without extra space?"
→ Often means avoid creating new nodes. Manipulate existing pointers in-place.
