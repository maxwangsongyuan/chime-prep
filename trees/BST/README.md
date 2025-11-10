# Binary Search Tree (BST)

**Difficulty**: Easy to Hard
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is a Binary Search Tree?

A **Binary Search Tree (BST)** is a special type of binary tree with an **ordering property** that makes it extremely efficient for searching, inserting, and deleting elements.

**BST Property** (The Golden Rule):
```
For EVERY node in the tree:
• All values in LEFT subtree < node.val
• All values in RIGHT subtree > node.val
```

**Why BSTs Matter**:
- **Efficient Search**: O(log n) average case (like binary search on array!)
- **Maintains Order**: Inorder traversal gives sorted sequence
- **Dynamic**: Unlike sorted arrays, efficient insertion/deletion
- **Foundation**: Basis for balanced trees (AVL, Red-Black trees)
- **Real-world Use**: Databases, file systems, compilers

## Visual Example

```
Valid BST:
        8
       / \
      3   10
     / \    \
    1   6   14
       / \   /
      4   7 13

• Left of 8: all values < 8 ✓
• Right of 8: all values > 8 ✓
• Recursively true for all nodes ✓
```

```
NOT a BST (violates property):
        8
       / \
      3   10
     / \    \
    1   6   14
       / \   /
      4   9 13
            ↑
    9 < 10, but 9 > 8!
    (9 is in right subtree of 8, but 9 < 8)
```

## Core BST Operations

### 1. Search in BST

```python
def search_bst(root, target):
    """
    Search for value in BST.

    Time: O(h) where h is height
          Best case: O(log n) for balanced tree
          Worst case: O(n) for skewed tree
    Space: O(1) iterative, O(h) recursive

    Key insight: Use BST property to eliminate half the tree!
    """
    # Iterative (preferred in interviews - O(1) space)
    current = root
    while current:
        if target == current.val:
            return current  # Found!
        elif target < current.val:
            current = current.left  # Go left
        else:
            current = current.right  # Go right

    return None  # Not found

    # Recursive (elegant but O(h) space)
    # if not root:
    #     return None
    # if target == root.val:
    #     return root
    # elif target < root.val:
    #     return search_bst(root.left, target)
    # else:
    #     return search_bst(root.right, target)
```

**Why O(log n)?**
- Each comparison eliminates half the remaining nodes (like binary search!)
- Height of balanced tree: log₂(n)
- Example: 1000 nodes → ~10 comparisons

### 2. Insert into BST

```python
def insert_bst(root, val):
    """
    Insert value into BST.

    Time: O(h) - traverse from root to leaf
    Space: O(h) for recursion stack

    Strategy:
    1. If empty, create new node
    2. If val < root.val, insert in left subtree
    3. If val > root.val, insert in right subtree
    4. If val == root.val, typically ignore (or handle duplicates)
    """
    # Base case: empty tree or leaf position
    if not root:
        return TreeNode(val)

    # Recursive case: navigate to correct position
    if val < root.val:
        root.left = insert_bst(root.left, val)
    elif val > root.val:
        root.right = insert_bst(root.right, val)
    # else: val == root.val, ignore duplicates

    return root
```

### 3. Delete from BST

```python
def delete_bst(root, val):
    """
    Delete value from BST (most complex operation!).

    Time: O(h) - find node + restructure
    Space: O(h) for recursion

    Three cases:
    1. Leaf node: simply remove
    2. One child: replace with child
    3. Two children: replace with inorder successor (or predecessor)
    """
    if not root:
        return None

    # Navigate to node to delete
    if val < root.val:
        root.left = delete_bst(root.left, val)
    elif val > root.val:
        root.right = delete_bst(root.right, val)
    else:
        # Found node to delete! Handle 3 cases:

        # Case 1: Leaf node (no children)
        if not root.left and not root.right:
            return None

        # Case 2: One child
        if not root.left:
            return root.right  # Replace with right child
        if not root.right:
            return root.left   # Replace with left child

        # Case 3: Two children
        # Replace with inorder successor (leftmost in right subtree)
        successor = find_min(root.right)
        root.val = successor.val  # Copy successor value
        root.right = delete_bst(root.right, successor.val)  # Delete successor

    return root

def find_min(node):
    """Find leftmost (minimum) node."""
    while node.left:
        node = node.left
    return node
```

