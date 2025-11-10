# Binary Tree Basics

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is a Binary Tree?

A **binary tree** is a hierarchical data structure where each node has **at most two children**, commonly called the **left child** and **right child**.

**Key characteristics**:
- **Hierarchical structure**: Root at top, leaves at bottom
- **At most 2 children**: Each node has 0, 1, or 2 children
- **Recursive structure**: Each subtree is also a binary tree
- **No cycles**: One path from root to any node

---

## Binary Tree Structure

```
        1           ← root
       / \
      2   3         ← level 1
     / \   \
    4   5   6       ← level 2 (leaves)
```

**Node structure**:
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

---

## Key Terminology

### Node Types
- **Root**: Top node with no parent (node 1 in example)
- **Leaf**: Node with no children (nodes 4, 5, 6 in example)
- **Internal node**: Node with at least one child (nodes 1, 2, 3)
- **Parent**: Node with children (node 2 is parent of 4 and 5)
- **Child**: Node with a parent (node 4 is child of 2)
- **Sibling**: Nodes with same parent (4 and 5 are siblings)

### Tree Properties
- **Height**: Longest path from root to leaf (height = 2 in example)
- **Depth of node**: Distance from root to node (depth of node 4 = 2)
- **Level**: All nodes at same depth (level 1 has nodes 2, 3)
- **Size**: Total number of nodes (size = 6 in example)

### Special Types
- **Full binary tree**: Every node has 0 or 2 children
- **Complete binary tree**: All levels filled except possibly last (filled left to right)
- **Perfect binary tree**: All internal nodes have 2 children, all leaves at same level
- **Balanced binary tree**: Height of left and right subtrees differ by at most 1 for all nodes

---

## When to Use Binary Trees

✅ **Use Binary Trees when**:
- Need hierarchical data representation (file systems, org charts)
- Want efficient search, insert, delete (when balanced)
- Need to represent expression trees (arithmetic expressions)
- Want to maintain sorted data with fast operations (BST)
- Need priority queue implementation (binary heap)

❌ **Don't use Binary Trees when**:
- Need guaranteed O(1) access by index (use arrays)
- Need hash-based O(1) lookup (use hash maps)
- Tree could become highly unbalanced (use self-balancing trees)
- Memory overhead is critical (pointers consume extra space)

---

## Three Main Traversal Patterns

### Pattern 1: Depth-First Search (DFS)

DFS explores as far as possible along each branch before backtracking.

#### Preorder (Root → Left → Right)
```
Visit order: 1 → 2 → 4 → 5 → 3 → 6
Use cases: Copy tree, prefix expressions
```

```python
def preorder(root):
    """Root → Left → Right"""
    if not root:
        return

    visit(root)           # Process root first
    preorder(root.left)   # Then left subtree
    preorder(root.right)  # Then right subtree
```

#### Inorder (Left → Root → Right)
```
Visit order: 4 → 2 → 5 → 1 → 3 → 6
Use cases: Get sorted values from BST, infix expressions
```

```python
def inorder(root):
    """Left → Root → Right"""
    if not root:
        return

    inorder(root.left)    # Process left subtree first
    visit(root)           # Then root
    inorder(root.right)   # Then right subtree
```

**Key insight**: Inorder traversal of BST gives sorted order!

#### Postorder (Left → Right → Root)
```
Visit order: 4 → 5 → 2 → 6 → 3 → 1
Use cases: Delete tree, postfix expressions, calculate tree size
```

```python
def postorder(root):
    """Left → Right → Root"""
    if not root:
        return

    postorder(root.left)   # Process left subtree first
    postorder(root.right)  # Then right subtree
    visit(root)            # Then root (process after children)
```

