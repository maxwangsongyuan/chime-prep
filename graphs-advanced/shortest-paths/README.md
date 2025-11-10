# Shortest Path Algorithms

**Difficulty**: Medium to Hard
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What are Shortest Path Algorithms?

Shortest path algorithms find the minimum-cost path between nodes in a weighted graph. These are fundamental graph algorithms with countless real-world applications: GPS navigation, network routing, social networks, game AI, and more.

**Key characteristics**:
- **Weighted graphs**: Edges have costs/weights/distances
- **Optimization**: Find path with minimum total cost
- **Multiple algorithms**: Different algorithms for different constraints
- **Path reconstruction**: Often need to track not just distance but actual path

## Core Algorithms Comparison

| Algorithm | Type | Negative Weights? | Time Complexity | Space | Best For |
|-----------|------|-------------------|-----------------|-------|----------|
| **Dijkstra** | Single-source | ❌ No | O((V+E) log V) | O(V) | Non-negative weights, dense graphs |
| **Bellman-Ford** | Single-source | ✅ Yes | O(V·E) | O(V) | Negative weights, detecting negative cycles |
| **Floyd-Warshall** | All-pairs | ✅ Yes* | O(V³) | O(V²) | All-pairs distances, small graphs |
| **A*** | Single-source | ❌ No | O(E) best case | O(V) | Heuristic-guided search, pathfinding |
| **SPFA** | Single-source | ✅ Yes | O(V·E) worst | O(V) | Sparse graphs with negative weights |

*Floyd-Warshall detects but doesn't handle negative cycles

## When to Use Each Algorithm

✅ **Use Dijkstra when**:
- All edge weights are non-negative
- Need single-source shortest paths
- Graph is dense or moderately dense
- Can use priority queue efficiently

✅ **Use Bellman-Ford when**:
- Graph has negative edge weights
- Need to detect negative cycles
- Graph is sparse
- Simple implementation preferred

✅ **Use Floyd-Warshall when**:
- Need all-pairs shortest paths
- Graph is small (V ≤ 400)
- Dense graph where O(V³) is acceptable
- Need to answer many shortest path queries

✅ **Use A* when**:
- Have good heuristic function
- Single source to single target
- Want to explore fewer nodes
- Pathfinding in games or maps

❌ **Don't use shortest path algorithms when**:
- Unweighted graph (use BFS instead - simpler and faster)
- Only need connectivity (use Union-Find or DFS/BFS)
- Need longest path (NP-hard, use dynamic programming or backtracking)

---

## Algorithm 1: Dijkstra's Algorithm

### Overview

Dijkstra's algorithm finds shortest paths from a source to all other nodes in a graph with **non-negative** edge weights.

**Core idea**: Greedily select the unvisited node with smallest known distance, then update distances to its neighbors.

**Key insight**: Once a node is visited (popped from priority queue), its distance is final and optimal.

### Algorithm Template

```python
import heapq

def dijkstra(graph, start):
    """
    Find shortest paths from start to all nodes.

    Time: O((V + E) log V) with binary heap
          O(V²) with array (dense graphs)
    Space: O(V) for distances and priority queue

    Args:
        graph: adjacency list {node: [(neighbor, weight), ...]}
        start: source node

    Returns:
        distances: dict {node: shortest_distance_from_start}
    """
    # Initialize distances
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Priority queue: (distance, node)
    pq = [(0, start)]

    while pq:
        current_dist, node = heapq.heappop(pq)

        # Skip if we've already found a better path
        if current_dist > distances[node]:
            continue

        # Explore neighbors
        for neighbor, weight in graph[node]:
            distance = current_dist + weight

            # Found shorter path to neighbor
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances
```

### With Path Reconstruction

```python
def dijkstra_with_path(graph, start):
    """
    Dijkstra with path reconstruction.

    Returns:
        (distances, parents) where parents[node] gives previous node in path
    """
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    parents = {node: None for node in graph}

    pq = [(0, start)]

    while pq:
        current_dist, node = heapq.heappop(pq)

        if current_dist > distances[node]:
            continue

        for neighbor, weight in graph[node]:
            distance = current_dist + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                parents[neighbor] = node  # Track path
                heapq.heappush(pq, (distance, neighbor))

    return distances, parents

def reconstruct_path(parents, start, end):
    """Reconstruct path from start to end using parent pointers."""
    if parents[end] is None and end != start:
        return None  # No path exists

    path = []
    current = end
    while current is not None:
        path.append(current)
        current = parents[current]

    return path[::-1]  # Reverse to get start → end
```