**Why use inorder successor?**
- It's the next largest value (smallest in right subtree)
- Maintains BST property after replacement
- Alternative: use inorder predecessor (largest in left subtree)

### 4. Validate BST

```python
def is_valid_bst(root):
    """
    Check if tree is a valid BST.

    Time: O(n) - must check every node
    Space: O(h) for recursion

    COMMON MISTAKE: Don't just check node.left < node < node.right!
    Must ensure ALL left subtree < node < ALL right subtree

    Solution: Use valid range [min, max] for each node
    """
    def validate(node, min_val, max_val):
        # Base case: empty tree is valid
        if not node:
            return True

        # Check current node value is in valid range
        if not (min_val < node.val < max_val):
            return False

        # Recursively validate subtrees with updated ranges
        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))

    return validate(root, float('-inf'), float('inf'))
```

**Key Insight**:
```
For node with value 8:
• Left subtree: all values must be in range (-∞, 8)
• Right subtree: all values must be in range (8, +∞)
```

## Important BST Properties

### Property 1: Inorder Traversal Gives Sorted Order

```python
def inorder_traversal(root):
    """
    Inorder traversal of BST gives values in sorted order!

    Order: Left → Root → Right

    This is THE KEY property used in many BST problems!
    """
    result = []

    def inorder(node):
        if not node:
            return
        inorder(node.left)    # Visit left
        result.append(node.val)  # Visit root
        inorder(node.right)   # Visit right

    inorder(root)
    return result  # [1, 3, 4, 6, 7, 8, 10, 13, 14] for example above
```

**Why this matters**:
- Kth smallest element: do inorder, return kth element
- Check if BST: inorder should be strictly increasing
- Range queries: stop inorder when out of range

### Property 2: Range-based Operations

```python
def range_sum_bst(root, low, high):
    """
    Sum all values in range [low, high].

    Time: O(n) worst case, but often much better!
    Space: O(h)

    Key optimization: Use BST property to prune branches!
    """
    if not root:
        return 0

    # Current node outside range
    if root.val < low:
        return range_sum_bst(root.right, low, high)  # Only check right
    if root.val > high:
        return range_sum_bst(root.left, low, high)   # Only check left

    # Current node in range, check both subtrees
    return (root.val +
            range_sum_bst(root.left, low, high) +
            range_sum_bst(root.right, low, high))
```

### Property 3: Successor and Predecessor

```python
def find_successor(root, node):
    """
    Find inorder successor (next larger value).

    Two cases:
    1. If node has right child: successor is leftmost in right subtree
    2. Else: successor is lowest ancestor whose left child contains node
    """
    # Case 1: Has right child
    if node.right:
        return find_min(node.right)

    # Case 2: No right child, go up to find ancestor
    successor = None
    current = root
    while current:
        if node.val < current.val:
            successor = current  # Potential successor
            current = current.left
        elif node.val > current.val:
            current = current.right
        else:
            break

    return successor

def find_predecessor(root, node):
    """
    Find inorder predecessor (previous smaller value).

    Mirror of successor:
    1. If node has left child: predecessor is rightmost in left subtree
    2. Else: predecessor is lowest ancestor whose right child contains node
    """
    # Case 1: Has left child
    if node.left:
        return find_max(node.left)

    # Case 2: No left child
    predecessor = None
    current = root
    while current:
        if node.val > current.val:
            predecessor = current
            current = current.right
        elif node.val < current.val:
            current = current.left
        else:
            break

    return predecessor
```

---

## Common BST Patterns

### Pattern 1: BST + Inorder = Sorted Array

**Use when**: Problem mentions "kth smallest", "sorted", "in-order"

**Template**:
```python
def kth_smallest(root, k):
    """Find kth smallest element (1-indexed)."""
    result = []

    def inorder(node):
        if not node or len(result) >= k:
            return
        inorder(node.left)
        result.append(node.val)
        inorder(node.right)

    inorder(root)
    return result[k - 1] if len(result) >= k else None
```

