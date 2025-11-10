# Doubly Linked List

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐ High

## What is a Doubly Linked List?

A **doubly linked list** is a linked data structure where each node contains:
- **Data**: The value stored in the node
- **Next pointer**: Reference to the next node
- **Previous pointer**: Reference to the previous node (this is what makes it "doubly")

**Structure**:
```
     ┌─────┐     ┌─────┐     ┌─────┐     ┌─────┐
NULL ← prev data next ← prev data next ← prev data next → NULL
     │  1   │     │  2   │     │  3   │
     └─────┘     └─────┘     └─────┘
```

**Key characteristics**:
- **Bidirectional traversal**: Can move forward and backward
- **Easier deletion**: Can delete a node with only a pointer to it (no need for previous node)
- **More memory**: Each node requires extra space for prev pointer
- **Complex updates**: Need to update two pointers instead of one

## When to Use Doubly Linked Lists

✅ **Use Doubly Linked Lists when**:
- Need to traverse in both directions
- Frequent deletion operations with only node reference
- Implementing LRU cache or browser history
- Need to remove node from middle efficiently
- Building deque (double-ended queue)
- Implementing undo/redo functionality

❌ **Don't use Doubly Linked Lists when**:
- Only need forward traversal (use singly linked list)
- Memory is constrained (extra prev pointer overhead)
- Simple stack or queue operations (array or singly linked list is better)
- Need random access (use array)

## Doubly Linked List Node Structure

### Python Implementation

```python
class Node:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev
```

### Visual Representation

```
Single Node:
┌──────┬──────┬──────┐
│ prev │ val  │ next │
├──────┼──────┼──────┤
│ None │  5   │ None │
└──────┴──────┴──────┘

Three-Node List:
     ┌──────────────────────────────────────┐
     │                                      ↓
┌────┴──┬────┬────┐   ┌───────┬────┬────┐   ┌───────┬────┬───────┐
│ None  │  1 │  ──────→ prev  │  2 │  ──────→ prev  │  3 │  None │
└───────┴────┴────┘   └───────┴────┴───┬┘   └───┬───┴────┴───────┘
                          ↑             │        │
                          └─────────────┘        │
                                    ↑            │
                                    └────────────┘
```

## Core Operations

### 1. Insert at Head (Beginning)

```python
def insert_at_head(head, val):
    """
    Insert node at the beginning.

    Time: O(1)
    Space: O(1)

    Steps:
    1. Create new node
    2. New node's next → current head
    3. Current head's prev → new node (if head exists)
    4. Update head to new node
    """
    new_node = Node(val)

    if head:
        new_node.next = head
        head.prev = new_node

    return new_node  # New head
```

**Visual**:
```
Before: head → [1] ⇄ [2] ⇄ [3]
After:  head → [0] ⇄ [1] ⇄ [2] ⇄ [3]
               ↑ new
```

### 2. Insert at Tail (End)

```python
def insert_at_tail(head, val):
    """
    Insert node at the end.

    Time: O(n) - need to traverse to end
    Space: O(1)

    Note: O(1) if we maintain a tail pointer!
    """
    new_node = Node(val)

    if not head:
        return new_node

    # Traverse to end
    current = head
    while current.next:
        current = current.next

    # Update pointers
    current.next = new_node
    new_node.prev = current

    return head
```

**With tail pointer** (O(1)):
```python
def insert_at_tail_with_tail(head, tail, val):
    """O(1) insertion when tail pointer maintained."""
    new_node = Node(val)

    if not tail:
        return new_node, new_node  # Return new head and tail

    tail.next = new_node
    new_node.prev = tail

    return head, new_node  # Return head and new tail
```

### 3. Delete Node (Given Node Reference)

```python
def delete_node(node):
    """
    Delete a node given only the node itself.
    KEY ADVANTAGE over singly linked list!

    Time: O(1)
    Space: O(1)

    Steps:
    1. Update previous node's next to skip current node
    2. Update next node's prev to skip current node
    3. No need to traverse from head!
    """
    if not node:
        return

    # Update previous node (if exists)
    if node.prev:
        node.prev.next = node.next

    # Update next node (if exists)
    if node.next:
        node.next.prev = node.prev

    # Clean up (optional but good practice)
    node.prev = None
    node.next = None
```