### Key Points

**Why priority queue?**
- Need to process nodes in order of increasing distance
- Binary heap gives O(log V) insert/extract
- Alternative: array gives O(V) extract but better for dense graphs

**Why check `current_dist > distances[node]`?**
- Same node can be in priority queue multiple times with different distances
- Once we've found the optimal distance, skip redundant entries
- Without this check, algorithm still correct but slower

**Why non-negative weights required?**
- Greedy choice assumption: once a node is visited, its distance is optimal
- Negative weights break this: a later path could have lower cost
- Example: A→B (cost 5), A→C→B (costs 10, -100) → Should pick second path!

**Time complexity analysis**:
- Each vertex is added to pq once: O(V log V)
- Each edge causes at most one decrease-key: O(E log V)
- Total: O((V + E) log V)
- For dense graphs (E ≈ V²): O(V² log V)

---

## Algorithm 2: Bellman-Ford Algorithm

### Overview

Bellman-Ford finds shortest paths from a source node and **can handle negative edge weights**. It also **detects negative cycles**.

**Core idea**: Relax all edges V-1 times. After V-1 iterations, all shortest paths are found (if no negative cycles exist).

**Key insight**: Any shortest path has at most V-1 edges. Relaxing all edges V-1 times guarantees finding all shortest paths.

### Algorithm Template

```python
def bellman_ford(edges, num_nodes, start):
    """
    Find shortest paths using Bellman-Ford algorithm.

    Time: O(V·E) - must relax all edges V-1 times
    Space: O(V) for distances array

    Args:
        edges: list of (u, v, weight) tuples
        num_nodes: total number of nodes (0 to num_nodes-1)
        start: source node

    Returns:
        distances: array of shortest distances from start
        None if negative cycle detected
    """
    # Initialize distances
    distances = [float('inf')] * num_nodes
    distances[start] = 0

    # Relax all edges V-1 times
    for _ in range(num_nodes - 1):
        for u, v, weight in edges:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight

    # Check for negative cycles
    for u, v, weight in edges:
        if distances[u] != float('inf') and distances[u] + weight < distances[v]:
            return None  # Negative cycle detected!

    return distances
```

### With Path Reconstruction

```python
def bellman_ford_with_path(edges, num_nodes, start):
    """
    Bellman-Ford with path reconstruction.

    Returns:
        (distances, parents) or (None, None) if negative cycle exists
    """
    distances = [float('inf')] * num_nodes
    distances[start] = 0
    parents = [None] * num_nodes

    # Relax all edges V-1 times
    for _ in range(num_nodes - 1):
        for u, v, weight in edges:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
                parents[v] = u  # Track path

    # Check for negative cycles
    for u, v, weight in edges:
        if distances[u] != float('inf') and distances[u] + weight < distances[v]:
            return None, None  # Negative cycle!

    return distances, parents
```

### Key Points

**Why V-1 iterations?**
- A shortest path can have at most V-1 edges (V nodes, no cycles)
- After k iterations, correct distances for all paths with ≤ k edges
- After V-1 iterations, all shortest paths found

**Why check for negative cycles on Vth iteration?**
- If we can still relax edges after V-1 iterations, there's a negative cycle
- Negative cycle means no shortest path exists (can keep decreasing cost)

**When to use vs Dijkstra?**
- Bellman-Ford: O(V·E), handles negative weights, detects negative cycles
- Dijkstra: O((V+E) log V), only non-negative weights, faster
- Use Bellman-Ford when you need to handle negative weights

**Optimization: Early termination**
```python
for _ in range(num_nodes - 1):
    updated = False
    for u, v, weight in edges:
        if distances[u] != float('inf') and distances[u] + weight < distances[v]:
            distances[v] = distances[u] + weight
            updated = True
    if not updated:
        break  # No updates → done early!
```

---

## Algorithm 3: Floyd-Warshall Algorithm

### Overview

Floyd-Warshall finds shortest paths between **all pairs of nodes**. It uses dynamic programming and can handle negative weights (but not negative cycles).

**Core idea**: For each intermediate node k, check if path i→k→j is shorter than current path i→j.

**Key insight**: Build up shortest paths by considering intermediate nodes one at a time.

### Algorithm Template