**Optimization**: Stop early when k elements found!
```python
def kth_smallest_optimized(root, k):
    """Stop as soon as kth element is found."""
    self.count = 0
    self.result = None

    def inorder(node):
        if not node or self.result is not None:
            return

        inorder(node.left)

        self.count += 1
        if self.count == k:
            self.result = node.val
            return

        inorder(node.right)

    inorder(root)
    return self.result
```

### Pattern 2: BST + Range = Pruning

**Use when**: Problem involves range [low, high], boundaries

**Template**:
```python
def range_operation(root, low, high):
    """Generic template for range-based BST operations."""
    if not root:
        return base_case

    # Prune left subtree if root too large
    if root.val < low:
        return range_operation(root.right, low, high)

    # Prune right subtree if root too small
    if root.val > high:
        return range_operation(root.left, low, high)

    # Root in range, process both subtrees
    return combine(
        root.val,
        range_operation(root.left, low, high),
        range_operation(root.right, low, high)
    )
```

### Pattern 3: BST Construction

**Use when**: Build BST from preorder, inorder, or sorted array

**From Sorted Array** (creates balanced BST):
```python
def sorted_array_to_bst(nums):
    """
    Convert sorted array to balanced BST.

    Time: O(n) - visit each element once
    Space: O(log n) for recursion (balanced tree)

    Key: Middle element becomes root (maintains balance)
    """
    if not nums:
        return None

    mid = len(nums) // 2
    root = TreeNode(nums[mid])

    root.left = sorted_array_to_bst(nums[:mid])
    root.right = sorted_array_to_bst(nums[mid + 1:])

    return root
```

**From Preorder** (first element is root):
```python
def bst_from_preorder(preorder):
    """
    Construct BST from preorder traversal.

    Time: O(n)
    Space: O(h)

    Key: Use valid range to determine where to place each value
    """
    self.idx = 0

    def build(min_val, max_val):
        if self.idx >= len(preorder):
            return None

        val = preorder[self.idx]

        # Check if current value is in valid range
        if not (min_val < val < max_val):
            return None

        # Create node and advance index
        node = TreeNode(val)
        self.idx += 1

        # Build subtrees with updated ranges
        node.left = build(min_val, val)
        node.right = build(val, max_val)

        return node

    return build(float('-inf'), float('inf'))
```

### Pattern 4: BST to Greater Tree

**Use when**: Need to modify node values based on larger values

```python
def bst_to_greater_tree(root):
    """
    Convert BST to Greater Sum Tree.
    Each node = original value + sum of all larger values.

    Time: O(n)
    Space: O(h)

    Key: Reverse inorder (Right → Root → Left)
    This processes nodes in DESCENDING order!
    """
    self.sum = 0

    def reverse_inorder(node):
        if not node:
            return

        # Process right first (larger values)
        reverse_inorder(node.right)

        # Update current node
        self.sum += node.val
        node.val = self.sum

        # Process left (smaller values)
        reverse_inorder(node.left)

    reverse_inorder(root)
    return root
```

---

## Time Complexity Summary

| Operation | Average Case | Worst Case | Notes |
|-----------|-------------|------------|-------|
| Search | O(log n) | O(n) | Worst case: skewed tree |
| Insert | O(log n) | O(n) | Same as search |
| Delete | O(log n) | O(n) | Same as search |
| Find Min/Max | O(log n) | O(n) | Go all left/right |
| Inorder | O(n) | O(n) | Visit every node |
| Validate | O(n) | O(n) | Must check every node |

**Why O(log n) average?**
- Balanced BST has height h ≈ log₂(n)
- Each operation traverses from root to leaf
- Example: 1,000,000 nodes → ~20 comparisons!

**Why O(n) worst case?**
- Skewed tree (degenerate to linked list)
- Height h = n
- Solution: Use self-balancing trees (AVL, Red-Black)

---

## Common Mistakes

### Mistake 1: Invalid BST Check
```python
# ❌ WRONG: Only checks immediate children
def is_valid_bst_wrong(root):
    if not root:
        return True
    if root.left and root.left.val >= root.val:
        return False
    if root.right and root.right.val <= root.val:
        return False
    return is_valid_bst_wrong(root.left) and is_valid_bst_wrong(root.right)

# This fails for:
#     5
#    / \
#   1   6
#      / \
#     3   7
# 3 < 6 ✓ but 3 < 5 ✗

# ✓ CORRECT: Use valid range
def is_valid_bst(root, min_val=float('-inf'), max_val=float('inf')):
    if not root:
        return True
    if not (min_val < root.val < max_val):
        return False
    return (is_valid_bst(root.left, min_val, root.val) and
            is_valid_bst(root.right, root.val, max_val))
```

