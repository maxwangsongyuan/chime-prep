# Topological Sort

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐ High

## What is Topological Sort?

Topological sort is a linear ordering of vertices in a **Directed Acyclic Graph (DAG)** such that for every directed edge `u → v`, vertex `u` comes before `v` in the ordering.

**Key characteristics**:
- Only works on **DAGs** (no cycles allowed)
- Multiple valid orderings may exist
- Classic use case: **task scheduling with dependencies**

## When to Use Topological Sort

✅ **Use Topological Sort when**:
- Ordering tasks with dependencies (course prerequisites)
- Build systems (compile order)
- Package dependency resolution
- Scheduling jobs with constraints
- Finding a valid sequence in DAG

❌ **Can't use if**:
- Graph has cycles (use cycle detection first)
- Graph is undirected
- Need shortest path (use BFS/Dijkstra)

## Time & Space Complexity

- **Time**: O(V + E) where V = vertices, E = edges
- **Space**: O(V) for recursion stack / in-degree array + queue

## Two Main Approaches

### 1. DFS-Based (Post-order)
- Uses recursion + stack
- Add to result **after** exploring all descendants
- More intuitive for some problems

### 2. Kahn's Algorithm (BFS-Based)
- Uses in-degree array + queue
- Process nodes with in-degree 0 first
- Better for cycle detection

---

## DFS-Based Template

```python
def topological_sort_dfs(graph):
    """
    Topological sort using DFS (post-order).

    Returns: List of nodes in topological order, or None if cycle exists
    """
    visited = set()
    rec_stack = set()  # For cycle detection
    result = []

    def dfs(node):
        if node in rec_stack:
            return False  # Cycle detected!

        if node in visited:
            return True  # Already processed

        rec_stack.add(node)

        for neighbor in graph[node]:
            if not dfs(neighbor):
                return False

        rec_stack.remove(node)
        visited.add(node)
        result.append(node)  # Add AFTER exploring descendants
        return True

    for node in graph:
        if node not in visited:
            if not dfs(node):
                return None  # Cycle exists

    return result[::-1]  # Reverse for correct order
```

---

## Kahn's Algorithm Template (BFS)

```python
from collections import deque

def topological_sort_kahn(graph):
    """
    Topological sort using Kahn's algorithm (BFS).

    Returns: List of nodes in topological order, or None if cycle exists
    """
    # Calculate in-degree for all nodes
    in_degree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1

    # Start with nodes that have in-degree 0
    queue = deque([node for node in in_degree if in_degree[node] == 0])
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        # Reduce in-degree of neighbors
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If result contains all nodes, no cycle
    return result if len(result) == len(graph) else None
```

---

## Common Patterns

### 1. Course Schedule Pattern
```python
def canFinish(numCourses, prerequisites):
    """
    Check if all courses can be finished (detect cycle).
    """
    # Build adjacency list
    graph = {i: [] for i in range(numCourses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # Try topological sort
    result = topological_sort_kahn(graph)
    return result is not None
```

### 2. Build Order Pattern
```python
def buildOrder(projects, dependencies):
    """
    Return valid build order, or None if impossible.
    """
    graph = {p: [] for p in projects}
    for a, b in dependencies:  # b depends on a
        graph[a].append(b)

    return topological_sort_dfs(graph)
```

### 3. All Topological Orders
```python
def allTopologicalOrders(graph):
    """
    Find ALL possible topological orderings.
    Uses backtracking.
    """
    in_degree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1

    result = []
    current = []

    def backtrack():
        if len(current) == len(graph):
            result.append(current[:])
            return

        for node in graph:
            if node not in current and in_degree[node] == 0:
                # Choose
                current.append(node)
                for neighbor in graph[node]:
                    in_degree[neighbor] -= 1

                # Explore
                backtrack()

                # Unchoose (backtrack)
                current.pop()
                for neighbor in graph[node]:
                    in_degree[neighbor] += 1

    backtrack()
    return result
```

---

## LeetCode 75 Problems

| # | Problem | Difficulty | Approach |
|---|---------|------------|----------|
| 207 | Course Schedule | Medium | Kahn's or DFS cycle detection |
| 210 | Course Schedule II | Medium | Kahn's or DFS topological sort |
| 802 | Find Eventual Safe States | Medium | DFS with cycle detection |
| 1136 | Parallel Courses | Hard | Kahn's with level tracking |

---

## Key Differences: DFS vs Kahn's

| Aspect | DFS | Kahn's (BFS) |
|--------|-----|--------------|
| Data Structure | Recursion + Stack | Queue + In-degree |
| Order | Post-order reversal | Direct order |
| Cycle Detection | Recursion stack | Count processed nodes |
| Intuition | "Finish dependencies first" | "Start with no dependencies" |
| Code Complexity | Shorter | More setup |

---

## Interview Tips

**If asked**: "How do you detect if topological sort is possible?"
> "Check if the graph is a DAG. Using Kahn's algorithm, if processed nodes < total nodes, a cycle exists. Using DFS, if we hit a node in recursion stack, we found a cycle."

**Common mistakes**:
1. Forgetting to reverse result in DFS approach
2. Not handling disconnected components
3. Confusing in-degree with out-degree
4. Not detecting cycles properly

**Pro tips**:
- For "can we do it?" questions → use Kahn's (easier cycle check)
- For "find the order" → both work equally well
- For "all possible orders" → need backtracking
- Always check if graph is DAG first

---

## Cycle Detection

### Using DFS (3-Color)
```python
def has_cycle_directed(graph):
    """Detect cycle in directed graph."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in graph}

    def dfs(node):
        if color[node] == GRAY:
            return True  # Back edge = cycle

        if color[node] == BLACK:
            return False  # Already processed

        color[node] = GRAY

        for neighbor in graph[node]:
            if dfs(neighbor):
                return True

        color[node] = BLACK
        return False

    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True

    return False
```

### Using Kahn's
```python
def has_cycle_kahn(graph):
    """Cycle exists if topological sort processes < V nodes."""
    topo_order = topological_sort_kahn(graph)
    return topo_order is None
```

---

## Complexity Analysis

**Why O(V + E)?**
- Visit each vertex once: O(V)
- Check each edge once: O(E)
- Total: O(V + E)

**Space breakdown**:
- **DFS**: Recursion stack O(V) + visited set O(V) = O(V)
- **Kahn's**: Queue O(V) + in-degree array O(V) = O(V)

**When to prefer each**:
- **DFS**: Simpler code, natural recursion
- **Kahn's**: Better for cycle detection, easier to track "levels"

---

## Example: Course Schedule Explanation

**Problem**: Can you finish all courses given prerequisites?

**Input**: `numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]`
- Course 1 requires course 0
- Course 2 requires course 0
- Course 3 requires courses 1 and 2

**Graph representation**:
```
    0 → 1 → 3
    ↓     ↗
    2 ----
```

**Kahn's Algorithm Execution**:
1. In-degree: {0: 0, 1: 1, 2: 1, 3: 2}
2. Start with 0 (in-degree 0)
3. Process 0 → reduce in-degree of 1,2 → both become 0
4. Process 1,2 → reduce in-degree of 3 → becomes 0
5. Process 3
6. All 4 courses processed → **possible!**

**DFS Topological Order**:
1. Start DFS from 0 → explores 1,2
2. From 1 → explores 3
3. Post-order: [3, 1, 2, 0]
4. Reverse: [0, 2, 1, 3] or [0, 1, 2, 3]

---

*Common interview follow-up*: "What if we want the earliest time to finish all courses?"
→ Use **Kahn's with level tracking** (BFS levels = time units)