**Visual**:
```
Before: [1] ⇄ [2] ⇄ [3] ⇄ [4]
              ↑ delete this

After:  [1] ⇄ [3] ⇄ [4]
         ↑         ↑
         └─────────┘ (reconnected)
```

### 4. Insert After Node

```python
def insert_after(node, val):
    """
    Insert new node after given node.

    Time: O(1)
    Space: O(1)

    Steps:
    1. Create new node
    2. New node's next → current node's next
    3. New node's prev → current node
    4. Update current node's next's prev (if exists)
    5. Update current node's next to new node
    """
    if not node:
        return

    new_node = Node(val)

    # Link new node
    new_node.next = node.next
    new_node.prev = node

    # Update next node's prev (if exists)
    if node.next:
        node.next.prev = new_node

    # Update current node's next
    node.next = new_node
```

**Visual**:
```
Before: [1] ⇄ [2] ⇄ [3]
         ↑
        insert after

After:  [1] ⇄ [0] ⇄ [2] ⇄ [3]
         ↑    ↑
        node  new
```

### 5. Reverse Doubly Linked List

```python
def reverse(head):
    """
    Reverse doubly linked list.

    Time: O(n)
    Space: O(1)

    Approach:
    - Swap next and prev pointers for each node
    - Move to next node (which is actually previous!)
    - Update head to last node
    """
    current = head
    prev_node = None

    while current:
        # Swap next and prev
        current.prev, current.next = current.next, current.prev

        # Move to next (which is now in prev!)
        prev_node = current
        current = current.prev  # This is the original next!

    # Last node becomes new head
    return prev_node
```

**Visual**:
```
Before: head → [1] ⇄ [2] ⇄ [3]

After:  head → [3] ⇄ [2] ⇄ [1]
```

---

## Common Patterns

### Pattern 1: Dummy Head and Tail

Use sentinel nodes to simplify edge cases.

```python
class DoublyLinkedList:
    """
    Doubly linked list with dummy head and tail.
    Eliminates null checks for head/tail operations!
    """
    def __init__(self):
        self.head = Node(0)  # Dummy head
        self.tail = Node(0)  # Dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_first(self, val):
        """Add at beginning (after dummy head)."""
        node = Node(val)
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node
        self.size += 1

    def add_last(self, val):
        """Add at end (before dummy tail)."""
        node = Node(val)
        node.next = self.tail
        node.prev = self.tail.prev

        self.tail.prev.next = node
        self.tail.prev = node
        self.size += 1

    def remove(self, node):
        """Remove node (guaranteed to exist between dummies)."""
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1
```

**Visual**:
```
Empty list:
dummy_head ⇄ dummy_tail

After add_first(1):
dummy_head ⇄ [1] ⇄ dummy_tail

After add_last(2):
dummy_head ⇄ [1] ⇄ [2] ⇄ dummy_tail
```

**Key advantage**: No null checks! All operations guaranteed to have prev and next.

### Pattern 2: LRU Cache Structure

Most common interview application of doubly linked lists.

```python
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

    Operations:
    - get(key): Move to head (most recent)
    - put(key, val): Add/update at head, evict tail if full
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key → node

        # Dummy head and tail
        self.head = LRUNode(0, 0)
        self.tail = LRUNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _add_to_head(self, node):
        """Add node right after dummy head (most recent)."""
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node):
        """Remove node from list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_head(self, node):
        """Move existing node to head."""
        self._remove_node(node)
        self._add_to_head(node)

    def _remove_tail(self):
        """Remove least recently used (before dummy tail)."""
        lru_node = self.tail.prev
        self._remove_node(lru_node)
        return lru_node

    def get(self, key):
        """Get value and mark as recently used."""
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._move_to_head(node)  # Mark as recently used
        return node.val

    def put(self, key, val):
        """Add/update key-value pair."""
        if key in self.cache:
            # Update existing
            node = self.cache[key]
            node.val = val
            self._move_to_head(node)
        else:
            # Add new
            node = LRUNode(key, val)
            self.cache[key] = node
            self._add_to_head(node)

            # Check capacity
            if len(self.cache) > self.capacity:
                lru = self._remove_tail()
                del self.cache[lru.key]
```