### Mistake 2: Delete Node - Forgetting Two Children Case
```python
# ❌ WRONG: Doesn't handle two children
def delete_wrong(root, val):
    if not root:
        return None
    if val < root.val:
        root.left = delete_wrong(root.left, val)
    elif val > root.val:
        root.right = delete_wrong(root.right, val)
    else:
        if not root.left:
            return root.right
        if not root.right:
            return root.left
        # Missing: two children case!
    return root

# ✓ CORRECT: Handle all three cases
def delete_correct(root, val):
    # ... navigate to node ...
    else:
        # Case 1 & 2: 0 or 1 child
        if not root.left:
            return root.right
        if not root.right:
            return root.left

        # Case 3: Two children
        successor = find_min(root.right)
        root.val = successor.val
        root.right = delete_correct(root.right, successor.val)
    return root
```

### Mistake 3: Not Handling Equal Values
```python
# ❌ WRONG: No duplicate handling strategy
def insert_wrong(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_wrong(root.left, val)
    else:  # What if val == root.val?
        root.right = insert_wrong(root.right, val)
    return root

# ✓ CORRECT: Explicitly handle duplicates
def insert_correct(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_correct(root.left, val)
    elif val > root.val:
        root.right = insert_correct(root.right, val)
    # else: val == root.val, ignore (or handle based on requirements)
    return root
```

### Mistake 4: Inorder Without Stopping Early
```python
# ❌ INEFFICIENT: Always traverses entire tree
def kth_smallest_slow(root, k):
    result = []
    def inorder(node):
        if not node:
            return
        inorder(node.left)
        result.append(node.val)
        inorder(node.right)
    inorder(root)
    return result[k - 1]  # O(n) time even if k=1!

# ✓ OPTIMIZED: Stop after k elements
def kth_smallest_fast(root, k):
    self.count = 0
    self.result = None

    def inorder(node):
        if not node or self.result is not None:
            return
        inorder(node.left)
        self.count += 1
        if self.count == k:
            self.result = node.val
            return  # Stop early!
        inorder(node.right)

    inorder(root)
    return self.result  # O(k) time
```

---

## LeetCode Problems by Pattern

### Validation & Properties
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 98 | Validate Binary Search Tree | Medium | Valid range method |
| 700 | Search in BST | Easy | Basic BST search |
| 235 | Lowest Common Ancestor of BST | Medium | Use BST ordering |
| 270 | Closest BST Value | Easy | Binary search approach |

### Insertion & Deletion
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 701 | Insert into BST | Medium | Recursive insertion |
| 450 | Delete Node in BST | Medium | Three cases |

### Inorder-based Problems
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 230 | Kth Smallest Element in BST | Medium | Inorder = sorted |
| 285 | Inorder Successor in BST | Medium | Successor algorithm |
| 510 | Inorder Successor in BST II | Medium | With parent pointer |
| 173 | BST Iterator | Medium | Controlled inorder |
| 783 | Minimum Distance Between BST Nodes | Easy | Inorder differences |
| 530 | Minimum Absolute Difference in BST | Easy | Same as 783 |

### Range-based Problems
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 938 | Range Sum of BST | Easy | Pruning with ranges |
| 669 | Trim a BST | Medium | Range-based pruning |

### Construction Problems
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 108 | Convert Sorted Array to BST | Easy | Build balanced BST |
| 109 | Convert Sorted List to BST | Medium | Linked list variant |
| 1008 | Construct BST from Preorder | Medium | Preorder + ranges |

### Modification Problems
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 538 | Convert BST to Greater Tree | Medium | Reverse inorder |
| 1038 | BST to Greater Sum Tree | Medium | Same as 538 |

### Advanced Problems
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 99 | Recover BST | Medium | Two swapped nodes |
| 96 | Unique BSTs | Medium | Catalan number DP |
| 95 | Unique BSTs II | Medium | Generate all BSTs |
| 272 | Closest BST Values (k closest) | Hard | Inorder + queue |

