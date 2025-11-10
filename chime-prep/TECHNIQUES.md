# Chime Interview Prep - Algorithm Techniques & Patterns

> **Purpose**: Practical reference guide for coding interview algorithms with clear examples and real-world use cases

---

## Table of Contents

1. [Graph Traversal Algorithms](#graph-traversal-algorithms)
   - [BFS (Breadth-First Search)](#bfs-breadth-first-search)
   - [DFS (Depth-First Search)](#dfs-depth-first-search)
   - [Topological Sort](#topological-sort)
2. [Search Algorithms](#search-algorithms)
   - [Binary Search](#binary-search)
3. [Core Data Structures](#core-data-structures)
   - [HashMap & HashSet](#hashmap-hashset)
   - [Stack](#stack)
   - [Queue](#queue)
   - [Linked List](#linked-list)
4. [Bit Manipulation](#bit-manipulation)
   - [XOR Operations](#xor-operations)
   - [Bit Encoding & State Compression](#bit-encoding-state-compression)
5. [Mathematical Techniques](#mathematical-techniques)
6. [Array & String Patterns](#array-string-patterns)
7. [Common Problem Patterns](#common-problem-patterns)
8. [Quick Reference & Interview Tips](#quick-reference-interview-tips)

---

## Graph Traversal Algorithms

### BFS (Breadth-First Search)

**Core Concept**: Explore nodes level-by-level, radiating outward from source(s) like ripples in water

**When to Use BFS**:
- ✅ Finding **shortest path** in unweighted graphs
- ✅ **Level-order traversal** (process all nodes at distance k before distance k+1)
- ✅ **Multi-source spreading** (e.g., rotting oranges infecting neighbors simultaneously)
- ✅ Finding **minimum steps/time** to reach a goal state

**Complexity**: Time O(V + E), Space O(V) where V = vertices, E = edges

**Standard BFS Template**:
```python
from collections import deque

def bfs_standard(start_node, graph):
    """
    Standard BFS to explore all reachable nodes from start_node.

    Args:
        start_node: Starting vertex
        graph: Adjacency list representation {node: [neighbor1, neighbor2, ...]}

    Returns:
        visited: Set of all reachable nodes
    """
    queue = deque([start_node])  # Initialize queue with starting point
    visited = {start_node}       # Track visited nodes to avoid cycles

    while queue:
        current_node = queue.popleft()  # Process nodes in FIFO order

        # Process current_node (print, count, modify, etc.)
        print(f"Visiting: {current_node}")

        # Explore all unvisited neighbors
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)      # Mark as visited BEFORE adding to queue
                queue.append(neighbor)     # Add to queue for later processing

    return visited
```

**Level-Order BFS** (when you need to track distance/time):
```python
def bfs_level_order(start_node, graph):
    """
    BFS that processes nodes level-by-level.
    Useful when you need to track:
    - Distance from source
    - Time elapsed (each level = 1 time unit)
    - Shortest path length

    Returns:
        levels: List of lists, where levels[i] contains all nodes at distance i
    """
    queue = deque([start_node])
    visited = {start_node}
    levels = [[start_node]]  # Level 0 = starting node

    while queue:
        level_size = len(queue)  # KEY: Number of nodes at current level
        current_level = []

        # Process all nodes at current level before moving to next
        for _ in range(level_size):
            current_node = queue.popleft()

            for neighbor in graph.get(current_node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    current_level.append(neighbor)

        if current_level:
            levels.append(current_level)

    return levels
```

**Multi-Source BFS** (simultaneous spreading from multiple sources):
```python
def multi_source_bfs(source_nodes, graph):
    """
    BFS starting from MULTIPLE sources simultaneously.

    Real-world analogy: Multiple fires spreading at the same time

    Use cases:
    - Rotting oranges (LC 994): All rotten oranges spread rot simultaneously
    - Flood fill from multiple sources
    - Finding distance to nearest source from any node

    Returns:
        time_elapsed: Number of steps until all reachable nodes are visited
    """
    queue = deque(source_nodes)  # Start with ALL sources in queue
    visited = set(source_nodes)  # All sources already "visited"
    time_elapsed = 0

    while queue:
        level_size = len(queue)

        # Process one "wave" of spreading
        for _ in range(level_size):
            current_node = queue.popleft()

            for neighbor in graph.get(current_node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        time_elapsed += 1  # After processing entire level, time advances by 1

    return time_elapsed - 1  # Subtract 1 because last level didn't spread further
```

**Grid BFS** (2D arrays - very common in interviews):
```python
def bfs_grid(grid, start_row, start_col):
    """
    BFS on 2D grid (matrix).

    Common use cases:
    - Minesweeper (LC 529): Reveal adjacent cells
    - Island problems: Count connected land cells
    - Shortest path in maze

    Coordinates: (row, col) where row=vertical, col=horizontal
    """
    rows, cols = len(grid), len(grid[0])

    # 4-directional movement: right, down, left, up
    # Each tuple is (row_delta, col_delta)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    queue = deque([(start_row, start_col)])
    visited = {(start_row, start_col)}

    while queue:
        row, col = queue.popleft()

        # Process current cell
        print(f"Visiting cell: ({row}, {col})")

        # Explore 4 adjacent cells
        for delta_row, delta_col in directions:
            new_row = row + delta_row
            new_col = col + delta_col

            # Check if new position is valid and unvisited
            if (0 <= new_row < rows and
                0 <= new_col < cols and
                (new_row, new_col) not in visited and
                grid[new_row][new_col] != 'X'):  # Not a wall/obstacle

                visited.add((new_row, new_col))
                queue.append((new_row, new_col))

    return visited
```

**Chime Problems Using BFS**:
- **LC 994 - Rotting Oranges**: Multi-source BFS for time simulation ⏱️
- **LC 529 - Minesweeper**: Grid BFS to reveal adjacent cells 💣

**Key Insights**:
- 🔑 **Queue = FIFO** guarantees shortest path in unweighted graphs
- 🔑 Always mark as visited **BEFORE** adding to queue (prevents duplicates)
- 🔑 Level-by-level processing tracks distance/time automatically
- 🔑 Multi-source BFS = initialize queue with all sources at once

---

### DFS (Depth-First Search)

**Core Concept**: Explore one path as deeply as possible before backtracking (like exploring a maze by always taking the first unexplored passage)

**When to Use DFS**:
- ✅ **Exploring all paths/combinations** (backtracking)
- ✅ **Detecting cycles** in graphs
- ✅ **Topological sort** (ordering with dependencies)
- ✅ **Connected components** (finding islands)
- ✅ When you need to **visit all nodes** but order doesn't matter

**Complexity**: Time O(V + E), Space O(V) for recursion stack

**Recursive DFS Template** (cleaner, more intuitive):
```python
def dfs_recursive(current_node, graph, visited):
    """
    Recursive DFS - most common in interviews.

    Pros:
    - Cleaner code
    - Easier to implement backtracking
    - More intuitive for tree problems

    Cons:
    - Stack overflow risk for very deep graphs
    - Harder to debug
    """
    visited.add(current_node)  # Mark as visited when first encountered

    # Process current node (print, count, modify state, etc.)
    print(f"Visiting: {current_node}")

    # Recursively explore all unvisited neighbors
    for neighbor in graph.get(current_node, []):
        if neighbor not in visited:
            dfs_recursive(neighbor, graph, visited)

    # Optional: Backtracking logic here (executed after all children processed)
    # Example: result.append(current_node) for post-order traversal
```

**Iterative DFS Template** (for stack overflow concerns):

> **Stack Operations Used:**
> - `stack.append(item)` - Push to END of stack
> - `stack.pop()` - Pop from END of stack (LIFO: Last In, First Out)
> - Python list works perfectly as a stack since both operations are O(1)

```python
def dfs_iterative(start_node, graph):
    """
    Iterative DFS using explicit stack.

    Use when:
    - Graph might be very deep (risk of stack overflow)
    - You need more control over execution
    - Converting recursive to iterative for optimization

    Note: Visit order differs slightly from recursive DFS
    """
    stack = [start_node]  # Use list as stack (LIFO)
    visited = set()

    while stack:
        current_node = stack.pop()  # Pop from end (LIFO)

        # Skip if already visited
        if current_node in visited:
            continue

        # Mark as visited when processing (not when adding to stack)
        visited.add(current_node)

        # Process current node
        print(f"Visiting: {current_node}")

        # Add unvisited neighbors to stack (in reverse to maintain left-to-right order)
        for neighbor in reversed(graph.get(current_node, [])):
            if neighbor not in visited:
                stack.append(neighbor)

    return visited
```

**DFS for Cycle Detection** (3-color method):
```python
def has_cycle_dfs(graph, num_nodes):
    """
    Detect cycles in directed graph using 3-color DFS.

    Colors meaning:
    - WHITE (0): Not visited yet
    - GRAY (1): Currently visiting (in recursion stack)
    - BLACK (2): Fully processed (all descendants visited)

    Cycle exists if we encounter a GRAY node (back edge)
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * num_nodes

    def dfs(node):
        if color[node] == GRAY:   # Back edge detected = cycle!
            return True

        if color[node] == BLACK:  # Already fully processed
            return False

        color[node] = GRAY  # Mark as currently visiting

        # Explore all neighbors
        for neighbor in graph.get(node, []):
            if dfs(neighbor):  # If any neighbor has cycle, propagate up
                return True

        color[node] = BLACK  # Mark as fully processed
        return False

    # Check all components (graph might be disconnected)
    for node in range(num_nodes):
        if color[node] == WHITE:
            if dfs(node):
                return True

    return False
```

**Grid DFS** (2D arrays):
```python
def dfs_grid(grid, row, col, visited):
    """
    DFS on 2D grid - recursive version.

    Common use cases:
    - Minesweeper: Recursively reveal empty cells
    - Flood fill: Paint connected regions
    - Island counting: Explore entire island
    """
    rows, cols = len(grid), len(grid[0])

    # Base cases: out of bounds, already visited, or obstacle
    if (row < 0 or row >= rows or
        col < 0 or col >= cols or
        (row, col) in visited or
        grid[row][col] == 'X'):
        return

    visited.add((row, col))

    # Process current cell
    print(f"Visiting: ({row}, {col})")

    # Recursively explore 4 directions
    dfs_grid(grid, row + 1, col, visited)  # Down
    dfs_grid(grid, row - 1, col, visited)  # Up
    dfs_grid(grid, row, col + 1, visited)  # Right
    dfs_grid(grid, row, col - 1, visited)  # Left
```

**Chime Problems Using DFS**:
- **LC 210 - Course Schedule II**: DFS for topological sort & cycle detection 📚
- **LC 529 - Minesweeper**: Grid DFS to reveal cells 💣

**Key Insights**:
- 🔑 **Stack (LIFO)** = explores deeply before backtracking
- 🔑 Use **3 colors** for cycle detection (WHITE/GRAY/BLACK)
- 🔑 **Recursive** is cleaner, **iterative** prevents stack overflow
- 🔑 Great for exploring all possibilities (backtracking problems)

**BFS vs DFS Quick Decision**:
```
Need shortest path?           → BFS
Need to explore all paths?    → DFS
Level-by-level processing?    → BFS
Detect cycles?                 → DFS (3-color)
Memory constrained?            → DFS (usually less space)
```

---

### Topological Sort

**Core Concept**: Order nodes in a DAG (Directed Acyclic Graph) so that for every edge u→v, u comes before v in the ordering

**Real-World Analogy**:
- Scheduling courses with prerequisites
- Build systems (compile A before B if B depends on A)
- Task scheduling with dependencies

**When to Use**:
- ✅ **Ordering with dependencies** (prerequisites, build order)
- ✅ **Detecting cycles** in directed graphs (if cycle exists, no valid ordering)
- ✅ **Finding valid execution order** for tasks

**Two Main Approaches**:

#### Approach 1: DFS-Based Topological Sort

**Complexity**: Time O(V + E), Space O(V)

**How it Works**:
1. Perform DFS on all unvisited nodes
2. After processing all descendants, add node to result
3. Reverse result for correct order (post-order → reverse = topological order)
4. Use 3-color to detect cycles during DFS

```python
def topological_sort_dfs(graph, num_nodes):
    """
    DFS-based topological sort with cycle detection.

    Returns:
        List of nodes in topological order, or empty list if cycle exists

    How it works:
    - Visit nodes in DFS order
    - Add to result only AFTER visiting all descendants (post-order)
    - Reverse to get correct topological order
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * num_nodes
    result = []
    has_cycle = False

    def dfs(node):
        nonlocal has_cycle

        if color[node] == GRAY:  # Back edge = cycle detected!
            has_cycle = True
            return

        if color[node] == BLACK:  # Already fully processed
            return

        color[node] = GRAY  # Mark as visiting (in current path)

        # Visit all neighbors first
        for neighbor in graph.get(node, []):
            dfs(neighbor)
            if has_cycle:  # Early termination if cycle found
                return

        color[node] = BLACK  # Mark as fully processed
        result.append(node)  # Add to result AFTER all descendants processed

    # Process all nodes (graph might be disconnected)
    for node in range(num_nodes):
        if color[node] == WHITE:
            dfs(node)
            if has_cycle:
                return []  # Cycle detected, no valid topological order

    return result[::-1]  # Reverse for correct order
```

#### Approach 2: Kahn's Algorithm (BFS-Based)

**Complexity**: Time O(V + E), Space O(V)

**How it Works**:
1. Calculate in-degree (number of incoming edges) for each node
2. Start with nodes having in-degree 0 (no dependencies)
3. Process nodes in BFS order, decrementing neighbor in-degrees
4. If all nodes processed, valid topological order; else cycle exists

```python
from collections import deque

def topological_sort_kahn(graph, num_nodes):
    """
    Kahn's algorithm (BFS-based) for topological sort.

    Returns:
        List of nodes in topological order, or empty list if cycle exists

    Intuition:
    - Nodes with in-degree 0 have no dependencies → can be processed first
    - After processing a node, "remove" its edges (decrement neighbor in-degrees)
    - If we process all nodes → no cycle; otherwise → cycle exists
    """
    # Step 1: Calculate in-degree for each node
    in_degree = [0] * num_nodes
    for node in range(num_nodes):
        for neighbor in graph.get(node, []):
            in_degree[neighbor] += 1  # neighbor has one more incoming edge

    # Step 2: Initialize queue with nodes having in-degree 0
    # These nodes have no prerequisites → can be done immediately
    queue = deque([i for i in range(num_nodes) if in_degree[i] == 0])
    result = []

    # Step 3: Process nodes in BFS order
    while queue:
        current_node = queue.popleft()
        result.append(current_node)  # Add to topological order

        # "Remove" edges from current_node to neighbors
        for neighbor in graph.get(current_node, []):
            in_degree[neighbor] -= 1  # One less dependency for neighbor

            if in_degree[neighbor] == 0:  # Neighbor now has no dependencies
                queue.append(neighbor)   # Can be processed next

    # Step 4: Check if all nodes were processed
    # If len(result) < num_nodes → some nodes weren't processed → cycle exists
    return result if len(result) == num_nodes else []
```

**Which Approach to Use?**

| Criterion | DFS Approach | Kahn's Algorithm |
|-----------|-------------|------------------|
| **Simplicity** | More complex (3-color) | Easier to understand |
| **Intuition** | Post-order traversal | Remove dependencies step-by-step |
| **Cycle Detection** | Natural (via colors) | By checking result length |
| **Interview Preference** | Often expected | Also valid, sometimes clearer |

**Chime Problems Using Topological Sort**:
- **LC 210 - Course Schedule II**: Both approaches work! 📚

**Key Insights**:
- 🔑 **DFS**: Add to result after processing all descendants, then reverse
- 🔑 **Kahn's**: Start with in-degree 0 nodes, "remove edges" as you go
- 🔑 **Cycle detection**: DFS uses 3-color, Kahn's checks if all nodes processed
- 🔑 If cycle exists, no valid topological order possible

---

## Search Algorithms

### Binary Search

**Core Concept**: Efficiently search sorted data by repeatedly halving the search space

**When to Use Binary Search**:
- ✅ Array is **sorted** (or rotated sorted)
- ✅ Finding **boundaries** (first/last occurrence of target)
- ✅ "Find minimum/maximum that satisfies a condition"
- ✅ **Search in answer space** (not just arrays!)

**Complexity**: Time O(log n), Space O(1)

**Classic Binary Search** (find exact target):
```python
def binary_search_classic(arr, target):
    """
    Standard binary search to find target in sorted array.

    Returns:
        Index of target, or -1 if not found

    Key invariant: If target exists, it's in arr[left..right]
    """
    left, right = 0, len(arr) - 1

    while left <= right:  # <= because we might have single element [left, right]
        # Avoid overflow: use left + (right - left) // 2 instead of (left + right) // 2
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid  # Found target
        elif arr[mid] < target:
            left = mid + 1  # Target must be in right half
        else:
            right = mid - 1  # Target must be in left half

    return -1  # Target not found
```

**Finding First Occurrence** (leftmost position):
```python
def find_first_occurrence(arr, target):
    """
    Find the FIRST (leftmost) occurrence of target.

    Example: arr = [1, 2, 2, 2, 3], target = 2 → returns 1

    Strategy: When target found, continue searching LEFT
    """
    left, right = 0, len(arr) - 1
    result = -1  # Track best answer found so far

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            result = mid      # Potential answer
            right = mid - 1   # But keep searching LEFT for earlier occurrence
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result
```

**Finding Last Occurrence** (rightmost position):
```python
def find_last_occurrence(arr, target):
    """
    Find the LAST (rightmost) occurrence of target.

    Example: arr = [1, 2, 2, 2, 3], target = 2 → returns 3

    Strategy: When target found, continue searching RIGHT
    """
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            result = mid      # Potential answer
            left = mid + 1    # But keep searching RIGHT for later occurrence
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result
```

**Binary Search on Answer Space** (custom condition):
```python
def binary_search_on_answer(arr, is_valid_answer):
    """
    Binary search when you're searching for an answer, not an element.

    Common pattern: "Find minimum/maximum value that satisfies condition"

    Examples:
    - Find minimum speed to finish tasks in time
    - Find minimum capacity to ship packages within days
    - LC 1060: Find k-th missing positive number

    Args:
        arr: Input array (may or may not be directly searchable)
        is_valid_answer: Function that returns True if mid is valid answer

    Returns:
        The minimum valid answer (or similar based on problem)
    """
    left, right = 0, len(arr) - 1  # Or define custom search space

    while left < right:  # Note: < not <=, because we converge to single answer
        mid = left + (right - left) // 2

        if is_valid_answer(mid, arr):
            right = mid  # mid might be answer, keep it in search space
        else:
            left = mid + 1  # mid is NOT valid, search right half

    return left  # left == right at this point
```

**Binary Search Template for LC 1060** (Missing Element):
```python
def missing_element_binary_search(nums, k):
    """
    LC 1060: Find k-th missing positive number in sorted array.

    Example: nums = [4,7,9,10], k = 1 → missing numbers are [5,6,8], answer is 5

    Strategy: Binary search to find position where k-th missing occurs
    """
    def count_missing_up_to_index(idx):
        """Count how many numbers are missing from nums[0] to nums[idx]"""
        # Expected value at idx (if no gaps): nums[0] + idx
        # Actual value: nums[idx]
        # Missing count: (nums[idx] - nums[0]) - idx
        return nums[idx] - nums[0] - idx

    left, right = 0, len(nums) - 1

    # Find rightmost index where missing count < k
    while left < right:
        mid = left + (right - left + 1) // 2  # Bias towards right

        if count_missing_up_to_index(mid) < k:
            left = mid  # Need to go further right
        else:
            right = mid - 1  # k-th missing is before mid

    # k-th missing number = nums[left] + (k - count_missing_up_to_index(left))
    return nums[left] + k - count_missing_up_to_index(left)
```

**Chime Problems Using Binary Search**:
- **LC 1060 - Missing Element**: Binary search with custom condition 🔍

**Key Insights**:
- 🔑 Use `left + (right - left) // 2` to prevent integer overflow
- 🔑 For boundaries: continue searching after finding target
- 🔑 Can binary search on **answer space**, not just array indices
- 🔑 Invariant: answer must be in current search space [left, right]

**Common Pitfalls**:
```python
# ❌ WRONG: Integer overflow in other languages
mid = (left + right) // 2

# ✅ CORRECT: Safe from overflow
mid = left + (right - left) // 2

# ❌ WRONG: Infinite loop when left = right - 1
mid = left + (right - left) // 2
if condition:
    left = mid  # Can cause infinite loop!

# ✅ CORRECT: Bias mid calculation or use left = mid + 1
mid = left + (right - left + 1) // 2  # Bias towards right
```

---

## Core Data Structures

---

## 📋 Data Structure Operations Quick Reference

### Stack Operations

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `stack = []` | Initialize empty stack | O(1) | `[]` |
| **Push** | `stack.append(x)` | Add element to top | O(1) | `[1,2,3]` → append(4) → `[1,2,3,4]` |
| **Pop** | `x = stack.pop()` | Remove and return top element | O(1) | `[1,2,3,4]` → pop() → `[1,2,3]`, returns 4 |
| **Peek/Top** | `x = stack[-1]` | View top without removing | O(1) | `[1,2,3]` → top is 3 |
| **Is Empty** | `len(stack) == 0` | Check if stack is empty | O(1) | `[]` → True |
| **Size** | `len(stack)` | Get number of elements | O(1) | `[1,2,3]` → 3 |

**Key Points:**
- ✅ Use Python `list` for stack (NOT `deque`)
- ✅ LIFO (Last In, First Out)
- ✅ All operations are O(1)

---

### Queue Operations (using `collections.deque`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `queue = deque()` | Initialize empty queue | O(1) | `deque([])` |
| **Enqueue** | `queue.append(x)` | Add to back (right end) | O(1) | `deque([1,2])` → append(3) → `deque([1,2,3])` |
| **Dequeue** | `x = queue.popleft()` | Remove from front (left end) | O(1) | `deque([1,2,3])` → popleft() → `deque([2,3])`, returns 1 |
| **Peek Front** | `x = queue[0]` | View front without removing | O(1) | `deque([1,2,3])` → front is 1 |
| **Peek Back** | `x = queue[-1]` | View back without removing | O(1) | `deque([1,2,3])` → back is 3 |
| **Is Empty** | `len(queue) == 0` | Check if queue is empty | O(1) | `deque([])` → True |
| **Size** | `len(queue)` | Get number of elements | O(1) | `deque([1,2,3])` → 3 |
| **Append Left** | `queue.appendleft(x)` | Add to front (for deque) | O(1) | `deque([2,3])` → appendleft(1) → `deque([1,2,3])` |
| **Pop Right** | `x = queue.pop()` | Remove from back (for deque) | O(1) | `deque([1,2,3])` → pop() → `deque([1,2])`, returns 3 |

**Key Points:**
- ✅ **ALWAYS use `deque`**, NEVER use `list` (list.pop(0) is O(n)!)
- ✅ FIFO (First In, First Out)
- ✅ Can use as double-ended queue (deque)

---

### HashMap Operations (using `dict`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `map = {}` or `map = dict()` | Initialize empty dictionary | O(1) | `{}` |
| **Insert/Update** | `map[key] = value` | Add or update key-value pair | O(1) avg | `{'a': 1}` → `map['b'] = 2` → `{'a': 1, 'b': 2}` |
| **Get** | `value = map[key]` | Get value (KeyError if missing) | O(1) avg | `map['a']` → 1 |
| **Get Safe** | `value = map.get(key, default)` | Get value or default if missing | O(1) avg | `map.get('z', 0)` → 0 |
| **Delete** | `del map[key]` | Remove key-value pair | O(1) avg | `del map['a']` removes 'a' |
| **Pop** | `value = map.pop(key, default)` | Remove and return value | O(1) avg | `map.pop('a', 0)` |
| **Contains** | `key in map` | Check if key exists | O(1) avg | `'a' in map` → True/False |
| **Keys** | `map.keys()` | Get all keys | O(1) | `map.keys()` → dict_keys(['a', 'b']) |
| **Values** | `map.values()` | Get all values | O(1) | `map.values()` → dict_values([1, 2]) |
| **Items** | `map.items()` | Get key-value pairs | O(1) | `map.items()` → dict_items([('a', 1), ('b', 2)]) |
| **Size** | `len(map)` | Get number of key-value pairs | O(1) | `len(map)` → 2 |

**Key Points:**
- ✅ Average O(1) for get/set/delete, worst case O(n)
- ✅ Use `.get(key, default)` to avoid KeyError
- ✅ Ordered since Python 3.7+ (insertion order preserved)

---

### HashSet Operations (using `set`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `s = set()` or `s = {1, 2, 3}` | Initialize set | O(1) | `set()` or `{1, 2, 3}` |
| **Add** | `s.add(x)` | Add element | O(1) avg | `{1, 2}` → add(3) → `{1, 2, 3}` |
| **Remove** | `s.remove(x)` | Remove element (KeyError if missing) | O(1) avg | `{1, 2, 3}` → remove(2) → `{1, 3}` |
| **Discard** | `s.discard(x)` | Remove element (no error if missing) | O(1) avg | `{1, 3}` → discard(5) → `{1, 3}` |
| **Pop** | `x = s.pop()` | Remove and return arbitrary element | O(1) avg | `{1, 2, 3}` → pop() → might return any element |
| **Contains** | `x in s` | Check if element exists | O(1) avg | `2 in {1, 2, 3}` → True |
| **Union** | `s1 \| s2` or `s1.union(s2)` | Combine sets | O(len(s1) + len(s2)) | `{1, 2} \| {2, 3}` → `{1, 2, 3}` |
| **Intersection** | `s1 & s2` or `s1.intersection(s2)` | Common elements | O(min(len(s1), len(s2))) | `{1, 2} & {2, 3}` → `{2}` |
| **Difference** | `s1 - s2` or `s1.difference(s2)` | Elements in s1 but not s2 | O(len(s1)) | `{1, 2, 3} - {2, 3}` → `{1}` |
| **Size** | `len(s)` | Get number of elements | O(1) | `len({1, 2, 3})` → 3 |
| **Clear** | `s.clear()` | Remove all elements | O(n) | `{1, 2, 3}` → clear() → `set()` |

**Key Points:**
- ✅ No duplicates allowed
- ✅ Unordered (iteration order not guaranteed)
- ✅ Use for membership testing and duplicate removal

---

### Counter Operations (from `collections`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `c = Counter(iterable)` | Count occurrences | O(n) | `Counter(['a', 'b', 'a'])` → `{'a': 2, 'b': 1}` |
| **Get Count** | `count = c[key]` | Get count (returns 0 if missing) | O(1) | `c['a']` → 2 |
| **Increment** | `c[key] += 1` | Increase count | O(1) | `c['a'] += 1` → `{'a': 3, 'b': 1}` |
| **Update** | `c.update(iterable)` | Add counts from iterable | O(n) | `c.update(['a', 'c'])` → `{'a': 3, 'b': 1, 'c': 1}` |
| **Most Common** | `c.most_common(n)` | Get n most frequent elements | O(n log k) | `c.most_common(2)` → `[('a', 3), ('b', 1)]` |
| **Elements** | `c.elements()` | Iterate over elements (count times) | O(n) | `list(c.elements())` → `['a', 'a', 'a', 'b', 'c']` |
| **Total** | `sum(c.values())` | Total count of all elements | O(n) | `sum(c.values())` → 5 |
| **Subtract** | `c.subtract(iterable)` | Subtract counts | O(n) | `c.subtract(['a'])` → `{'a': 2, 'b': 1, 'c': 1}` |

**Key Points:**
- ✅ Perfect for frequency counting
- ✅ Returns 0 for missing keys (not KeyError)
- ✅ Subclass of dict with counting features

---

### DefaultDict Operations (from `collections`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `d = defaultdict(type)` | Create with default factory | O(1) | `defaultdict(int)` or `defaultdict(list)` |
| **Access** | `value = d[key]` | Get value (creates default if missing) | O(1) | `d['new']` → 0 (for int) or [] (for list) |
| **Set** | `d[key] = value` | Set value | O(1) | `d['a'] = 5` |
| **Append** | `d[key].append(x)` | Append to list (for defaultdict(list)) | O(1) | `d['group'].append(1)` → `{'group': [1]}` |
| **Increment** | `d[key] += 1` | Increment count (for defaultdict(int)) | O(1) | `d['count'] += 1` → `{'count': 1}` |

**Common Default Factories:**
```python
defaultdict(int)        # Default: 0
defaultdict(list)       # Default: []
defaultdict(set)        # Default: set()
defaultdict(lambda: []) # Custom default
```

**Key Points:**
- ✅ No KeyError - automatically creates default values
- ✅ Perfect for grouping (defaultdict(list)) and counting (defaultdict(int))

---

### Linked List Operations

#### Singly Linked List

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create Node** | `node = ListNode(val)` | Create new node | O(1) | `ListNode(5)` → val=5, next=None |
| **Insert Head** | `new_node.next = head; head = new_node` | Add at beginning | O(1) | Insert 0 before [1,2,3] → [0,1,2,3] |
| **Insert Tail** | `tail.next = new_node; tail = new_node` | Add at end | O(1)* | Append 4 to [1,2,3] → [1,2,3,4] |
| **Delete Node** | `prev.next = node.next` | Remove node | O(1)* | Remove 2 from [1,2,3] → [1,3] |
| **Search** | `while node and node.val != x` | Find node with value | O(n) | Find 2 in [1,2,3] |
| **Traverse** | `while node: node = node.next` | Visit all nodes | O(n) | Print all values |

*Requires pointer to position

#### Doubly Linked List

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create Node** | `node = DLLNode(val)` | Create new node | O(1) | `DLLNode(5)` → val=5, prev=None, next=None |
| **Insert After** | Connect 4 pointers | Add node after current | O(1) | Insert B after A: A ⇄ B ⇄ C |
| **Delete Node** | `prev.next = next; next.prev = prev` | Remove node | O(1) | Remove B from A ⇄ B ⇄ C → A ⇄ C |
| **Move to End** | Remove then append | Move node to end | O(1) | Used in LRU cache |
| **Traverse Forward** | `while node: node = node.next` | Visit nodes forward | O(n) | A → B → C |
| **Traverse Backward** | `while node: node = node.prev` | Visit nodes backward | O(n) | C → B → A |

**Key Points:**
- ✅ Singly: Forward traversal only, less memory
- ✅ Doubly: Bidirectional traversal, O(1) deletion with node reference
- ✅ Use sentinel nodes (dummy head/tail) to simplify edge cases

---

### Graph Representations

#### Adjacency List (Most Common)

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create** | `graph = {}` or `defaultdict(list)` | Initialize graph | O(1) | `{}` |
| **Add Edge** | `graph[u].append(v)` | Add edge u → v | O(1) | `graph[1] = [2, 3]` |
| **Get Neighbors** | `neighbors = graph.get(node, [])` | Get all neighbors of node | O(1) | `graph.get(1, [])` → [2, 3] |
| **Has Edge** | `v in graph.get(u, [])` | Check if edge u → v exists | O(degree) | `2 in graph[1]` → True |
| **Iterate Neighbors** | `for neighbor in graph[node]` | Visit all neighbors | O(degree) | `for n in graph[1]: ...` |
| **Node Count** | `len(graph)` | Get number of nodes | O(1) | `len(graph)` → 3 |
| **Edge Count** | `sum(len(edges) for edges in graph.values())` | Count edges (directed) | O(V) | Total edges |

**Example Graph:**
```python
# Directed graph: 1 → 2, 1 → 3, 2 → 3
graph = {
    1: [2, 3],
    2: [3],
    3: []
}

# Undirected graph: 1 ⟷ 2, 1 ⟷ 3
graph = {
    1: [2, 3],
    2: [1],
    3: [1]
}
```

---

### Grid/Matrix Operations

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create** | `grid = [[0]*cols for _ in range(rows)]` | Initialize grid | O(rows×cols) | 3×3 grid of zeros |
| **Access Cell** | `value = grid[row][col]` | Get cell value | O(1) | `grid[0][1]` |
| **Update Cell** | `grid[row][col] = value` | Set cell value | O(1) | `grid[0][1] = 5` |
| **Get Dimensions** | `rows, cols = len(grid), len(grid[0])` | Get grid size | O(1) | rows=3, cols=3 |
| **In Bounds Check** | `0 <= r < rows and 0 <= c < cols` | Validate coordinates | O(1) | Check (2,2) is valid |
| **4-Neighbors** | Use directions [(0,1), (1,0), (0,-1), (-1,0)] | Get adjacent cells | O(1) | Right, Down, Left, Up |
| **8-Neighbors** | Use 8 direction vectors | Get all neighbors | O(1) | Includes diagonals |
| **Traverse All** | Nested loops over rows and cols | Visit every cell | O(rows×cols) | Process entire grid |

**Key Points:**
- ✅ Access: grid[row][col] where row=vertical, col=horizontal
- ✅ Always check bounds before accessing
- ✅ 4-directional: up/down/left/right
- ✅ 8-directional: includes diagonals

---

### Heap/Priority Queue Operations (using `heapq`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create Min Heap** | `heap = []` | Initialize empty heap | O(1) | `[]` |
| **Heapify** | `heapq.heapify(list)` | Convert list to heap | O(n) | `heapify([3,1,2])` → [1,2,3] internally |
| **Push** | `heapq.heappush(heap, item)` | Add element | O(log n) | `heappush(heap, 4)` |
| **Pop Min** | `item = heapq.heappop(heap)` | Remove minimum | O(log n) | `heappop(heap)` → returns smallest |
| **Peek Min** | `item = heap[0]` | View minimum without removing | O(1) | `heap[0]` → smallest element |
| **Push and Pop** | `item = heapq.heappushpop(heap, x)` | Push x, then pop minimum | O(log n) | More efficient than separate push/pop |
| **Replace** | `item = heapq.heapreplace(heap, x)` | Pop minimum, then push x | O(log n) | More efficient than separate pop/push |
| **N Largest** | `heapq.nlargest(n, iterable)` | Get n largest elements | O(n log k) | `nlargest(3, [1,5,2,8,3])` → [8,5,3] |
| **N Smallest** | `heapq.nsmallest(n, iterable)` | Get n smallest elements | O(n log k) | `nsmallest(2, [5,2,8])` → [2,5] |

**Max Heap (Negate Values):**
```python
# Python only has min heap, so negate for max heap
max_heap = []
heappush(max_heap, -value)  # Push negative
max_value = -heappop(max_heap)  # Pop and negate
```

**Key Points:**
- ✅ Python only provides min heap (use negation for max heap)
- ✅ Perfect for "top K" problems and priority queues
- ✅ Heap elements can be tuples: (priority, value)

---

### Bit Manipulation Operations

| Operation | Code | Description | Example |
|-----------|------|-------------|---------|
| **Check k-th bit** | `(n >> k) & 1` | Check if bit at position k is 1 | `(5 >> 0) & 1` → 1 (binary: 101) |
| **Set k-th bit** | `n \| (1 << k)` | Set bit at position k to 1 | `4 \| (1 << 1)` → 6 (100 → 110) |
| **Clear k-th bit** | `n & ~(1 << k)` | Set bit at position k to 0 | `6 & ~(1 << 1)` → 4 (110 → 100) |
| **Toggle k-th bit** | `n ^ (1 << k)` | Flip bit at position k | `4 ^ (1 << 2)` → 0 (100 → 000) |
| **XOR** | `a ^ b` | Exclusive OR | `5 ^ 3` → 6 (101 ^ 011 = 110) |
| **AND** | `a & b` | Bitwise AND | `5 & 3` → 1 (101 & 011 = 001) |
| **OR** | `a \| b` | Bitwise OR | `5 \| 3` → 7 (101 \| 011 = 111) |
| **NOT** | `~n` | Bitwise complement | `~5` → -6 (two's complement) |
| **Left shift** | `n << k` | Multiply by 2^k | `3 << 2` → 12 (3 × 4) |
| **Right shift** | `n >> k` | Divide by 2^k | `12 >> 2` → 3 (12 ÷ 4) |
| **Rightmost 1** | `n & -n` | Get rightmost set bit | `12 & -12` → 4 (1100 → 0100) |
| **Clear rightmost 1** | `n & (n - 1)` | Remove rightmost 1 | `12 & 11` → 8 (1100 → 1000) |
| **Is power of 2** | `n > 0 and (n & (n-1)) == 0` | Check if n is power of 2 | `8` → True, `10` → False |
| **Count 1 bits** | `bin(n).count('1')` | Count set bits | `bin(7).count('1')` → 3 |

**XOR Properties:**
```python
a ^ a = 0        # Same values cancel
a ^ 0 = a        # Zero is identity
a ^ b = b ^ a    # Commutative
(a ^ b) ^ c = a ^ (b ^ c)  # Associative
```

---

## 🎯 When to Use Each Data Structure

| Use Case | Best Data Structure | Why |
|----------|-------------------|-----|
| **Frequency counting** | Counter, HashMap | O(1) lookup, automatic counting |
| **Unique elements** | Set | O(1) membership, no duplicates |
| **LIFO order** | Stack (list) | Last in, first out |
| **FIFO order** | Queue (deque) | First in, first out |
| **Shortest path** | Queue (BFS) | Level-by-level exploration |
| **Explore all paths** | Stack (DFS) | Depth-first exploration |
| **Top K elements** | Heap | O(log n) insert/extract |
| **Range queries** | Prefix sum, Segment tree | Fast range calculations |
| **Grouping by key** | defaultdict(list) | Automatic list creation |
| **LRU Cache** | HashMap + Doubly Linked List | O(1) access and eviction |
| **Graph edges** | Adjacency list (dict of lists) | Space efficient, fast neighbor lookup |
| **Bidirectional navigation** | Doubly Linked List | O(1) backward/forward |
| **Missing/duplicate detection** | XOR, Set | O(1) space (XOR) or O(n) (Set) |

---

### HashMap & HashSet

**Core Concept**: Store key-value pairs (HashMap) or unique elements (HashSet) with O(1) average lookup/insert/delete

**When to Use**:
- ✅ **Counting frequencies** (character count, word count)
- ✅ **Detecting duplicates** or checking existence
- ✅ **Storing seen values** for O(1) lookup later
- ✅ **Grouping/categorizing** data by key
- ✅ **Two-sum** type problems (complement lookup)

**Complexity**:
- Time: O(1) average for get/set/delete, O(n) worst case
- Space: O(n) for n elements

**Frequency Counting** (most common use case):
```python
from collections import Counter

def frequency_analysis(items):
    """
    Count occurrences of each item.

    Use cases:
    - Character frequency in string
    - Bulls & Cows (LC 299): Count digit frequencies
    - Anagram detection
    """
    # Method 1: Using Counter (cleanest)
    freq = Counter(items)
    print(freq)  # Counter({'a': 3, 'b': 2, 'c': 1})

    # Method 2: Manual dictionary
    freq = {}
    for item in items:
        freq[item] = freq.get(item, 0) + 1  # Default to 0 if not exists

    # Method 3: Using defaultdict
    from collections import defaultdict
    freq = defaultdict(int)  # Defaults to 0 for missing keys
    for item in items:
        freq[item] += 1  # No need to check if key exists

    return freq

# Common operations after counting
freq = Counter(['a', 'b', 'a', 'c', 'a', 'b'])

# Get count (returns 0 if not found, not KeyError)
count_a = freq['a']  # 3
count_z = freq['z']  # 0

# Most common elements
top_3 = freq.most_common(3)  # [('a', 3), ('b', 2), ('c', 1)]

# Filter by frequency
rare_items = [item for item, count in freq.items() if count == 1]  # ['c']
```

**Duplicate Detection**:
```python
def has_duplicates(items):
    """
    Check if array has duplicates.

    Strategy: Use set to track seen items
    """
    seen = set()

    for item in items:
        if item in seen:
            return True  # Duplicate found
        seen.add(item)

    return False

# One-liner using set
def has_duplicates_oneliner(items):
    return len(items) != len(set(items))
```

**Grouping by Key**:
```python
from collections import defaultdict

def group_anagrams(words):
    """
    Group words that are anagrams of each other.

    Example: ["eat", "tea", "tan", "ate", "nat", "bat"]
    → [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    Strategy: Use sorted characters as key
    """
    groups = defaultdict(list)  # Default value is empty list

    for word in words:
        # Create key by sorting characters: "eat" → "aet"
        key = ''.join(sorted(word))
        groups[key].append(word)

    return list(groups.values())
```

**Two-Sum Pattern** (using HashMap for O(1) complement lookup):
```python
def two_sum(nums, target):
    """
    Find two numbers that add up to target.

    Strategy:
    - For each num, check if (target - num) exists in seen
    - Store num → index in HashMap for O(1) lookup

    Time: O(n), Space: O(n)
    """
    seen = {}  # Map: number → index

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]  # Found pair!

        seen[num] = i  # Store for future lookups

    return []  # No pair found
```

**Chime Problems Using HashMap**:
- **LC 299 - Bulls and Cows**: Frequency counting with two passes 🎯
- **Credit Card Processor**: HashMap for O(1) transaction lookups 💳

**Key Insights**:
- 🔑 `Counter` is your friend for frequency problems
- 🔑 `defaultdict` avoids key existence checks
- 🔑 Use `set` when you only care about existence, not counts
- 🔑 HashMap enables O(1) complement lookups (two-sum pattern)

**HashMap vs Array for Counting**:
```python
# When range is small and known (e.g., lowercase letters a-z)
# ✅ Use array: faster and less overhead
freq = [0] * 26  # For 'a' to 'z'
for char in s:
    freq[ord(char) - ord('a')] += 1

# When range is large or unknown
# ✅ Use HashMap: handles any values
freq = Counter(items)
```

---

### Stack

**Core Concept**: LIFO (Last In First Out) - like a stack of plates, only access the top

**When to Use Stack**:
- ✅ **Matching pairs** (parentheses, brackets, tags)
- ✅ **Undo operations** (browser back button)
- ✅ **DFS (iterative)** - stack replaces recursion
- ✅ **Monotonic stack** problems (next greater/smaller element)
- ✅ **Expression evaluation** (postfix, infix)

**Complexity**:
- Time: O(1) for push/pop/peek
- Space: O(n) for n elements

**Basic Stack Operations**:
```python
def stack_basics():
    """
    Python list works perfectly as stack.

    Operations:
    - push: append() - O(1)
    - pop: pop() - O(1)
    - peek: [-1] - O(1)
    - is_empty: len(stack) == 0 - O(1)
    """
    stack = []

    # Push elements
    stack.append(1)  # [1]
    stack.append(2)  # [1, 2]
    stack.append(3)  # [1, 2, 3]

    # Peek (look at top without removing)
    top = stack[-1]  # 3, stack still [1, 2, 3]

    # Pop elements (LIFO order)
    x = stack.pop()  # 3, stack now [1, 2]
    y = stack.pop()  # 2, stack now [1]

    # Check if empty
    is_empty = len(stack) == 0  # False

    return stack
```

**Matching Pairs** (parentheses/brackets):
```python
def is_valid_parentheses(s):
    """
    Check if string has valid matching parentheses.

    Example: "()" → True, "()[]{}" → True, "(]" → False

    Strategy:
    - Push opening brackets onto stack
    - For closing bracket, check if it matches top of stack
    """
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}

    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False  # Mismatch or no opening bracket

    return len(stack) == 0  # All brackets should be matched
```

**Two Stacks Pattern** (Browser History):
```python
class BrowserHistory:
    """
    LC 1472: Browser History using two stacks.

    Concept:
    - back_stack: Pages visited (current = top of back_stack)
    - forward_stack: Pages we went back from

    Operations:
    - visit: Push to back_stack, clear forward_stack
    - back: Move from back_stack to forward_stack
    - forward: Move from forward_stack to back_stack
    """
    def __init__(self, homepage):
        self.back_stack = [homepage]     # Current page = top
        self.forward_stack = []          # Can go forward to these

    def visit(self, url):
        """Visit new page - clears forward history"""
        self.back_stack.append(url)
        self.forward_stack.clear()  # Can't go forward after new visit

    def back(self, steps):
        """Go back 'steps' pages"""
        while steps > 0 and len(self.back_stack) > 1:
            page = self.back_stack.pop()
            self.forward_stack.append(page)
            steps -= 1

        return self.back_stack[-1]  # Current page

    def forward(self, steps):
        """Go forward 'steps' pages"""
        while steps > 0 and self.forward_stack:
            page = self.forward_stack.pop()
            self.back_stack.append(page)
            steps -= 1

        return self.back_stack[-1]  # Current page
```

**Monotonic Stack** (next greater element pattern):

> **Stack Operations Used:**
> - Maintains decreasing order by popping smaller elements
> - `stack.pop()` - Remove from END when we find a greater element
> - `stack.append(i)` - Add current index to END

```python
def next_greater_element(nums):
    """
    For each element, find next greater element to the right.

    Example: [2, 1, 2, 4, 3] → [4, 2, 4, -1, -1]

    Strategy: Maintain stack of indices in decreasing order
    - When current > stack top, we found next greater for stack top
    """
    n = len(nums)
    result = [-1] * n  # Default: no greater element
    stack = []  # Store indices

    for i in range(n):
        # Pop all smaller elements - current is their next greater
        while stack and nums[i] > nums[stack[-1]]:
            idx = stack.pop()
            result[idx] = nums[i]

        stack.append(i)  # Add current index

    return result
```

**Chime Problems Using Stack**:
- **LC 1472 - Browser History**: Two stacks for back/forward navigation 🌐

**Key Insights**:
- 🔑 Python **list** is perfect for stack (don't use deque)
- 🔑 Two stacks can simulate **undo/redo** or **back/forward**
- 🔑 Monotonic stack for **next greater/smaller** in O(n)
- 🔑 Stack replaces recursion in **iterative DFS**

---

### Queue

**Core Concept**: FIFO (First In First Out) - like a line at a store, first person in is first person out

**When to Use Queue**:
- ✅ **BFS** (level-order traversal)
- ✅ **Processing in order received** (task scheduling)
- ✅ **Sliding window** with FIFO removal
- ✅ **Multi-source spreading** problems

**Complexity**:
- Time: O(1) for enqueue/dequeue
- Space: O(n) for n elements

**Basic Queue Operations**:
```python
from collections import deque

def queue_basics():
    """
    Use collections.deque for queue (NOT list).

    Why deque?
    - O(1) for both append and popleft
    - list.pop(0) is O(n) - shifts all elements!

    Operations:
    - enqueue: append() - O(1)
    - dequeue: popleft() - O(1)
    - peek: [0] - O(1)
    - is_empty: len(queue) == 0 - O(1)
    """
    queue = deque()

    # Enqueue elements (add to right)
    queue.append(1)  # deque([1])
    queue.append(2)  # deque([1, 2])
    queue.append(3)  # deque([1, 2, 3])

    # Peek at front (without removing)
    front = queue[0]  # 1, queue still deque([1, 2, 3])

    # Dequeue elements (remove from left, FIFO order)
    x = queue.popleft()  # 1, queue now deque([2, 3])
    y = queue.popleft()  # 2, queue now deque([3])

    # Check if empty
    is_empty = len(queue) == 0  # False

    return queue
```

**Level-Order BFS** (most common use case):
```python
from collections import deque

def level_order_bfs(root, graph):
    """
    Process nodes level by level using queue.

    Use cases:
    - Binary tree level-order traversal
    - Shortest path in unweighted graph
    - Multi-source BFS (rotting oranges)

    Pattern: Process one level at a time
    """
    if not root:
        return []

    queue = deque([root])
    levels = []

    while queue:
        level_size = len(queue)  # Number of nodes at current level
        current_level = []

        # Process all nodes at current level
        for _ in range(level_size):
            node = queue.popleft()  # FIFO: process oldest first
            current_level.append(node)

            # Add children for next level
            for neighbor in graph.get(node, []):
                queue.append(neighbor)

        levels.append(current_level)

    return levels
```

**Sliding Window with Queue** (deque as double-ended queue):
```python
from collections import deque

def max_sliding_window(nums, k):
    """
    Find max in each sliding window of size k.

    Example: nums = [1,3,-1,-3,5,3,6,7], k = 3
    → [3,3,5,5,6,7]

    Strategy: Use deque to maintain indices of potential maximums
    """
    queue = deque()  # Store indices
    result = []

    for i in range(len(nums)):
        # Remove indices outside current window
        if queue and queue[0] <= i - k:
            queue.popleft()

        # Remove smaller elements (they can never be max)
        while queue and nums[queue[-1]] < nums[i]:
            queue.pop()  # Remove from right

        queue.append(i)

        # Window of size k starts at index k-1
        if i >= k - 1:
            result.append(nums[queue[0]])  # Front is maximum

    return result
```

**Chime Problems Using Queue**:
- **LC 994 - Rotting Oranges**: Multi-source BFS with queue 🍊
- **LC 529 - Minesweeper**: Grid BFS with queue 💣

**Key Insights**:
- 🔑 **Always use `deque`**, not list (list.pop(0) is O(n)!)
- 🔑 Queue guarantees **FIFO** = shortest path in BFS
- 🔑 Level-order pattern: process `len(queue)` items per level
- 🔑 Can use deque as **double-ended queue** (remove from both ends)

**Queue vs Stack**:
```python
# Stack (LIFO) - DFS, depth-first
stack = []
stack.append(item)
x = stack.pop()  # Last item added

# Queue (FIFO) - BFS, breadth-first
queue = deque()
queue.append(item)
x = queue.popleft()  # First item added
```

---

### Linked List

**Core Concept**: Chain of nodes connected by pointers, enabling O(1) insertion/deletion at known positions

**When to Use Linked List**:
- ✅ **Dynamic insertion/deletion** in middle of sequence
- ✅ **LRU Cache** (HashMap + Doubly Linked List)
- ✅ **Browser history** with O(1) bidirectional navigation
- ✅ When you need **both forward and backward traversal**

**Complexity**:
- Time: O(1) insert/delete at known position, O(n) search
- Space: O(n) for n nodes

**Singly Linked List** (basic version):
```python
class ListNode:
    """Node with value and pointer to next node"""
    def __init__(self, val=0):
        self.val = val
        self.next = None

def singly_linked_list_basics():
    """
    Operations:
    - Insert at head: O(1)
    - Insert at tail: O(1) if we keep tail pointer
    - Delete: O(1) if we have previous node
    - Search: O(n)
    """
    # Create nodes
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    # 1 → 2 → 3 → None

    # Insert at head
    new_head = ListNode(0)
    new_head.next = head
    # 0 → 1 → 2 → 3 → None

    # Traverse
    current = new_head
    while current:
        print(current.val)
        current = current.next
```

**Doubly Linked List** (bidirectional navigation):
```python
class DLLNode:
    """Node with value and pointers to both next and previous nodes"""
    def __init__(self, val=0):
        self.val = val
        self.prev = None  # Pointer to previous node
        self.next = None  # Pointer to next node

class DoublyLinkedList:
    """
    Doubly linked list with sentinel nodes for cleaner code.

    Structure: dummy_head ⇄ node1 ⇄ node2 ⇄ ... ⇄ dummy_tail

    Sentinel nodes:
    - Avoid null checks for head/tail
    - Simplify insert/delete at boundaries
    """
    def __init__(self):
        # Sentinel nodes: never store real data
        self.dummy_head = DLLNode()
        self.dummy_tail = DLLNode()
        self.dummy_head.next = self.dummy_tail
        self.dummy_tail.prev = self.dummy_head
        self.size = 0

    def append(self, val):
        """Add node at end: O(1)"""
        new_node = DLLNode(val)

        # Insert before dummy_tail
        last_node = self.dummy_tail.prev
        last_node.next = new_node
        new_node.prev = last_node
        new_node.next = self.dummy_tail
        self.dummy_tail.prev = new_node

        self.size += 1
        return new_node  # Return node for later reference

    def remove_node(self, node):
        """
        Remove specific node: O(1)

        Requires: node must be in the list
        """
        # Bypass node by connecting neighbors
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

        self.size -= 1

    def move_to_end(self, node):
        """Move node to end (useful for LRU): O(1)"""
        self.remove_node(node)
        self.append(node.val)
```

**Browser History with Doubly Linked List**:
```python
class BrowserHistoryDLL:
    """
    LC 1472: Browser History using doubly linked list.

    Advantages over two stacks:
    - O(1) for all operations (stacks can be O(steps))
    - More memory efficient
    - Natural bidirectional navigation

    Structure: homepage ⇄ page1 ⇄ page2 ⇄ ...
                           ^
                         current
    """
    def __init__(self, homepage):
        self.current = DLLNode(homepage)

    def visit(self, url):
        """Visit new page - clears forward history"""
        new_page = DLLNode(url)

        # Link new page after current
        new_page.prev = self.current
        self.current.next = new_page

        # Move to new page (this also "clears" forward by not linking)
        self.current = new_page

    def back(self, steps):
        """Go back 'steps' pages: O(steps)"""
        while steps > 0 and self.current.prev:
            self.current = self.current.prev
            steps -= 1

        return self.current.val

    def forward(self, steps):
        """Go forward 'steps' pages: O(steps)"""
        while steps > 0 and self.current.next:
            self.current = self.current.next
            steps -= 1

        return self.current.val
```

**Chime Problems Using Linked List**:
- **LC 1472 - Browser History**: Doubly linked list for O(1) navigation 🌐

**Key Insights**:
- 🔑 **Doubly linked list** = O(1) bidirectional navigation
- 🔑 **Sentinel nodes** simplify boundary cases (no null checks)
- 🔑 Great for **LRU Cache** (HashMap + DLL)
- 🔑 Careful with **edge cases**: single node, head, tail

**When to Use Linked List vs Array**:
```
Frequent middle insertion/deletion?  → Linked List
Random access needed?                → Array
LRU Cache?                           → HashMap + Doubly Linked List
Browser history?                     → Doubly Linked List OR Two Stacks
```

---

## Bit Manipulation

### XOR Operations

**Core Concept**: XOR (exclusive OR) outputs 1 only when bits differ

**XOR Properties** (the magic of XOR):
```
a ⊕ a = 0           (same values cancel out)
a ⊕ 0 = a           (zero is identity element)
a ⊕ b = b ⊕ a       (commutative)
(a ⊕ b) ⊕ c = a ⊕ (b ⊕ c)  (associative)
```

**XOR Truth Table**:
```
0 ⊕ 0 = 0
0 ⊕ 1 = 1
1 ⊕ 0 = 1
1 ⊕ 1 = 0  (both same → cancel out)
```

**When to Use XOR**:
- ✅ Finding **missing/duplicate numbers** without extra space
- ✅ Detecting **odd occurrences** (all pairs cancel)
- ✅ **Swapping** without temp variable
- ✅ **Parity checking** (even/odd number of 1s)

**Complexity**: Time O(1) per operation, Space O(1)

**Finding Single Number** (all others appear twice):
```python
def single_number(nums):
    """
    All numbers appear twice except one. Find the unique one.

    Example: [4, 1, 2, 1, 2] → 4

    Intuition:
    - 1 ⊕ 1 = 0 (pairs cancel)
    - 2 ⊕ 2 = 0 (pairs cancel)
    - 4 ⊕ 0 = 4 (unique remains)

    Time: O(n), Space: O(1)
    """
    result = 0
    for num in nums:
        result ^= num  # XOR all numbers

    return result  # All pairs cancel, only unique remains

    # One-liner using reduce
    from functools import reduce
    import operator
    return reduce(operator.xor, nums, 0)
```

**Finding Missing Number** (LC 268):
```python
def missing_number(nums):
    """
    Array contains [0, n] with one missing. Find the missing number.

    Example: [3, 0, 1] → 2 (missing from [0, 1, 2, 3])

    Strategy: XOR all indices and values
    - Indices: 0, 1, 2, 3 (n = 3, so 0 to n)
    - Values:  3, 0, 1
    - All pairs (0⊕0, 1⊕1, 3⊕3) cancel → 2 remains

    Time: O(n), Space: O(1)
    """
    n = len(nums)
    result = n  # Start with n (missing upper bound)

    for i in range(n):
        result ^= i ^ nums[i]  # XOR index and value

    return result

# Alternative: More explicit
def missing_number_v2(nums):
    """Same logic, more readable"""
    n = len(nums)

    # XOR all expected numbers (0 to n)
    expected = 0
    for i in range(n + 1):
        expected ^= i

    # XOR all actual numbers
    actual = 0
    for num in nums:
        actual ^= num

    # Missing number = expected ⊕ actual
    return expected ^ actual
```

**Swap Without Temp Variable**:
```python
def swap_xor(a, b):
    """
    Swap two numbers using XOR (no temp variable).

    How it works:
    Step 1: a = a ⊕ b  (now a holds a⊕b)
    Step 2: b = a ⊕ b = (a⊕b) ⊕ b = a ⊕ (b⊕b) = a ⊕ 0 = a
    Step 3: a = a ⊕ b = (a⊕b) ⊕ a = (a⊕a) ⊕ b = 0 ⊕ b = b

    Warning: a and b must be different memory locations!
    """
    print(f"Before: a={a}, b={b}")

    a = a ^ b  # a now holds XOR of both
    b = a ^ b  # b = (a⊕b) ⊕ b = original a
    a = a ^ b  # a = (a⊕b) ⊕ original_a = original b

    print(f"After: a={a}, b={b}")
    return a, b
```

**Chime Problems Using XOR**:
- **LC 268 - Missing Number**: XOR to find missing without overflow risk ⚡

**Key Insights**:
- 🔑 XOR is **self-inverse**: `(a ⊕ b) ⊕ b = a`
- 🔑 Perfect for finding **unique elements** (pairs cancel)
- 🔑 No **overflow** risk (unlike sum-based approaches)
- 🔑 Commutative and associative → order doesn't matter

**XOR vs Sum Approach** (for missing number):
```python
# Sum approach: Can overflow in other languages
def missing_sum(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2  # Can overflow!
    actual_sum = sum(nums)
    return expected_sum - actual_sum

# XOR approach: No overflow risk
def missing_xor(nums):
    n = len(nums)
    result = n
    for i in range(n):
        result ^= i ^ nums[i]
    return result
```

---

### Bit Encoding & State Compression

**Core Concept**: Use individual bits in an integer to store multiple boolean states simultaneously

**When to Use Bit Encoding**:
- ✅ **Saving space** (pack multiple booleans into one integer)
- ✅ **In-place updates** without extra array (Game of Life)
- ✅ **Encoding current and next state** together
- ✅ Representing **subsets** (each bit = element included/excluded)

**Bit Operations Cheat Sheet**:
```python
def bit_operations_reference(num, k):
    """
    Common bit manipulation operations.

    num: integer to manipulate
    k: bit position (0-indexed from right)
    """
    # Check if k-th bit is set (1 or 0)
    is_set = (num >> k) & 1
    # Example: num=5 (101), k=2 → (101 >> 2) & 1 = 1 & 1 = 1 (set)

    # Set k-th bit to 1
    set_bit = num | (1 << k)
    # Example: num=4 (100), k=1 → 100 | 010 = 110 = 6

    # Clear k-th bit to 0
    clear_bit = num & ~(1 << k)
    # Example: num=6 (110), k=1 → 110 & 101 = 100 = 4

    # Toggle k-th bit (flip 0↔1)
    toggle_bit = num ^ (1 << k)
    # Example: num=4 (100), k=2 → 100 ^ 100 = 000 = 0

    # Get rightmost set bit (lowest 1)
    rightmost = num & (-num)
    # Example: num=12 (1100) → 1100 & 0100 = 0100 = 4

    return {
        'is_set': is_set,
        'set_bit': set_bit,
        'clear_bit': clear_bit,
        'toggle_bit': toggle_bit,
        'rightmost': rightmost
    }
```

**Two-Bit Encoding** (Game of Life pattern):
```python
def game_of_life_in_place(board):
    """
    LC 289: Game of Life with O(1) extra space.

    Encoding scheme (2 bits per cell):
    - Bit 0 (LSB): Current state (0=dead, 1=alive)
    - Bit 1 (MSB): Next state (0=dead, 1=alive)

    Encoding values:
    - 00 (0): currently dead → stays dead
    - 01 (1): currently alive → becomes dead
    - 10 (2): currently dead → becomes alive
    - 11 (3): currently alive → stays alive

    Strategy:
    1. Calculate next state, store in bit 1
    2. After all cells processed, shift bit 1 to bit 0
    """
    m, n = len(board), len(board[0])
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    # Step 1: Calculate next state for each cell
    for i in range(m):
        for j in range(n):
            live_neighbors = 0

            # Count live neighbors (check bit 0 of neighbors)
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n:
                    live_neighbors += board[ni][nj] & 1  # Extract current state

            # Determine next state based on rules
            current_state = board[i][j] & 1

            if current_state == 1:  # Currently alive
                # Lives if 2-3 neighbors
                if 2 <= live_neighbors <= 3:
                    board[i][j] = 3  # 11: alive → alive
                else:
                    board[i][j] = 1  # 01: alive → dead
            else:  # Currently dead
                # Becomes alive if exactly 3 neighbors
                if live_neighbors == 3:
                    board[i][j] = 2  # 10: dead → alive
                # else stays 0 (00: dead → dead)

    # Step 2: Update to next state (shift bit 1 to bit 0)
    for i in range(m):
        for j in range(n):
            board[i][j] >>= 1  # Extract bit 1 (next state)

    return board
```

**Subset Representation** (each bit = element included):
```python
def all_subsets(nums):
    """
    Generate all subsets using bit encoding.

    Example: nums = [1, 2, 3]
    - 000 (0) → []
    - 001 (1) → [3]
    - 010 (2) → [2]
    - 011 (3) → [2, 3]
    - 100 (4) → [1]
    - 101 (5) → [1, 3]
    - 110 (6) → [1, 2]
    - 111 (7) → [1, 2, 3]

    Time: O(n * 2^n), Space: O(1) excluding output
    """
    n = len(nums)
    subsets = []

    # Iterate through all possible bitmasks (0 to 2^n - 1)
    for mask in range(1 << n):  # 1 << n = 2^n
        subset = []

        # Check each bit position
        for i in range(n):
            if mask & (1 << i):  # If i-th bit is set
                subset.append(nums[i])

        subsets.append(subset)

    return subsets
```

**Chime Problems Using Bit Encoding**:
- **LC 289 - Game of Life**: 2-bit encoding for in-place O(1) space 🎮

**Key Insights**:
- 🔑 Use **multiple bits** to store current + future state
- 🔑 Extract bits with `&`, set with `|`, clear with `& ~`, toggle with `^`
- 🔑 **Shift operations**: `>>` (right shift), `<<` (left shift)
- 🔑 Can encode **n states** in log₂(n) bits

**Common Bit Patterns**:
```python
# Check if number is power of 2
def is_power_of_2(n):
    return n > 0 and (n & (n - 1)) == 0

# Count number of 1 bits (Hamming weight)
def count_ones(n):
    count = 0
    while n:
        n &= n - 1  # Remove rightmost 1
        count += 1
    return count

# Get all bits except lowest 1
def clear_rightmost_one(n):
    return n & (n - 1)
```

---

## Mathematical Techniques

### Gauss Formula (Sum of Arithmetic Series)

**Formula**: `sum(0..n) = n × (n + 1) / 2`

**When to Use**:
- ✅ Finding **missing number** (expected sum - actual sum)
- ✅ Calculating **sum of consecutive integers** without loop
- ✅ **Range sum queries** (sum from a to b)

**Derivation** (why it works):
```
Let S = 0 + 1 + 2 + 3 + ... + n

Write S forward:   S = 0 + 1 + 2 + ... + (n-1) + n
Write S backward:  S = n + (n-1) + (n-2) + ... + 1 + 0
Add them:         2S = n + n + n + ... + n + n  (n+1 terms)
                  2S = n(n + 1)
                   S = n(n + 1) / 2
```

**Basic Usage**:
```python
def gauss_sum(n):
    """
    Sum of integers from 0 to n: 0 + 1 + 2 + ... + n

    Examples:
    - sum(0..4) = 0+1+2+3+4 = 10 = 4*5/2
    - sum(0..100) = 5050 = 100*101/2

    Time: O(1), Space: O(1)
    """
    return n * (n + 1) // 2  # Use // for integer division

# Range sum: sum from a to b (inclusive)
def range_sum(a, b):
    """Sum from a to b = sum(0..b) - sum(0..a-1)"""
    return gauss_sum(b) - gauss_sum(a - 1)
```

**Finding Missing Number** (LC 268):
```python
def missing_number_math(nums):
    """
    Array contains [0..n] with one missing. Find it.

    Example: [3, 0, 1] → 2

    Strategy:
    - Expected sum: 0+1+2+3 = 6
    - Actual sum: 3+0+1 = 4
    - Missing: 6 - 4 = 2

    Time: O(n), Space: O(1)
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2  # Gauss formula
    actual_sum = sum(nums)
    return expected_sum - actual_sum
```

**Chime Problems Using Gauss Formula**:
- **LC 268 - Missing Number**: Expected sum - actual sum 🔢

**Overflow Considerations**:
```python
# ⚠️ In languages with fixed-size integers (Java, C++):
# n * (n + 1) might overflow before division

# ✅ Safe version: compute half first
def gauss_sum_safe(n):
    if n % 2 == 0:
        return (n // 2) * (n + 1)  # Even: divide n first
    else:
        return n * ((n + 1) // 2)  # Odd: divide (n+1) first

# 🎯 Python: Has arbitrary precision, no overflow!
def gauss_sum_python(n):
    return n * (n + 1) // 2  # Always safe in Python
```

**Key Insights**:
- 🔑 **O(1) time** vs O(n) for loop
- 🔑 Can **overflow** in Java/C++ (use long or divide first)
- 🔑 Python has **arbitrary precision** → no overflow
- 🔑 Alternative: **XOR approach** has no overflow risk

---

## Array & String Patterns

### Two Pointers

**Core Concept**: Use two indices moving towards each other or in tandem

**When to Use**:
- ✅ **Sorted arrays** (two-sum, removing duplicates)
- ✅ **Palindrome checking**
- ✅ **Partitioning** arrays (Dutch national flag)
- ✅ **Fast-slow pointers** (cycle detection)

**Template 1: Opposite Direction** (converging pointers):
```python
def two_sum_sorted(nums, target):
    """
    Find two numbers in sorted array that sum to target.

    Example: [2, 7, 11, 15], target=9 → [0, 1]

    Strategy: Move pointers based on sum
    - If sum < target → move left pointer right (increase sum)
    - If sum > target → move right pointer left (decrease sum)

    Time: O(n), Space: O(1)
    """
    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1  # Need larger sum
        else:
            right -= 1  # Need smaller sum

    return []  # No solution
```

**Template 2: Same Direction** (slow-fast pointers):
```python
def remove_duplicates(nums):
    """
    Remove duplicates in-place from sorted array.

    Example: [1,1,2,2,3] → [1,2,3,_,_], return 3

    Strategy:
    - slow: position for next unique element
    - fast: scanning for next different element

    Time: O(n), Space: O(1)
    """
    if not nums:
        return 0

    slow = 0  # Position for next unique

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1  # Length of unique portion
```

### Sliding Window

**Core Concept**: Maintain window of elements, expand/contract as needed

**When to Use**:
- ✅ **Subarray/substring** problems
- ✅ **Maximum/minimum in window** of size k
- ✅ **Finding patterns** in contiguous elements

**Template: Variable Size Window**:
```python
def longest_substring_k_distinct(s, k):
    """
    Find longest substring with at most k distinct characters.

    Example: s = "eceba", k = 2 → "ece" (length 3)

    Strategy:
    - Expand right to grow window
    - Contract left when constraint violated

    Time: O(n), Space: O(k)
    """
    from collections import defaultdict

    char_count = defaultdict(int)
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Expand window: add right character
        char_count[s[right]] += 1

        # Contract window: remove left until valid
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1

        # Update result
        max_length = max(max_length, right - left + 1)

    return max_length
```

---

## Common Problem Patterns

### Grid Traversal

**4-Directional Movement** (most common):
```python
def grid_4_directional(grid, start_row, start_col):
    """
    Explore grid in 4 directions: up, down, left, right.

    Direction vectors:
    - (0, 1): right
    - (1, 0): down
    - (0, -1): left
    - (-1, 0): up

    Remember: (row_delta, col_delta) where row=vertical, col=horizontal

    Returns list of valid neighbors
    """
    rows, cols = len(grid), len(grid[0])

    # Order: right, down, left, up (clockwise)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    neighbors = []

    for dr, dc in directions:
        new_row = start_row + dr
        new_col = start_col + dc

        # Check bounds
        if 0 <= new_row < rows and 0 <= new_col < cols:
            # Add valid neighbor coordinates
            neighbors.append((new_row, new_col))

    return neighbors
```

**8-Directional Movement** (includes diagonals):
```python
def grid_8_directional(grid, row, col):
    """
    Explore all 8 neighbors including diagonals.

    Use cases:
    - Minesweeper (LC 529): Count adjacent mines
    - Game of Life (LC 289): Count live neighbors
    """
    rows, cols = len(grid), len(grid[0])

    # All 8 directions: 4 cardinal + 4 diagonal
    directions = [
        (-1, -1), (-1, 0), (-1, 1),  # Top row
        (0, -1),           (0, 1),    # Same row
        (1, -1),  (1, 0),  (1, 1)     # Bottom row
    ]

    count = 0
    for dr, dc in directions:
        nr, nc = row + dr, col + dc

        if 0 <= nr < rows and 0 <= nc < cols:
            count += grid[nr][nc]  # Count or process neighbor

    return count
```

**Chime Problems Using Grid Traversal**:
- **LC 994 - Rotting Oranges**: 4-directional BFS 🍊
- **LC 529 - Minesweeper**: 8-directional DFS/BFS 💣
- **LC 289 - Game of Life**: 8-directional neighbor counting 🎮

---

## Quick Reference & Interview Tips

### Algorithm Selection Guide

**When Asked to Choose Best Approach**:

| Goal | Best Choice |
|------|------------|
| **Simplest** | Math formula, HashMap, basic iteration |
| **Most Elegant** | Bit manipulation (XOR), one-pass algorithms |
| **Most Efficient** | Binary search, in-place modification |
| **Most Scalable** | Hash-based, O(1) space approaches |

### Complexity Cheat Sheet

| Problem Type | Time | Space | Approach |
|-------------|------|-------|----------|
| **Sorted array search** | O(log n) | O(1) | Binary search |
| **Graph traversal** | O(V+E) | O(V) | BFS/DFS |
| **Topological sort** | O(V+E) | O(V) | DFS or Kahn's |
| **Finding missing** | O(n) | O(1) | XOR or math |
| **Grid problems** | O(mn) | O(mn) | BFS/DFS |
| **Frequency counting** | O(n) | O(k) | HashMap |

### Common Follow-Up Questions

**Space Optimization**:
```
"What if space is limited?"
→ In-place modification, bit encoding, XOR tricks
```

**Scale Issues**:
```
"What if data doesn't fit in memory?"
→ External sort, streaming algorithms, chunking
```

**Further Optimization**:
```
"Can you optimize further?"
→ Binary search, math formulas, better data structures
```

**Edge Cases**:
```
"What about edge cases?"
→ Empty input, single element, duplicates, negatives, overflow
```

### Study Strategy

1. **Master Templates** 🎯
   - Write BFS/DFS/Binary Search from memory
   - Practice until templates are automatic

2. **Pattern Recognition** 🧩
   - See problem → identify underlying pattern
   - Build mental mapping: problem type → technique

3. **Time/Space Trade-offs** ⚖️
   - Know when to optimize for time vs space
   - Understand trade-offs between approaches

4. **Edge Case Checklist** ✅
   - Empty input
   - Single element
   - Duplicates
   - Negative numbers
   - Integer overflow
   - Null/None values

5. **Complexity Analysis** 📊
   - Practice Big-O for every solution
   - Explain in plain English: "We visit each node once = O(n)"

### Interview Problem Checklist

Before you start coding:

1. ✅ **Clarify requirements** (input format, constraints, edge cases)
2. ✅ **Think out loud** (explain your thought process)
3. ✅ **Start with brute force** (show you understand the problem)
4. ✅ **Optimize** (discuss time/space trade-offs)
5. ✅ **Test** (walk through example, consider edge cases)

### Quick Reference Table

| LC # | Problem | Main Technique | Time | Space | Chime Frequency |
|------|---------|---------------|------|-------|----------------|
| 299 | Bulls and Cows | HashMap | O(n) | O(1) | High ⭐⭐⭐ |
| 529 | Minesweeper | DFS/BFS | O(mn) | O(mn) | High ⭐⭐⭐ |
| 1472 | Browser History | Stack/DLL | O(1) ops | O(n) | High ⭐⭐⭐ |
| 210 | Course Schedule II | Topological Sort | O(V+E) | O(V+E) | High ⭐⭐⭐ |
| 1060 | Missing Element | Binary Search | O(log n) | O(1) | Medium ⭐⭐ |
| 289 | Game of Life | Bit Encoding | O(mn) | O(1) | High ⭐⭐⭐ |
| 994 | Rotting Oranges | Multi-source BFS | O(mn) | O(mn) | High ⭐⭐⭐ |
| 268 | Missing Number | XOR / Math | O(n) | O(1) | Medium ⭐⭐ |

---

*Last updated: 2025-11-09*
*Prepared for Chime Software Engineering Interviews*