**Visual**:
```
LRU Cache (capacity=3):

put(1,1): head ⇄ [1:1] ⇄ tail
put(2,2): head ⇄ [2:2] ⇄ [1:1] ⇄ tail
put(3,3): head ⇄ [3:3] ⇄ [2:2] ⇄ [1:1] ⇄ tail

get(1):   head ⇄ [1:1] ⇄ [3:3] ⇄ [2:2] ⇄ tail  (move to head)

put(4,4): head ⇄ [4:4] ⇄ [1:1] ⇄ [3:3] ⇄ tail  (evict [2:2])
          Most recent ←────────────→ Least recent
```

### Pattern 3: Browser History

Navigate forward and backward through pages.

```python
class BrowserHistory:
    """
    Browser history using doubly linked list.

    Current page is a pointer in the list.
    Can go back (prev) and forward (next).
    """
    def __init__(self, homepage):
        self.current = Node(homepage)

    def visit(self, url):
        """Visit new URL (clears forward history)."""
        new_page = Node(url)
        new_page.prev = self.current
        self.current.next = new_page
        self.current = new_page

    def back(self, steps):
        """Go back in history."""
        while steps > 0 and self.current.prev:
            self.current = self.current.prev
            steps -= 1
        return self.current.val

    def forward(self, steps):
        """Go forward in history."""
        while steps > 0 and self.current.next:
            self.current = self.current.next
            steps -= 1
        return self.current.val
```

---

## Time & Space Complexity

### Operation Complexities

| Operation | Time | Notes |
|-----------|------|-------|
| Insert at head | O(1) | Direct pointer updates |
| Insert at tail | O(n) or O(1) | O(1) if tail pointer maintained |
| Delete node | O(1) | KEY: Given node reference! |
| Insert after node | O(1) | Direct pointer updates |
| Search | O(n) | Linear scan required |
| Reverse | O(n) | Swap all pointers |
| Access kth element | O(n) | No random access |

### Space Complexity

**Per node**: O(1) but 50% more than singly linked list
- Singly linked: 2 fields (val, next)
- Doubly linked: 3 fields (val, next, prev)

**Overhead**: ~50% more memory than singly linked list

---

## Advantages Over Singly Linked List

**1. Delete node with only node reference**:
```python
# Singly linked: Need previous node (O(n) to find)
def delete_singly(head, node):
    current = head
    while current and current.next != node:  # O(n)
        current = current.next
    if current:
        current.next = node.next

# Doubly linked: Direct deletion (O(1))
def delete_doubly(node):
    node.prev.next = node.next  # O(1)
    if node.next:
        node.next.prev = node.prev
```

**2. Bidirectional traversal**:
```python
# Go backwards from node
def print_backwards(node):
    while node:
        print(node.val)
        node = node.prev  # Can't do this with singly linked!
```

**3. Easier implementation of certain structures**:
- LRU Cache
- Browser history
- Deque (double-ended queue)
- Undo/Redo systems

---

## Common LeetCode Problems

### Basic Operations
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 707 | Design Linked List | Medium | All basic operations |
| 430 | Flatten Multilevel DLL | Medium | Recursion + pointer updates |

### LRU Cache Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 146 | LRU Cache | Medium | DLL + HashMap (most common!) |
| 460 | LFU Cache | Hard | Multiple DLLs |

### Browser History Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 1472 | Design Browser History | Medium | Bidirectional traversal |

### Manipulation
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 426 | Convert BST to Sorted DLL | Medium | Inorder traversal |

---

## Common Mistakes

### 1. Forgetting to Update Both Pointers

```python
# ❌ Wrong: Only update next, forget prev
def insert_after_wrong(node, val):
    new_node = Node(val)
    new_node.next = node.next
    node.next = new_node
    # Missing: update prev pointers!

# ✓ Correct: Update both directions
def insert_after_correct(node, val):
    new_node = Node(val)
    new_node.next = node.next
    new_node.prev = node

    if node.next:
        node.next.prev = new_node  # Don't forget!

    node.next = new_node
```

### 2. Null Pointer Access

