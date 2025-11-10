# Breadth-First Search (BFS)

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is BFS?

BFS is a graph/tree traversal algorithm that explores nodes **level by level**, visiting all neighbors at the current depth before moving to the next level.

**Key characteristic**: Uses a **queue** (FIFO) to maintain order.

## When to Use BFS

✅ **Use BFS when you need**:
- Shortest path in unweighted graph
- Level-order traversal
- Find minimum steps/distance
- Check if path exists between two nodes
- Process nodes by distance from source

❌ **Don't use BFS when**:
- Graph is weighted (use Dijkstra instead)
- Need to explore all paths (use DFS)
- Memory is extremely constrained (DFS uses less space)

## Time & Space Complexity

- **Time**: O(V + E) where V = vertices, E = edges
- **Space**: O(V) for queue and visited set

## Template

```python
from collections import deque

def bfs(start):
    """
    Basic BFS template for graphs.
    """
    queue = deque([start])
    visited = {start}

    while queue:
        node = queue.popleft()

        # Process current node
        print(f"Visiting: {node}")

        # Explore neighbors
        for neighbor in get_neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited
```

## Multi-Source BFS Template

For problems where you start from multiple sources simultaneously:

```python
def multi_source_bfs(sources):
    """
    BFS starting from multiple sources at once.
    Common in: Rotting Oranges, 01 Matrix
    """
    queue = deque(sources)
    visited = set(sources)
    distance = 0

    while queue:
        level_size = len(queue)  # Process one level at a time

        for _ in range(level_size):
            node = queue.popleft()

            # Process node

            for neighbor in get_neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        distance += 1  # Increment after processing entire level

    return distance
```

## Common Patterns

### 1. Level-by-Level Processing
```python
while queue:
    level_size = len(queue)  # Snapshot size
    for _ in range(level_size):
        node = queue.popleft()
        # Process node
```

### 2. Tracking Distance/Steps
```python
queue = deque([(start, 0)])  # (node, distance)
while queue:
    node, dist = queue.popleft()
    for neighbor in get_neighbors(node):
        queue.append((neighbor, dist + 1))
```

### 3. Grid BFS (4 directions)
```python
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
for dr, dc in directions:
    nr, nc = r + dr, c + dc
    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == target:
        # Process neighbor
```

## LeetCode 75 Problems

| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 200 | Number of Islands | Medium | Grid BFS |
| 133 | Clone Graph | Medium | Graph BFS |
| 994 | Rotting Oranges | Medium | Multi-Source BFS |
| 542 | 01 Matrix | Medium | Multi-Source BFS |
| 1091 | Shortest Path in Binary Matrix | Medium | Grid BFS + Distance |

## Key Differences: BFS vs DFS

| Aspect | BFS | DFS |
|--------|-----|-----|
| Data Structure | Queue (FIFO) | Stack / Recursion |
| Use Case | Shortest path | All paths, cycles |
| Space | O(width) | O(height) |
| Guarantees | Minimum distance | Complete exploration |

## Interview Tips

**If asked**: "When would you use BFS over DFS?"
> "BFS when I need the shortest path in an unweighted graph, or when I need to process nodes level-by-level. DFS when I need to explore all paths or check for cycles."

**Common mistake**: Forgetting to mark nodes as visited before adding to queue (causes duplicates)

**Pro tip**: For grid problems, always check bounds before accessing grid cells.

## Complexity Analysis

**Why O(V + E)?**
- Visit each vertex once: O(V)
- Check each edge once: O(E)
- Total: O(V + E)

**Space breakdown**:
- Queue: O(V) in worst case (all nodes in queue)
- Visited set: O(V)
- Total: O(V)