```python
def floyd_warshall(num_nodes, edges):
    """
    Find all-pairs shortest paths.

    Time: O(V³) - three nested loops over all nodes
    Space: O(V²) for distance matrix

    Args:
        num_nodes: number of nodes (0 to num_nodes-1)
        edges: list of (u, v, weight) tuples

    Returns:
        dist: 2D array where dist[i][j] = shortest distance i→j
    """
    # Initialize distance matrix
    INF = float('inf')
    dist = [[INF] * num_nodes for _ in range(num_nodes)]

    # Distance from node to itself is 0
    for i in range(num_nodes):
        dist[i][i] = 0

    # Set initial edge weights
    for u, v, weight in edges:
        dist[u][v] = weight

    # Consider each node as intermediate point
    for k in range(num_nodes):
        for i in range(num_nodes):
            for j in range(num_nodes):
                # Try path i→k→j
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist
```

### With Negative Cycle Detection

```python
def floyd_warshall_with_cycle_detection(num_nodes, edges):
    """
    Floyd-Warshall with negative cycle detection.

    Returns:
        dist: 2D distance array, or None if negative cycle exists
    """
    INF = float('inf')
    dist = [[INF] * num_nodes for _ in range(num_nodes)]

    for i in range(num_nodes):
        dist[i][i] = 0

    for u, v, weight in edges:
        dist[u][v] = weight

    for k in range(num_nodes):
        for i in range(num_nodes):
            for j in range(num_nodes):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    # Check for negative cycles
    for i in range(num_nodes):
        if dist[i][i] < 0:
            return None  # Negative cycle detected!

    return dist
```

### With Path Reconstruction

```python
def floyd_warshall_with_path(num_nodes, edges):
    """
    Floyd-Warshall with path reconstruction.

    Returns:
        (dist, next) where next[i][j] gives next node on path i→j
    """
    INF = float('inf')
    dist = [[INF] * num_nodes for _ in range(num_nodes)]
    next_node = [[None] * num_nodes for _ in range(num_nodes)]

    for i in range(num_nodes):
        dist[i][i] = 0
        next_node[i][i] = i

    for u, v, weight in edges:
        dist[u][v] = weight
        next_node[u][v] = v  # Direct edge u→v

    for k in range(num_nodes):
        for i in range(num_nodes):
            for j in range(num_nodes):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    next_node[i][j] = next_node[i][k]  # Route through k

    return dist, next_node

def reconstruct_path_floyd(next_node, start, end):
    """Reconstruct path from start to end."""
    if next_node[start][end] is None:
        return None  # No path

    path = [start]
    while start != end:
        start = next_node[start][end]
        path.append(start)

    return path
```

### Key Points

**Why three nested loops?**
- Outer loop (k): considers each node as potential intermediate point
- Middle loops (i, j): check all pairs of nodes
- For each pair, ask: is path i→k→j better than current i→j?

**Why O(V³)?**
- Must check all V³ triplets (i, k, j)
- Cannot do better for all-pairs (Ω(V³) lower bound for dense graphs)

**When to use Floyd-Warshall?**
- Need all-pairs shortest paths
- Graph is small (V ≤ 400-500)
- Many shortest path queries
- Simple to implement

**When NOT to use?**
- Large graphs (Dijkstra from each node is better: O(V²log V + VE log V))
- Only need single-source paths (use Dijkstra or Bellman-Ford)
- Sparse graphs (other algorithms more efficient)

---

## Algorithm 4: A* Search

### Overview

A* is an informed search algorithm that uses a **heuristic function** to guide the search toward the goal. It's optimal and complete when the heuristic is admissible.

**Core idea**: Like Dijkstra, but prioritize nodes with lowest f(n) = g(n) + h(n), where:
- g(n) = actual cost from start to n
- h(n) = estimated cost from n to goal (heuristic)

**Key insight**: Good heuristic explores fewer nodes than Dijkstra, making it much faster for pathfinding.

### Algorithm Template