```python
# ❌ Wrong: Don't check if next exists
def delete_wrong(node):
    node.prev.next = node.next
    node.next.prev = node.prev  # Crash if next is None!

# ✓ Correct: Check before accessing
def delete_correct(node):
    if node.prev:
        node.prev.next = node.next
    if node.next:
        node.next.prev = node.prev
```

### 3. Order of Pointer Updates

```python
# ❌ Wrong: Update order matters!
def insert_after_wrong(node, val):
    new_node = Node(val)
    node.next = new_node  # Lost reference to old next!
    new_node.next = node.next  # Now points to itself!

# ✓ Correct: Update new node first
def insert_after_correct(node, val):
    new_node = Node(val)
    new_node.next = node.next  # Save old next first
    node.next = new_node  # Then update
```

### 4. Not Using Dummy Nodes

```python
# ❌ Complex: Many null checks
def add_first_no_dummy(head, val):
    node = Node(val)
    if head:
        node.next = head
        head.prev = node
    return node

# ✓ Simpler: Dummy nodes eliminate edge cases
class ListWithDummy:
    def __init__(self):
        self.dummy = Node(0)
        self.dummy.next = self.dummy
        self.dummy.prev = self.dummy

    def add_first(self, val):
        # No null checks needed!
        node = Node(val)
        node.next = self.dummy.next
        node.prev = self.dummy
        self.dummy.next.prev = node
        self.dummy.next = node
```

---

## Interview Tips

**When to mention doubly linked lists**:
> "For this problem, I could use a doubly linked list because we need to [delete nodes efficiently / traverse backwards / implement LRU cache]."

**Trade-offs to discuss**:
- Memory: 50% more per node than singly linked
- Time: O(1) deletion with only node reference
- Complexity: More pointer updates, easier to make mistakes

**Common follow-ups**:
- "Why not use an array?" → No O(1) deletion in middle
- "Why not singly linked list?" → Need previous reference for deletion
- "Space concerns?" → Can optimize with XOR linked list (rarely practical)

**Pro tips**:
- Always draw diagrams for pointer updates
- Update new node's pointers first, then existing nodes
- Use dummy head/tail to eliminate null checks
- Test with: empty list, single node, two nodes

---

## Visual Example: Detailed Insertion

```
Initial state:
head → [1] ⇄ [2] ⇄ [3] → None
       ↑
      node

Insert 5 after node (1):

Step 1: Create new node [5]
head → [1]   [2] ⇄ [3]
       ↑     ↑
      node
       [5]

Step 2: new.next = node.next
head → [1]   [2] ⇄ [3]
       ↑     ↑
      node
       [5] →

Step 3: new.prev = node
head → [1] ⇄ [5] → [2] ⇄ [3]
       ↑

Step 4: node.next.prev = new
head → [1] ⇄ [5] ⇄ [2] ⇄ [3]
                  ↑
              (2's prev now points to 5)

Step 5: node.next = new
head → [1] ⇄ [5] ⇄ [2] ⇄ [3]
       ↑
   (1's next now points to 5)

Final:
head → [1] ⇄ [5] ⇄ [2] ⇄ [3] → None
```

---

## Comparison: Singly vs Doubly Linked List

| Feature | Singly Linked | Doubly Linked |
|---------|---------------|---------------|
| Memory per node | 2 fields | 3 fields (+50%) |
| Traversal | Forward only | Bidirectional |
| Delete with node ref | O(n) | O(1) ⭐ |
| Insert after node | O(1) | O(1) |
| Reverse | O(n), complex | O(n), simpler |
| Implementation | Simpler | More complex |
| Use cases | Stack, Queue | LRU, Browser history |

---

## When to Use What

**Use Singly Linked List**:
- Simple stack/queue
- Memory constrained
- Only forward traversal

**Use Doubly Linked List**:
- Need backward traversal
- Frequent deletions with node reference
- LRU cache implementation
- Browser history / undo-redo
- Deque implementation

**Use Array**:
- Need random access
- Mostly read operations
- Size known in advance

**Use Hash Map + DLL**:
- LRU/LFU cache
- Need O(1) lookup AND order maintenance

---

*Common interview question*: "Why use doubly linked list for LRU cache?"

→ Need O(1) removal from middle (can't do with singly linked) AND O(1) lookup (add hash map). Array can't do O(1) deletion from middle.
