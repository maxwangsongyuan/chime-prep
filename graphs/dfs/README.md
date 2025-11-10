# Depth-First Search (DFS)

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is DFS?

DFS is a graph/tree traversal algorithm that explores as far as possible along each branch before backtracking.

**Key characteristic**: Uses a **stack** (LIFO) or **recursion**.

## When to Use DFS

✅ **Use DFS when you need**:
- Detect cycles in a graph
- Find all possible paths
- Explore all nodes (complete traversal)
- Topological sorting
- Check connectivity
- Backtracking problems

❌ **Don't use DFS when**:
- Need shortest path in unweighted graph (use BFS)
- Level-by-level processing required (use BFS)

## Time & Space Complexity

- **Time**: O(V + E) where V = vertices, E = edges
- **Space**: O(V) for recursion stack / explicit stack + visited set

## Recursive DFS Template

```python
def dfs_recursive(node, visited):
    """
    Recursive DFS template.
    Most intuitive and commonly used.
    """
    if node in visited:
        return

    visited.add(node)
    print(f"Visiting: {node}")

    # Recursively visit all neighbors
    for neighbor in get_neighbors(node):
        if neighbor not in visited:
            dfs_recursive(neighbor, visited)
```

## Iterative DFS Template

```python
def dfs_iterative(start):
    """
    Iterative DFS using explicit stack.
    Useful when recursion depth is a concern.
    """
    stack = [start]
    visited = set()

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        print(f"Visiting: {node}")

        # Add neighbors to stack
        for neighbor in get_neighbors(node):
            if neighbor not in visited:
                stack.append(neighbor)

    return visited
```

## Three-Color DFS for Cycle Detection

```python
def has_cycle(graph):
    """
    Detect cycle using 3-color DFS.
    WHITE (0) = not visited
    GRAY (1) = currently exploring
    BLACK (2) = completely explored
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}

    def dfs(node):
        if color[node] == GRAY:
            return True  # Back edge = cycle!

        if color[node] == BLACK:
            return False  # Already processed

        color[node] = GRAY  # Mark as exploring

        for neighbor in graph[node]:
            if dfs(neighbor):
                return True

        color[node] = BLACK  # Mark as done
        return False

    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True

    return False
```

## Common Patterns

### 1. DFS with Return Value (Path Finding)
```python
def dfs_find_path(node, target, path, visited):
    """Find path to target."""
    if node == target:
        return path + [node]

    visited.add(node)

    for neighbor in get_neighbors(node):
        if neighbor not in visited:
            result = dfs_find_path(neighbor, target, path + [node], visited)
            if result:
                return result

    return None
```

### 2. DFS with Backtracking
```python
def dfs_backtrack(node, path, visited):
    """
    Explore all paths.
    Key: Remove from visited after exploring.
    """
    if is_goal(node):
        print(path)
        return

    visited.add(node)

    for neighbor in get_neighbors(node):
        if neighbor not in visited:
            dfs_backtrack(neighbor, path + [neighbor], visited)

    visited.remove(node)  # BACKTRACK!
```

### 3. Grid DFS
```python
def dfs_grid(grid, row, col, visited):
    """DFS on 2D grid."""
    m, n = len(grid), len(grid[0])

    if (row < 0 or row >= m or col < 0 or col >= n or
        (row, col) in visited or grid[row][col] == 0):
        return

    visited.add((row, col))

    # Explore 4 directions
    dfs_grid(grid, row + 1, col, visited)  # Down
    dfs_grid(grid, row - 1, col, visited)  # Up
    dfs_grid(grid, row, col + 1, visited)  # Right
    dfs_grid(grid, row, col - 1, visited)  # Left
```

## LeetCode 75 Problems

| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 200 | Number of Islands | Medium | Grid DFS |
| 133 | Clone Graph | Medium | Graph DFS |
| 207 | Course Schedule | Medium | Cycle Detection (3-color) |
| 210 | Course Schedule II | Medium | Topological Sort (DFS) |
| 547 | Number of Provinces | Medium | Connected Components |
| 79 | Word Search | Medium | Backtracking DFS |

## DFS Traversal Orders

### Pre-order (Root → Left → Right)
```python
def preorder(root):
    if not root:
        return
    print(root.val)      # Visit root FIRST
    preorder(root.left)
    preorder(root.right)
```

### In-order (Left → Root → Right)
```python
def inorder(root):
    if not root:
        return
    inorder(root.left)
    print(root.val)      # Visit root MIDDLE
    inorder(root.right)
```

### Post-order (Left → Right → Root)
```python
def postorder(root):
    if not root:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val)      # Visit root LAST
```

## Key Differences: DFS vs BFS

| Aspect | DFS | BFS |
|--------|-----|-----|
| Data Structure | Stack / Recursion | Queue |
| Use Case | All paths, cycles | Shortest path |
| Space | O(height) | O(width) |
| Guarantees | Complete exploration | Minimum distance |
| Backtracking | Natural | Difficult |

## Interview Tips

**If asked**: "When would you use DFS over BFS?"
> "DFS when I need to explore all paths, detect cycles, or use backtracking. BFS when I need the shortest path or level-order processing."

**Common mistakes**:
1. Forgetting base case in recursion
2. Not backtracking in path-finding problems
3. Modifying visited set incorrectly
4. Stack overflow for very deep graphs

**Pro tips**:
- For cycle detection, use 3-color method
- For counting components, iterate through all nodes
- For backtracking, add AND remove from visited

## Complexity Analysis

**Why O(V + E)?**
- Visit each vertex once: O(V)
- Check each edge once: O(E)
- Total: O(V + E)

**Space breakdown**:
- Recursion stack: O(V) in worst case (linear graph)
- Visited set: O(V)
- Total: O(V)

**Recursion depth**:
- Worst case: O(V) for linear graph
- Average: O(log V) for balanced tree
- Use iterative DFS if depth > 1000