```python
import heapq

def a_star(graph, start, goal, heuristic):
    """
    A* search from start to goal using heuristic function.

    Time: O(E) best case, O(b^d) worst case (b=branching factor, d=depth)
    Space: O(V) for open/closed sets

    Args:
        graph: adjacency list {node: [(neighbor, weight), ...]}
        start: start node
        goal: goal node
        heuristic: function h(node) estimating cost to goal

    Returns:
        (path, cost) or (None, inf) if no path exists
    """
    # Priority queue: (f_score, node) where f = g + h
    open_set = [(heuristic(start), start)]

    # Cost from start to each node
    g_score = {start: 0}

    # For path reconstruction
    came_from = {}

    while open_set:
        _, current = heapq.heappop(open_set)

        # Goal reached!
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], g_score[goal]

        # Explore neighbors
        for neighbor, weight in graph[current]:
            tentative_g = g_score[current] + weight

            # Found better path to neighbor
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor)
                heapq.heappush(open_set, (f_score, neighbor))

    return None, float('inf')  # No path found
```

### Common Heuristics

```python
# Manhattan distance (grid with 4 directions)
def manhattan_distance(pos1, pos2):
    """L1 distance: |x1-x2| + |y1-y2|"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

# Euclidean distance (grid with 8 directions or continuous space)
def euclidean_distance(pos1, pos2):
    """L2 distance: sqrt((x1-x2)² + (y1-y2)²)"""
    return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)**0.5

# Chebyshev distance (grid with 8 directions, diagonal moves)
def chebyshev_distance(pos1, pos2):
    """L∞ distance: max(|x1-x2|, |y1-y2|)"""
    return max(abs(pos1[0] - pos2[0]), abs(pos1[1] - pos2[1]))

# Zero heuristic (A* becomes Dijkstra)
def zero_heuristic(pos):
    """Always returns 0 - reduces A* to Dijkstra"""
    return 0
```

### Key Points

**Admissible heuristic**:
- Never overestimates actual cost to goal: h(n) ≤ actual_cost(n, goal)
- Guarantees A* finds optimal path
- Examples: straight-line distance, Manhattan distance (with correct weights)

**Consistent (monotone) heuristic**:
- h(n) ≤ cost(n, n') + h(n') for all neighbors n'
- Stronger than admissible
- Ensures first path to node is optimal (can skip visited check)

**Why A* is better than Dijkstra for pathfinding?**
- Dijkstra explores equally in all directions
- A* focuses search toward goal using heuristic
- Can explore exponentially fewer nodes!

**When A* reduces to Dijkstra**:
- h(n) = 0 for all n → A* becomes Dijkstra
- Proves Dijkstra is special case of A*

---

## Common Patterns and Problem Types

### Pattern 1: Single Source Shortest Path (SSSP)

**Problem**: Find shortest paths from one source to all other nodes.

**When to use**:
- One starting point, many destinations
- All edge weights non-negative → Use **Dijkstra**
- Some negative weights → Use **Bellman-Ford**

**LeetCode examples**:
- LC 743: Network Delay Time
- LC 1334: Find City With Smallest Number
- LC 1514: Path with Maximum Probability

### Pattern 2: Modified Dijkstra with Constraints

**Problem**: Shortest path with additional constraints (at most K stops, limited fuel, etc.)

**Approach**:
- Modify state: (node, additional_info)
- Example: (city, stops_used) or (node, fuel_remaining)
- Priority queue contains augmented state

**Template**:
```python
def dijkstra_with_k_stops(graph, start, end, k):
    # State: (cost, node, stops_used)
    pq = [(0, start, 0)]
    visited = {}  # (node, stops): cost

    while pq:
        cost, node, stops = heapq.heappop(pq)

        if node == end:
            return cost

        if stops > k:
            continue

        state = (node, stops)
        if state in visited and visited[state] <= cost:
            continue
        visited[state] = cost

        for neighbor, weight in graph[node]:
            new_cost = cost + weight
            new_stops = stops + 1
            heapq.heappush(pq, (new_cost, neighbor, new_stops))

    return -1  # No valid path
```

**LeetCode examples**:
- LC 787: Cheapest Flights Within K Stops
- LC 1928: Minimum Cost to Reach City With Discounts

### Pattern 3: All-Pairs Shortest Path (APSP)

**Problem**: Find shortest paths between all pairs of nodes.

**When to use**:
- Need many shortest path queries
- Small graph (V ≤ 400)
- Use **Floyd-Warshall**

**LeetCode examples**:
- LC 1334: Find the City (need distances from all cities)
- LC 1462: Course Schedule IV (transitive closure variant)

### Pattern 4: Grid Shortest Path

**Problem**: Find shortest path in 2D grid with obstacles or costs.