---

## Interview Tips

### When to Use BST

✅ **Use BST when**:
- Need to maintain sorted order with insertions/deletions
- Frequent search operations (better than unsorted array)
- Range queries (sum, count between low and high)
- Finding kth smallest/largest
- Predecessor/successor queries

❌ **Don't use BST when**:
- Only need sorted output once (just sort array!)
- Need exact O(log n) guarantee (use balanced tree like AVL)
- Need O(1) access by index (use array)
- Need fast max/min (use heap instead)

### Communication Tips

**When explaining BST**:
1. Start with the BST property: left < node < right
2. Mention it's like binary search on a tree
3. State time complexity for your approach
4. Discuss balanced vs skewed cases
5. Consider using inorder traversal for sorted sequence

**Common follow-ups**:
- "What if the tree is unbalanced?" → Mention AVL or Red-Black trees
- "Can you do better than O(n) space?" → Iterative with O(h) space
- "How would you handle duplicates?" → Define strategy (left or right)
- "What about multi-threaded access?" → Mention locking strategies

### Pattern Recognition

```
Problem mentions:          Think:
├─ "sorted"               → Inorder traversal
├─ "kth smallest"         → Inorder with counter
├─ "range [low, high]"    → Pruning branches
├─ "validate BST"         → Valid range method
├─ "build BST"            → Sorted array → pick middle
└─ "modify values"        → Reverse inorder
```

---

## BST vs Other Data Structures

| Feature | BST | Hash Table | Sorted Array |
|---------|-----|------------|--------------|
| Search | O(log n) avg | O(1) avg | O(log n) |
| Insert | O(log n) avg | O(1) avg | O(n) |
| Delete | O(log n) avg | O(1) avg | O(n) |
| Ordered? | Yes | No | Yes |
| Range query | O(log n + k) | O(n) | O(log n + k) |
| Memory | O(n) | O(n) | O(n) |
| Find kth | O(k) | O(n) | O(1) |

**When to choose each**:
- **BST**: Need order + dynamic updates
- **Hash Table**: Only need fast lookup, no order
- **Sorted Array**: Mostly read, rare updates

---

## Advanced: Self-Balancing Trees

**Problem with basic BST**: Can degenerate to O(n) if insertions are sorted.

**Solution**: Self-balancing BSTs maintain O(log n) height.

### AVL Tree
- Maintains height balance: |left_height - right_height| ≤ 1
- Rotations to rebalance after insert/delete
- Strictly balanced, fast search

### Red-Black Tree
- Colors nodes red/black
- Less strict balancing than AVL
- Faster insert/delete, slightly slower search
- Used in: Java TreeMap, C++ std::map

### B-Tree
- Generalizes BST to more than 2 children
- Used in databases and filesystems
- Minimizes disk reads

---

## Practice Strategy

### Week 1: Fundamentals (Easy Problems)
1. Search in BST (LC 700)
2. Insert into BST (LC 701)
3. Range Sum of BST (LC 938)
4. Minimum Absolute Difference (LC 530)

### Week 2: Validation & Construction (Medium)
1. Validate BST (LC 98)
2. Convert Sorted Array to BST (LC 108)
3. Kth Smallest Element (LC 230)
4. Lowest Common Ancestor (LC 235)

### Week 3: Advanced Operations (Medium)
1. Delete Node (LC 450)
2. Inorder Successor (LC 285)
3. Trim a BST (LC 669)
4. BST to Greater Tree (LC 538)

### Week 4: Hard Problems
1. Recover BST (LC 99)
2. Closest BST Values (LC 272)
3. Unique BSTs II (LC 95)

---

## Quick Reference

**BST Property**:
```python
# For every node:
node.left.val < node.val < node.right.val
```

**Common Operations**:
```python
# Search: O(log n) average
while node:
    if target < node.val:
        node = node.left
    else:
        node = node.right

# Insert: O(log n) average
if val < node.val:
    node.left = insert(node.left, val)
else:
    node.right = insert(node.right, val)

# Inorder (gives sorted):
inorder(node.left)
process(node)
inorder(node.right)
```

---

*Remember: The BST property is what makes these trees powerful. Always leverage the ordering to prune branches and achieve O(log n) operations!*