**Why postorder for deletion?**
- Must delete children before parent (can't access children after deleting parent)
- Bottom-up processing (leaves deleted first, root last)

### Pattern 2: Breadth-First Search (BFS) / Level Order

BFS explores all nodes at current depth before moving to next depth.

```
Visit order: 1 → 2 → 3 → 4 → 5 → 6
Use cases: Level-by-level processing, shortest path, serialization
```

```python
from collections import deque

def level_order(root):
    """Level-by-level traversal using queue"""
    if not root:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()  # Process current node
        visit(node)

        # Add children to queue
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
```

**Key difference from DFS**:
- DFS uses **stack** (recursion = implicit stack)
- BFS uses **queue** (FIFO = level-by-level)

### Pattern 3: Level-by-Level Processing

Process each level as a group (not just individual nodes).

```python
def level_order_grouped(root):
    """Process each level as a group"""
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)  # KEY: Snapshot current level size
        level_nodes = []

        # Process all nodes at current level
        for _ in range(level_size):
            node = queue.popleft()
            level_nodes.append(node.val)

            # Add children for next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_nodes)

    return result  # [[1], [2, 3], [4, 5, 6]]
```

---

## Recursion Patterns for Binary Trees

### Pattern 1: Top-Down (Preorder-style)

Pass information **down** from parent to children.

```python
def top_down(root, param):
    """
    Pass information from parent to children.

    Examples: Print paths, sum paths, level assignment
    """
    if not root:
        return

    # Process current node with param from parent
    result = process(root, param)

    # Pass result down to children
    top_down(root.left, result)
    top_down(root.right, result)
```

**Use cases**:
- Calculate depth of each node (pass depth + 1 to children)
- Check if path sum exists (pass remaining sum to children)
- Print all root-to-leaf paths (pass current path to children)

### Pattern 2: Bottom-Up (Postorder-style)

Collect information **up** from children to parent.

```python
def bottom_up(root):
    """
    Collect information from children, return to parent.

    Examples: Height, diameter, balanced check, path sum
    """
    if not root:
        return base_case

    # Collect information from children
    left_result = bottom_up(root.left)
    right_result = bottom_up(root.right)

    # Combine children results + current node
    return combine(left_result, right_result, root)
```

**Use cases**:
- Calculate height (max of children heights + 1)
- Check if balanced (compare children heights)
- Find diameter (max of left_height + right_height)
- Calculate tree sum (sum of children + root)

**Key difference**:
- Top-down: **Push** data down (preorder-like)
- Bottom-up: **Pull** data up (postorder-like)

---

## Common Algorithms

### 1. Maximum Depth (Bottom-Up)

```python
def maxDepth(root):
    """
    Bottom-up: Collect heights from children.

    Time: O(n) - visit each node once
    Space: O(h) - recursion stack (h = height)
    """
    if not root:
        return 0

    # Get depths from children
    left_depth = maxDepth(root.left)
    right_depth = maxDepth(root.right)

    # Combine: max of children + 1
    return max(left_depth, right_depth) + 1
```

### 2. Is Balanced (Bottom-Up with Early Exit)

```python
def isBalanced(root):
    """
    Check if tree is balanced (heights differ by at most 1).

    Time: O(n)
    Space: O(h)

    Optimization: Return -1 for unbalanced to avoid extra work.
    """
    def height(node):
        if not node:
            return 0

        # Get children heights
        left_height = height(node.left)
        right_height = height(node.right)

        # Early exit if unbalanced
        if left_height == -1 or right_height == -1:
            return -1
        if abs(left_height - right_height) > 1:
            return -1

        # Return height if balanced
        return max(left_height, right_height) + 1

    return height(root) != -1
```

**Key optimization**: Return -1 as sentinel for "unbalanced" to avoid processing rest of tree.

### 3. Diameter of Tree (Bottom-Up with Global State)

```python
def diameterOfBinaryTree(root):
    """
    Find longest path between any two nodes.

    Time: O(n)
    Space: O(h)

    Key insight: Diameter through a node = left_height + right_height
    """
    diameter = [0]  # Use list to allow modification in nested function

    def height(node):
        if not node:
            return 0

        left_height = height(node.left)
        right_height = height(node.right)

        # Update diameter (path through current node)
        diameter[0] = max(diameter[0], left_height + right_height)

        # Return height for parent
        return max(left_height, right_height) + 1

    height(root)
    return diameter[0]
```

**Key pattern**: Calculate two things at once:
1. Height (return value for parent)
2. Diameter (update global variable)

### 4. Path Sum (Top-Down)

```python
def hasPathSum(root, targetSum):
    """
    Check if root-to-leaf path exists with sum = targetSum.

    Time: O(n)
    Space: O(h)

    Top-down: Pass remaining sum down to children.
    """
    if not root:
        return False

    # Check if leaf with matching sum
    if not root.left and not root.right:
        return root.val == targetSum

    # Recursively check children with remaining sum
    remaining = targetSum - root.val
    return (hasPathSum(root.left, remaining) or
            hasPathSum(root.right, remaining))
```

### 5. Invert Binary Tree

```python
def invertTree(root):
    """
    Mirror the tree (swap all left and right children).

    Time: O(n)
    Space: O(h)

    Can be done preorder, inorder, or postorder.
    """
    if not root:
        return None

    # Swap children (postorder style)
    left = invertTree(root.left)
    right = invertTree(root.right)

    root.left = right
    root.right = left

    return root
```

### 6. Lowest Common Ancestor (LCA)

```python
def lowestCommonAncestor(root, p, q):
    """
    Find lowest (deepest) node that is ancestor of both p and q.

    Time: O(n)
    Space: O(h)

    Key insight: LCA is where paths to p and q diverge.
    """
    # Base case: found one of the nodes or reached null
    if not root or root == p or root == q:
        return root

    # Search in left and right subtrees
    left = lowestCommonAncestor(root.left, p, q)
    right = lowestCommonAncestor(root.right, p, q)

    # Both found in different subtrees → current node is LCA
    if left and right:
        return root

    # One found → return it (propagate up)
    return left if left else right
```

**Cases**:
- Both in left subtree → LCA is in left
- Both in right subtree → LCA is in right
- One in left, one in right → current node is LCA
- One is ancestor of other → that node is LCA

---

## Iterative Traversal (Using Explicit Stack)

### Iterative Preorder (Root → Left → Right)

```python
def preorderIterative(root):
    """
    Iterative preorder using stack.

    Time: O(n)
    Space: O(h)
    """
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)

        # Push right first (so left is processed first)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result
```

### Iterative Inorder (Left → Root → Right)

```python
def inorderIterative(root):
    """
    Iterative inorder using stack.

    Time: O(n)
    Space: O(h)

    Harder than preorder: Must go all the way left first.
    """
    result = []
    stack = []
    current = root

    while current or stack:
        # Go all the way left
        while current:
            stack.append(current)
            current = current.left

        # Process node
        current = stack.pop()
        result.append(current.val)

        # Go right
        current = current.right

    return result
```

### Iterative Postorder (Left → Right → Root)

```python
def postorderIterative(root):
    """
    Iterative postorder using stack.

    Time: O(n)
    Space: O(h)

    Hardest iterative traversal: Must visit node twice.
    Trick: Do reverse preorder (Root → Right → Left), then reverse result.
    """
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)

        # Push left first (so right is processed first)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    # Reverse to get postorder
    return result[::-1]
```

---

## Time & Space Complexity

**Traversal Complexity**:
| Operation | Time | Space | Notes |
|-----------|------|-------|-------|
| Preorder DFS | O(n) | O(h) | h = height (recursion stack) |
| Inorder DFS | O(n) | O(h) | h = height |
| Postorder DFS | O(n) | O(h) | h = height |
| Level Order BFS | O(n) | O(w) | w = max width (queue size) |

**Where**:
- n = number of nodes
- h = height of tree
- w = maximum width (max nodes at any level)

**Best case** (balanced tree): h = log n, w = n/2
**Worst case** (skewed tree): h = n, w = 1

**Why O(h) space for recursion?**
- At any point, recursion stack contains path from root to current node
- Maximum depth of recursion = height of tree
- For balanced tree: O(log n), for skewed tree: O(n)

---

## Common Patterns Summary

| Pattern | Direction | Use Case | Example |
|---------|-----------|----------|---------|
| Top-Down | Parent → Children | Pass data down | Path sum, print paths |
| Bottom-Up | Children → Parent | Collect data up | Height, balanced check |
| DFS Preorder | Root → Left → Right | Copy tree, prefix | Clone tree |
| DFS Inorder | Left → Root → Right | Sorted order | BST validation |
| DFS Postorder | Left → Right → Root | Delete, calculate | Tree size, delete |
| BFS Level Order | Level by level | Shortest path | Min depth |

---

## LeetCode Problems by Pattern

### Traversal Basics
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 144 | Binary Tree Preorder | Easy | DFS Preorder |
| 94 | Binary Tree Inorder | Easy | DFS Inorder |
| 145 | Binary Tree Postorder | Easy | DFS Postorder |
| 102 | Binary Tree Level Order | Medium | BFS |
| 103 | Binary Tree Zigzag Level Order | Medium | BFS variant |

### Tree Properties
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 104 | Maximum Depth | Easy | Bottom-up DFS |
| 111 | Minimum Depth | Easy | BFS (better than DFS) |
| 110 | Balanced Binary Tree | Easy | Bottom-up with early exit |
| 543 | Diameter of Binary Tree | Easy | Bottom-up with global state |
| 100 | Same Tree | Easy | Simultaneous DFS |

### Path Problems
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 112 | Path Sum | Easy | Top-down DFS |
| 113 | Path Sum II | Medium | Top-down with backtracking |
| 437 | Path Sum III | Medium | Top-down with hash map |
| 257 | Binary Tree Paths | Easy | Top-down DFS |
| 124 | Binary Tree Maximum Path Sum | Hard | Bottom-up global max |

### Tree Construction
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 226 | Invert Binary Tree | Easy | Any traversal |
| 101 | Symmetric Tree | Easy | Simultaneous DFS |
| 105 | Construct from Preorder + Inorder | Medium | Recursion + Hash map |
| 106 | Construct from Inorder + Postorder | Medium | Recursion + Hash map |

### LCA and Ancestors
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 236 | Lowest Common Ancestor | Medium | Bottom-up DFS |
| 235 | LCA of BST | Medium | Top-down (use BST property) |

---

## Common Mistakes

1. **Forgetting base case**:
```python
# ❌ Wrong: Stack overflow
def maxDepth(root):
    return max(maxDepth(root.left), maxDepth(root.right)) + 1

# ✓ Correct: Check for null
def maxDepth(root):
    if not root:
        return 0
    return max(maxDepth(root.left), maxDepth(root.right)) + 1
```

2. **Confusing node vs value**:
```python
# ❌ Wrong: Comparing node objects
if root.left == 5:

# ✓ Correct: Compare values
if root.left and root.left.val == 5:
```

3. **Not checking for null before accessing**:
```python
# ❌ Wrong: AttributeError if root.left is None
if root.left.val == 5:

# ✓ Correct: Check for null first
if root.left and root.left.val == 5:
```

4. **Modifying tree during traversal**:
```python
# ❌ Wrong: Deleting while traversing
def deleteNodes(root):
    if root.left:
        root.left = None  # Lost reference to subtree!
        deleteNodes(root.left)  # Trying to access None

# ✓ Correct: Recurse before modifying
def deleteNodes(root):
    if root.left:
        deleteNodes(root.left)
        root.left = None
```

5. **Forgetting to return value**:
```python
# ❌ Wrong: Returns None instead of modified tree
def invertTree(root):
    if not root:
        return
    root.left, root.right = invertTree(root.right), invertTree(root.left)
    # Forgot to return root!

# ✓ Correct: Return the root
def invertTree(root):
    if not root:
        return None
    root.left, root.right = invertTree(root.right), invertTree(root.left)
    return root
```

---

## Interview Tips

**When asked about binary trees**:
> "First, I'll clarify if it's a binary tree, BST, or balanced tree. Then I'll consider if I need DFS (for paths/depths) or BFS (for level-by-level)."

**Choosing traversal order**:
- Need sorted values from BST? → Inorder
- Need to copy tree structure? → Preorder
- Need to delete tree? → Postorder
- Need level-by-level processing? → BFS

**DFS vs BFS**:
- DFS: Better for path problems, tree properties (height, diameter)
- BFS: Better for shortest path, level problems, min depth

**Recursion vs Iteration**:
- Recursion: Cleaner, easier to write (most tree problems)
- Iteration: No stack overflow risk, sometimes faster

**Pro tips**:
- Draw the tree and trace your algorithm
- Consider base cases: empty tree, single node, two nodes
- For path problems, think top-down (pass data down)
- For tree properties, think bottom-up (collect data up)
- Use global variables for cross-subtree maximums (diameter, path sum)
- Remember: Inorder of BST = sorted order!

---

## Why Trees Are Important

**Fundamental to CS**:
- File systems (folders are trees)
- DOM (HTML elements are trees)
- Abstract syntax trees (code parsing)
- Decision trees (ML algorithms)
- Database indexes (B-trees)

**Interview frequency**:
- 30-40% of coding interviews include tree problems
- Tests recursion understanding (critical skill)
- Natural fit for dividing problems into subproblems

**Real-world applications**:
- File system navigation
- Organization charts
- Tournament brackets
- Expression evaluation
- AI game trees (chess, go)

---

## Template Checklist

Before starting a binary tree problem, ask:

1. ✓ What traversal order do I need? (Preorder/Inorder/Postorder/Level)
2. ✓ Do I need to pass data down (top-down) or collect data up (bottom-up)?
3. ✓ What's the base case? (Usually: if not root, return)
4. ✓ What do I return? (Modified tree, value, boolean?)
5. ✓ Do I need extra data structure? (Hash map, global variable?)
6. ✓ Is there an early exit condition? (For optimization)

---

## Related Data Structures

**Binary Tree relates to**:
- **Binary Search Tree (BST)**: Binary tree with ordering property
- **Binary Heap**: Complete binary tree with heap property
- **Trie**: Multi-way tree for strings
- **Segment Tree**: Binary tree for range queries
- **Fenwick Tree**: Implicit binary tree for prefix sums

**Difference from N-ary tree**:
- Binary tree: At most 2 children
- N-ary tree: At most N children (arbitrary branching factor)

---

*Common interview follow-up*: "Can you do this iteratively instead of recursively?"
→ Use explicit stack for DFS, queue for BFS. More code but same time/space complexity.