**Approach**:
- Model grid as graph: each cell is a node
- Edges connect adjacent cells (4 or 8 directions)
- Edge weight = 1 (unweighted) or cell cost (weighted)
- Unweighted → Use **BFS**
- Weighted → Use **Dijkstra** or **A***

**Template**:
```python
def grid_shortest_path_weighted(grid):
    """Grid where grid[i][j] = cost to enter cell."""
    m, n = len(grid), len(grid[0])

    # Dijkstra on grid
    pq = [(grid[0][0], 0, 0)]  # (cost, row, col)
    dist = [[float('inf')] * n for _ in range(m)]
    dist[0][0] = grid[0][0]

    directions = [(0,1), (1,0), (0,-1), (-1,0)]

    while pq:
        cost, r, c = heapq.heappop(pq)

        if r == m-1 and c == n-1:
            return cost

        if cost > dist[r][c]:
            continue

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                new_cost = cost + grid[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))

    return dist[m-1][n-1]
```

**LeetCode examples**:
- LC 1631: Path With Minimum Effort
- LC 778: Swim in Rising Water
- LC 1091: Shortest Path in Binary Matrix

### Pattern 5: Modified Costs (Max Prob, Min Max, etc.)

**Problem**: Optimize something other than sum of weights.

**Variations**:
- **Maximum probability**: multiply probabilities (use log transform)
- **Minimum maximum**: minimize the maximum edge on path
- **Maximum minimum**: maximize the minimum edge on path

**Maximum Probability Template**:
```python
def max_probability(n, edges, start, end):
    """Find path with maximum probability (multiply edge weights)."""
    graph = defaultdict(list)
    for u, v, prob in edges:
        graph[u].append((v, prob))
        graph[v].append((u, prob))

    # Max heap: (-probability, node)
    pq = [(-1.0, start)]
    probs = [0.0] * n
    probs[start] = 1.0

    while pq:
        prob, node = heapq.heappop(pq)
        prob = -prob

        if node == end:
            return prob

        if prob < probs[node]:
            continue

        for neighbor, edge_prob in graph[node]:
            new_prob = prob * edge_prob
            if new_prob > probs[neighbor]:
                probs[neighbor] = new_prob
                heapq.heappush(pq, (-new_prob, neighbor))

    return 0.0
```

**LeetCode examples**:
- LC 1514: Path with Maximum Probability
- LC 1631: Path With Minimum Effort (min-max)
- LC 1102: Path With Maximum Minimum Value

### Pattern 6: Multi-Source Shortest Path

**Problem**: Find shortest paths from multiple sources simultaneously.

**Approach**:
- Add all sources to initial queue/pq with distance 0
- Run Dijkstra/BFS from all sources at once
- First to reach a node gives shortest distance from any source

**Template**:
```python
def multi_source_dijkstra(graph, sources):
    """Shortest paths from any of multiple sources."""
    dist = {node: float('inf') for node in graph}
    pq = []

    # Initialize all sources with distance 0
    for source in sources:
        dist[source] = 0
        heapq.heappush(pq, (0, source))

    while pq:
        d, node = heapq.heappop(pq)

        if d > dist[node]:
            continue

        for neighbor, weight in graph[node]:
            new_dist = d + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return dist
```

**LeetCode examples**:
- LC 1162: As Far from Land as Possible
- LC 994: Rotting Oranges (unweighted BFS version)

---

## LeetCode Problems by Algorithm

### Dijkstra's Algorithm

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 743 | Network Delay Time | Medium | Classic SSSP, return max distance |
| 787 | Cheapest Flights Within K Stops | Medium | Dijkstra with state (node, stops) |
| 1514 | Path with Maximum Probability | Medium | Max instead of min, use negative weights |
| 1631 | Path With Minimum Effort | Medium | Min-max path on grid |
| 1334 | Find City With Smallest Number | Medium | Run Dijkstra from each city |
| 778 | Swim in Rising Water | Hard | Binary search + BFS or modified Dijkstra |
| 1368 | Minimum Cost to Make at Least One Valid Path | Hard | 0-1 BFS or Dijkstra on grid |
| 1976 | Number of Ways to Arrive at Destination | Medium | Count paths, not just distance |
| 1129 | Shortest Path with Alternating Colors | Medium | State includes color information |
| 1091 | Shortest Path in Binary Matrix | Medium | Unweighted grid, can use BFS |

### Bellman-Ford Algorithm

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 787 | Cheapest Flights Within K Stops | Medium | K iterations of Bellman-Ford |
| 743 | Network Delay Time | Medium | Can use Bellman-Ford (slower) |
| 1928 | Minimum Cost to Reach City | Hard | Modified Bellman-Ford with discounts |

### Floyd-Warshall Algorithm

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 1334 | Find the City | Medium | All-pairs distances, then filter |
| 1462 | Course Schedule IV | Medium | Transitive closure (reachability) |
| 399 | Evaluate Division | Medium | Can use Floyd-Warshall for all pairs |

### A* Search

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 1631 | Path With Minimum Effort | Medium | Heuristic: absolute difference in heights |
| 778 | Swim in Rising Water | Hard | Heuristic: max value to destination |
| 1091 | Shortest Path in Binary Matrix | Medium | Heuristic: diagonal distance to end |

### Grid Shortest Path

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 1091 | Shortest Path in Binary Matrix | Medium | BFS on grid with obstacles |
| 1631 | Path With Minimum Effort | Medium | Dijkstra on grid, min-max path |
| 778 | Swim in Rising Water | Hard | Wait for water level, Dijkstra/binary search |
| 1368 | Minimum Cost to Make Valid Path | Hard | Modified Dijkstra or 0-1 BFS |
| 847 | Shortest Path Visiting All Nodes | Hard | BFS with bitmask state |

### Multi-Source Shortest Path

| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 1162 | As Far from Land as Possible | Medium | Multi-source BFS from all land cells |
| 994 | Rotting Oranges | Medium | Multi-source BFS from all rotten oranges |
| 542 | 01 Matrix | Medium | Multi-source BFS from all 0s |

---

## Time & Space Complexity Summary

### Time Complexity

**Dijkstra**:
- Binary heap: O((V + E) log V)
- Fibonacci heap: O(E + V log V) [theoretical, rarely used]
- Array: O(V²) [better for dense graphs]

**Bellman-Ford**:
- O(V·E)
- Worst case: O(V³) for complete graph

**Floyd-Warshall**:
- O(V³) always
- No dependency on number of edges

**A***:
- Best case: O(E) with perfect heuristic
- Worst case: O(b^d) where b=branching factor, d=depth
- With admissible heuristic: ≤ Dijkstra

### Space Complexity

All algorithms: **O(V)** for distance array/dict

Additional space:
- Dijkstra: O(V) for priority queue
- Bellman-Ford: O(1) extra (can be done in-place)
- Floyd-Warshall: O(V²) for distance matrix
- A*: O(V) for open/closed sets

### Comparison for Common Scenarios

**Dense graph (E ≈ V²), single source**:
- Dijkstra with array: O(V²) ✓ Best
- Dijkstra with heap: O(V² log V)
- Bellman-Ford: O(V³)

**Sparse graph (E ≈ V), single source**:
- Dijkstra with heap: O(V log V) ✓ Best
- Bellman-Ford: O(V²)
- Dijkstra with array: O(V²)

**All-pairs, small graph (V ≤ 400)**:
- Floyd-Warshall: O(V³) ✓ Best (simple, one pass)
- V × Dijkstra: O(V³ log V) or O(V³)
- V × Bellman-Ford: O(V²E)

---

## Common Mistakes

### Mistake 1: Using Dijkstra with Negative Weights

```python
# ❌ Wrong: Dijkstra fails with negative weights
graph = {
    'A': [('B', 5)],
    'B': [('C', -10)],
    'C': []
}
dijkstra(graph, 'A')  # May give wrong answer!

# ✓ Correct: Use Bellman-Ford for negative weights
```

**Why it fails**: Dijkstra's greedy assumption breaks. Once a node is visited, Dijkstra assumes its distance is final. Negative weights can invalidate this.

### Mistake 2: Forgetting to Check Distance Before Processing

```python
# ❌ Wrong: Process node even if we've found better path
while pq:
    dist, node = heapq.heappop(pq)
    # Missing: if dist > distances[node]: continue
    for neighbor, weight in graph[node]:
        ...

# ✓ Correct: Skip if outdated
while pq:
    dist, node = heapq.heappop(pq)
    if dist > distances[node]:
        continue  # This entry is outdated
    for neighbor, weight in graph[node]:
        ...
```

### Mistake 3: Wrong Priority Queue Comparison

```python
# ❌ Wrong: Python's heapq is min-heap, need to negate for max
pq = [(prob, node)]  # Trying to find maximum probability
heapq.heappush(pq, (new_prob, node))  # Wrong! Gets minimum

# ✓ Correct: Negate for max-heap behavior
pq = [(-prob, node)]
heapq.heappush(pq, (-new_prob, node))
prob = -heapq.heappop(pq)[0]  # Negate back
```

### Mistake 4: Not Handling Unreachable Nodes

```python
# ❌ Wrong: Crash on unreachable nodes
dist = dijkstra(graph, start)
return dist[end]  # What if end is unreachable? Still inf!

# ✓ Correct: Check for unreachable
dist = dijkstra(graph, start)
return dist[end] if dist[end] != float('inf') else -1
```

### Mistake 5: Floyd-Warshall Order of Loops

```python
# ❌ Wrong: k loop must be outermost!
for i in range(n):
    for j in range(n):
        for k in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

# ✓ Correct: k is intermediate node, must be outer loop
for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
```

**Why**: Floyd-Warshall is DP. dp[k][i][j] = shortest path i→j using nodes 0..k as intermediates. Must compute in order of increasing k.

---

## Interview Tips

**When asked "find shortest path"**:
1. First ask: "Are edge weights non-negative?"
   - Yes → Dijkstra (unless small graph → Floyd-Warshall for APSP)
   - No → Bellman-Ford
2. Ask: "Single source or all pairs?"
   - Single source → Dijkstra/Bellman-Ford
   - All pairs → Floyd-Warshall (if small) or V × Dijkstra
3. Ask: "Any constraints?" (K stops, limited resources, etc.)
   - Yes → Modified Dijkstra with augmented state

**Clarifying questions**:
- "Should I assume all weights are positive?"
- "Do we need the actual path or just the distance?"
- "Can there be multiple edges between same nodes?"
- "Is the graph directed or undirected?"

**Common follow-ups**:
- "How would you reconstruct the actual path?" → Add parent tracking
- "What if there are negative cycles?" → Bellman-Ford detection
- "How would you optimize for sparse graphs?" → Use adjacency list, heap-based Dijkstra
- "What if we need k shortest paths?" → Yen's algorithm or A* variants

**Pro tips**:
- Always initialize distances to infinity
- For grid problems, consider if BFS is sufficient (unweighted)
- Mention time/space complexity tradeoffs
- Draw small example and walk through algorithm
- Test edge cases: no path, negative weights, cycles

---

## Related Topics

**Prerequisites**:
- Graph representation (adjacency list, matrix, edge list)
- Priority queues / heaps
- Graph traversal (BFS, DFS)

**Related techniques**:
- **BFS**: Shortest path in unweighted graphs (simpler, faster)
- **DFS**: Not for shortest paths (explores deeply, not optimally)
- **Dynamic Programming**: Some shortest path problems use DP (e.g., DAG)
- **Binary Search**: Combined with Dijkstra for optimization problems

**Advanced topics**:
- **Johnson's Algorithm**: All-pairs with reweighting for sparse graphs
- **Bidirectional Search**: Search from both start and end
- **Contraction Hierarchies**: Preprocessing for fast repeated queries
- **k-Shortest Paths**: Finding multiple paths (Yen's algorithm)

---

## Algorithm Selection Flowchart

```
Need shortest path?
│
├─ Unweighted graph?
│  └─ Use BFS (O(V+E)) ✓
│
├─ Negative weights?
│  ├─ Yes → Use Bellman-Ford (O(VE))
│  │        Need to detect negative cycles? Bellman-Ford does this!
│  │
│  └─ No (all non-negative) → Continue...
│
├─ All-pairs distances?
│  ├─ Small graph (V ≤ 400)?
│  │  └─ Use Floyd-Warshall (O(V³)) ✓
│  │
│  └─ Large graph?
│     └─ Run Dijkstra V times (O(V²log V + VE log V))
│
├─ Single source to single target with good heuristic?
│  └─ Use A* (faster than Dijkstra in practice) ✓
│
└─ Single source to all nodes (non-negative)?
   ├─ Dense graph (E ≈ V²)?
   │  └─ Dijkstra with array (O(V²))
   │
   └─ Sparse graph (E ≈ V)?
      └─ Dijkstra with heap (O((V+E)log V)) ✓
```

---

*Remember: Most interview problems use Dijkstra's algorithm with non-negative weights. Always clarify constraints first!*
