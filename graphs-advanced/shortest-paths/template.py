"""
Shortest Path Algorithms Template - Practice File

TODO: Implement shortest path algorithms
- Dijkstra's algorithm (single-source, non-negative weights)
- Bellman-Ford algorithm (handles negative weights)
- Floyd-Warshall algorithm (all-pairs)
- A* search (heuristic-based)
- Modified Dijkstra patterns
- Grid shortest path
"""

import heapq
from collections import defaultdict
from typing import List, Dict, Tuple, Optional


def dijkstra(graph, start):
    """
    Dijkstra's algorithm - single-source shortest path (non-negative weights).

    Args:
        graph: adjacency list {node: [(neighbor, weight), ...]}
        start: source node

    Returns:
        distances: dict {node: shortest_distance_from_start}
    """
    # TODO: Initialize distances to infinity
    #     distances = {node: float('inf') for node in graph}
    #     distances[start] = 0

    # TODO: Initialize priority queue with start node
    #     pq = [(0, start)]  # (distance, node)

    # TODO: Process nodes in order of distance
    #     while pq:
    #         current_dist, node = heapq.heappop(pq)
    #
    #         # Skip if we've already found a better path
    #         if current_dist > distances[node]:
    #             continue
    #
    #         # Explore neighbors
    #         for neighbor, weight in graph[node]:
    #             distance = current_dist + weight
    #
    #             # Found shorter path to neighbor
    #             if distance < distances[neighbor]:
    #                 distances[neighbor] = distance
    #                 heapq.heappush(pq, (distance, neighbor))

    # TODO: Return distances
    #     return distances

    pass


def dijkstra_with_path(graph, start):
    """
    Dijkstra with path reconstruction.

    Args:
        graph: adjacency list
        start: source node

    Returns:
        (distances, parents) where parents[node] gives previous node in path
    """
    # TODO: Initialize distances and parents
    #     distances = {node: float('inf') for node in graph}
    #     distances[start] = 0
    #     parents = {node: None for node in graph}

    # TODO: Initialize priority queue
    #     pq = [(0, start)]

    # TODO: Process nodes and track parents
    #     while pq:
    #         current_dist, node = heapq.heappop(pq)
    #
    #         if current_dist > distances[node]:
    #             continue
    #
    #         for neighbor, weight in graph[node]:
    #             distance = current_dist + weight
    #
    #             if distance < distances[neighbor]:
    #                 distances[neighbor] = distance
    #                 parents[neighbor] = node  # Track parent
    #                 heapq.heappush(pq, (distance, neighbor))

    # TODO: Return distances and parents
    #     return distances, parents

    pass


def reconstruct_path(parents, start, end):
    """
    Reconstruct path from start to end using parent pointers.

    Args:
        parents: dict {node: parent_node}
        start: start node
        end: end node

    Returns:
        path from start to end, or None if no path exists
    """
    # TODO: Check if path exists
    #     if parents[end] is None and end != start:
    #         return None

    # TODO: Build path by following parent pointers
    #     path = []
    #     current = end
    #     while current is not None:
    #         path.append(current)
    #         current = parents[current]

    # TODO: Reverse to get start → end
    #     return path[::-1]

    pass


def bellman_ford(edges, num_nodes, start):
    """
    Bellman-Ford algorithm - handles negative weights.

    Args:
        edges: list of (u, v, weight) tuples
        num_nodes: total number of nodes (0 to num_nodes-1)
        start: source node

    Returns:
        distances: array of shortest distances from start
        None if negative cycle detected
    """
    # TODO: Initialize distances
    #     distances = [float('inf')] * num_nodes
    #     distances[start] = 0

    # TODO: Relax all edges V-1 times
    #     for _ in range(num_nodes - 1):
    #         for u, v, weight in edges:
    #             if distances[u] != float('inf') and distances[u] + weight < distances[v]:
    #                 distances[v] = distances[u] + weight

    # TODO: Check for negative cycles (Vth iteration)
    #     for u, v, weight in edges:
    #         if distances[u] != float('inf') and distances[u] + weight < distances[v]:
    #             return None  # Negative cycle detected!

    # TODO: Return distances
    #     return distances

    pass


def bellman_ford_with_path(edges, num_nodes, start):
    """
    Bellman-Ford with path reconstruction.

    Returns:
        (distances, parents) or (None, None) if negative cycle
    """
    # TODO: Initialize distances and parents
    #     distances = [float('inf')] * num_nodes
    #     distances[start] = 0
    #     parents = [-1] * num_nodes
    #     parents[start] = None

    # TODO: Relax edges and track parents
    #     for _ in range(num_nodes - 1):
    #         for u, v, weight in edges:
    #             if distances[u] != float('inf') and distances[u] + weight < distances[v]:
    #                 distances[v] = distances[u] + weight
    #                 parents[v] = u

    # TODO: Check for negative cycles
    #     for u, v, weight in edges:
    #         if distances[u] != float('inf') and distances[u] + weight < distances[v]:
    #             return None, None

    # TODO: Return results
    #     return distances, parents

    pass


def floyd_warshall(num_nodes, edges):
    """
    Floyd-Warshall algorithm - all-pairs shortest paths.

    Args:
        num_nodes: number of nodes (0 to num_nodes-1)
        edges: list of (u, v, weight) tuples

    Returns:
        dist: 2D array where dist[i][j] = shortest distance i→j
    """
    # TODO: Initialize distance matrix
    #     INF = float('inf')
    #     dist = [[INF] * num_nodes for _ in range(num_nodes)]

    # TODO: Distance from node to itself is 0
    #     for i in range(num_nodes):
    #         dist[i][i] = 0

    # TODO: Set initial edge weights
    #     for u, v, weight in edges:
    #         dist[u][v] = weight

    # TODO: Try each node as intermediate point (k must be outer loop!)
    #     for k in range(num_nodes):
    #         for i in range(num_nodes):
    #             for j in range(num_nodes):
    #                 # Try path i→k→j
    #                 dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    # TODO: Return distance matrix
    #     return dist

    pass


def floyd_warshall_with_path(num_nodes, edges):
    """
    Floyd-Warshall with path reconstruction.

    Returns:
        (dist, next) where next[i][j] gives next node on path i→j
    """
    # TODO: Initialize distance and next matrices
    #     INF = float('inf')
    #     dist = [[INF] * num_nodes for _ in range(num_nodes)]
    #     next_node = [[None] * num_nodes for _ in range(num_nodes)]

    # TODO: Initialize diagonal and edges
    #     for i in range(num_nodes):
    #         dist[i][i] = 0
    #         next_node[i][i] = i
    #
    #     for u, v, weight in edges:
    #         dist[u][v] = weight
    #         next_node[u][v] = v

    # TODO: Floyd-Warshall with path tracking
    #     for k in range(num_nodes):
    #         for i in range(num_nodes):
    #             for j in range(num_nodes):
    #                 if dist[i][k] + dist[k][j] < dist[i][j]:
    #                     dist[i][j] = dist[i][k] + dist[k][j]
    #                     next_node[i][j] = next_node[i][k]

    # TODO: Return results
    #     return dist, next_node

    pass


def reconstruct_path_floyd(next_node, start, end):
    """
    Reconstruct path from Floyd-Warshall next matrix.

    Args:
        next_node: 2D array from floyd_warshall_with_path
        start: start node
        end: end node

    Returns:
        path from start to end, or None if no path
    """
    # TODO: Check if path exists
    #     if next_node[start][end] is None:
    #         return None

    # TODO: Build path
    #     path = [start]
    #     while start != end:
    #         start = next_node[start][end]
    #         path.append(start)

    # TODO: Return path
    #     return path

    pass


def a_star_search(graph, start, goal, heuristic):
    """
    A* search algorithm using heuristic function.

    Args:
        graph: adjacency list {node: [(neighbor, weight), ...]}
        start: start node
        goal: goal node
        heuristic: function h(node) estimating cost to goal

    Returns:
        (path, cost) or (None, inf) if no path exists
    """
    # TODO: Initialize priority queue with f-score
    #     open_set = [(heuristic(start), start)]  # (f_score, node)

    # TODO: Initialize g_scores (cost from start)
    #     g_score = {start: 0}

    # TODO: Track parents for path reconstruction
    #     came_from = {}

    # TODO: Process nodes in order of f_score
    #     while open_set:
    #         _, current = heapq.heappop(open_set)
    #
    #         # Goal reached!
    #         if current == goal:
    #             path = []
    #             while current in came_from:
    #                 path.append(current)
    #                 current = came_from[current]
    #             path.append(start)
    #             return path[::-1], g_score[goal]
    #
    #         # Explore neighbors
    #         for neighbor, weight in graph[current]:
    #             tentative_g = g_score[current] + weight
    #
    #             # Found better path to neighbor
    #             if neighbor not in g_score or tentative_g < g_score[neighbor]:
    #                 came_from[neighbor] = current
    #                 g_score[neighbor] = tentative_g
    #                 f_score = tentative_g + heuristic(neighbor)
    #                 heapq.heappush(open_set, (f_score, neighbor))

    # TODO: Return no path found
    #     return None, float('inf')

    pass


def manhattan_distance(pos1, pos2):
    """
    Manhattan distance heuristic (grid with 4 directions).

    Args:
        pos1: (x1, y1)
        pos2: (x2, y2)

    Returns:
        Manhattan distance
    """
    # TODO: Calculate |x1 - x2| + |y1 - y2|
    #     return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

    pass


def euclidean_distance(pos1, pos2):
    """
    Euclidean distance heuristic.

    Args:
        pos1: (x1, y1)
        pos2: (x2, y2)

    Returns:
        Euclidean distance
    """
    # TODO: Calculate sqrt((x1-x2)² + (y1-y2)²)
    #     return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)**0.5

    pass


def dijkstra_with_k_stops(graph, start, end, k):
    """
    Modified Dijkstra: shortest path with at most k stops.

    Args:
        graph: adjacency list
        start: start node
        end: end node
        k: maximum number of stops allowed

    Returns:
        minimum cost, or -1 if no valid path
    """
    # TODO: State: (cost, node, stops_used)
    #     pq = [(0, start, 0)]
    #     visited = {}  # (node, stops): cost

    # TODO: Process states
    #     while pq:
    #         cost, node, stops = heapq.heappop(pq)
    #
    #         # Reached destination
    #         if node == end:
    #             return cost
    #
    #         # Too many stops
    #         if stops > k:
    #             continue
    #
    #         # Skip if we've seen better state
    #         state = (node, stops)
    #         if state in visited and visited[state] <= cost:
    #             continue
    #         visited[state] = cost
    #
    #         # Explore neighbors
    #         for neighbor, weight in graph[node]:
    #             new_cost = cost + weight
    #             new_stops = stops + 1
    #             heapq.heappush(pq, (new_cost, neighbor, new_stops))

    # TODO: Return -1 if no path found
    #     return -1

    pass


def grid_shortest_path_weighted(grid):
    """
    Shortest path in weighted grid from top-left to bottom-right.

    Args:
        grid: 2D array where grid[i][j] = cost to enter cell

    Returns:
        minimum cost to reach bottom-right
    """
    # TODO: Initialize dimensions
    #     m, n = len(grid), len(grid[0])

    # TODO: Dijkstra on grid
    #     pq = [(grid[0][0], 0, 0)]  # (cost, row, col)
    #     dist = [[float('inf')] * n for _ in range(m)]
    #     dist[0][0] = grid[0][0]

    # TODO: Define 4 directions
    #     directions = [(0,1), (1,0), (0,-1), (-1,0)]

    # TODO: Process cells
    #     while pq:
    #         cost, r, c = heapq.heappop(pq)
    #
    #         # Reached destination
    #         if r == m-1 and c == n-1:
    #             return cost
    #
    #         # Skip if better path known
    #         if cost > dist[r][c]:
    #             continue
    #
    #         # Try all 4 directions
    #         for dr, dc in directions:
    #             nr, nc = r + dr, c + dc
    #             if 0 <= nr < m and 0 <= nc < n:
    #                 new_cost = cost + grid[nr][nc]
    #                 if new_cost < dist[nr][nc]:
    #                     dist[nr][nc] = new_cost
    #                     heapq.heappush(pq, (new_cost, nr, nc))

    # TODO: Return result
    #     return dist[m-1][n-1]

    pass


def grid_shortest_path_unweighted(grid):
    """
    Shortest path in unweighted grid (BFS, not Dijkstra).

    Args:
        grid: 2D array where 0=free, 1=blocked

    Returns:
        minimum steps to reach bottom-right, or -1 if blocked
    """
    # TODO: Use BFS for unweighted grid
    #     from collections import deque
    #
    #     m, n = len(grid), len(grid[0])
    #
    #     # Check if start or end blocked
    #     if grid[0][0] == 1 or grid[m-1][n-1] == 1:
    #         return -1
    #
    #     queue = deque([(0, 0, 0)])  # (row, col, steps)
    #     visited = set([(0, 0)])
    #     directions = [(0,1), (1,0), (0,-1), (-1,0)]
    #
    #     while queue:
    #         r, c, steps = queue.popleft()
    #
    #         if r == m-1 and c == n-1:
    #             return steps
    #
    #         for dr, dc in directions:
    #             nr, nc = r + dr, c + dc
    #             if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 0 and (nr, nc) not in visited:
    #                 visited.add((nr, nc))
    #                 queue.append((nr, nc, steps + 1))

    # TODO: Return -1 if no path
    #     return -1

    pass


def max_probability_path(n, edges, start, end):
    """
    Find path with maximum probability (product of edge probabilities).

    Args:
        n: number of nodes (0 to n-1)
        edges: list of (u, v, probability) tuples
        start: start node
        end: end node

    Returns:
        maximum probability to reach end from start
    """
    # TODO: Build graph
    #     graph = defaultdict(list)
    #     for u, v, prob in edges:
    #         graph[u].append((v, prob))
    #         graph[v].append((u, prob))

    # TODO: Use max-heap (negate probabilities)
    #     pq = [(-1.0, start)]  # (-probability, node)
    #     probs = [0.0] * n
    #     probs[start] = 1.0

    # TODO: Process nodes
    #     while pq:
    #         prob, node = heapq.heappop(pq)
    #         prob = -prob  # Convert back to positive
    #
    #         if node == end:
    #             return prob
    #
    #         if prob < probs[node]:
    #             continue
    #
    #         for neighbor, edge_prob in graph[node]:
    #             new_prob = prob * edge_prob
    #             if new_prob > probs[neighbor]:
    #                 probs[neighbor] = new_prob
    #                 heapq.heappush(pq, (-new_prob, neighbor))

    # TODO: Return 0 if no path
    #     return 0.0

    pass


def multi_source_dijkstra(graph, sources):
    """
    Shortest paths from any of multiple sources.

    Args:
        graph: adjacency list
        sources: list of source nodes

    Returns:
        distances from nearest source to each node
    """
    # TODO: Initialize distances
    #     dist = {node: float('inf') for node in graph}
    #     pq = []

    # TODO: Initialize all sources with distance 0
    #     for source in sources:
    #         dist[source] = 0
    #         heapq.heappush(pq, (0, source))

    # TODO: Standard Dijkstra
    #     while pq:
    #         d, node = heapq.heappop(pq)
    #
    #         if d > dist[node]:
    #             continue
    #
    #         for neighbor, weight in graph[node]:
    #             new_dist = d + weight
    #             if new_dist < dist[neighbor]:
    #                 dist[neighbor] = new_dist
    #                 heapq.heappush(pq, (new_dist, neighbor))

    # TODO: Return distances
    #     return dist

    pass


def min_max_path(graph, start, end):
    """
    Find path where maximum edge weight is minimized.

    Args:
        graph: adjacency list with weights
        start: start node
        end: end node

    Returns:
        minimum of maximum edge weights on any path
    """
    # TODO: State: (max_edge_so_far, node)
    #     pq = [(0, start)]
    #     min_max = {node: float('inf') for node in graph}
    #     min_max[start] = 0

    # TODO: Process nodes
    #     while pq:
    #         max_edge, node = heapq.heappop(pq)
    #
    #         if node == end:
    #             return max_edge
    #
    #         if max_edge > min_max[node]:
    #             continue
    #
    #         for neighbor, weight in graph[node]:
    #             # Maximum edge on this path
    #             new_max = max(max_edge, weight)
    #
    #             if new_max < min_max[neighbor]:
    #                 min_max[neighbor] = new_max
    #                 heapq.heappush(pq, (new_max, neighbor))

    # TODO: Return result
    #     return min_max[end]

    pass


# Helper functions

def build_graph_from_edges(edges, directed=False):
    """
    Build adjacency list from edge list.

    Args:
        edges: list of (u, v, weight) tuples
        directed: whether graph is directed

    Returns:
        adjacency list {node: [(neighbor, weight), ...]}
    """
    # TODO: Build graph
    #     graph = defaultdict(list)
    #     for u, v, weight in edges:
    #         graph[u].append((v, weight))
    #         if not directed:
    #             graph[v].append((u, weight))
    #     return dict(graph)

    pass


def has_negative_cycle(num_nodes, edges):
    """
    Check if graph has negative cycle using Bellman-Ford.

    Args:
        num_nodes: number of nodes
        edges: list of (u, v, weight) tuples

    Returns:
        True if negative cycle exists
    """
    # TODO: Use Bellman-Ford from node 0
    #     result = bellman_ford(edges, num_nodes, 0)
    #     return result is None

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Dijkstra's algorithm
    graph1 = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: []
    }
    dist1 = dijkstra(graph1, 0)
    assert dist1 == {0: 0, 1: 3, 2: 1, 3: 4}
    print("✓ Test 1: Dijkstra → {0:0, 1:3, 2:1, 3:4}")

    # Test 2: Dijkstra with path reconstruction
    dist2, parents2 = dijkstra_with_path(graph1, 0)
    path2 = reconstruct_path(parents2, 0, 3)
    assert path2 == [0, 2, 1, 3]
    print("✓ Test 2: Dijkstra path 0→3 → [0, 2, 1, 3]")

    # Test 3: Bellman-Ford (no negative cycle)
    edges3 = [(0, 1, 4), (0, 2, 1), (1, 3, 1), (2, 1, 2), (2, 3, 5)]
    dist3 = bellman_ford(edges3, 4, 0)
    assert dist3 == [0, 3, 1, 4]
    print("✓ Test 3: Bellman-Ford → [0, 3, 1, 4]")

    # Test 4: Bellman-Ford with negative weights
    edges4 = [(0, 1, 5), (1, 2, -3), (0, 2, 2)]
    dist4 = bellman_ford(edges4, 3, 0)
    assert dist4 == [0, 5, 2]
    print("✓ Test 4: Bellman-Ford (negative weights) → [0, 5, 2]")

    # Test 5: Bellman-Ford with negative cycle
    edges5 = [(0, 1, 1), (1, 2, -3), (2, 0, 1)]
    dist5 = bellman_ford(edges5, 3, 0)
    assert dist5 is None
    print("✓ Test 5: Bellman-Ford detects negative cycle → None")

    # Test 6: Floyd-Warshall
    edges6 = [(0, 1, 3), (1, 2, 1), (0, 2, 7), (2, 3, 2), (1, 3, 5)]
    dist6 = floyd_warshall(4, edges6)
    assert dist6[0][3] == 6  # 0→1→2→3 = 3+1+2 = 6
    assert dist6[0][2] == 4  # 0→1→2 = 3+1 = 4
    print("✓ Test 6: Floyd-Warshall → dist[0][3]=6, dist[0][2]=4")

    # Test 7: A* search
    graph7 = {
        (0,0): [((0,1), 1), ((1,0), 1)],
        (0,1): [((0,0), 1), ((1,1), 1)],
        (1,0): [((0,0), 1), ((1,1), 1)],
        (1,1): [((0,1), 1), ((1,0), 1)]
    }
    heuristic7 = lambda pos: manhattan_distance(pos, (1, 1))
    path7, cost7 = a_star_search(graph7, (0,0), (1,1), heuristic7)
    assert cost7 == 2
    print("✓ Test 7: A* search → cost=2")

    # Test 8: Modified Dijkstra with K stops
    graph8 = {
        0: [(1, 100), (2, 500)],
        1: [(2, 100)],
        2: []
    }
    cost8 = dijkstra_with_k_stops(graph8, 0, 2, 1)
    assert cost8 == 200  # 0→1→2 with 1 stop
    print("✓ Test 8: Dijkstra with K stops → cost=200")

    # Test 9: Grid shortest path (weighted)
    grid9 = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    cost9 = grid_shortest_path_weighted(grid9)
    assert cost9 == 7  # 1→3→1→1→1 or 1→1→1→2→1
    print("✓ Test 9: Grid shortest path (weighted) → cost=7")

    # Test 10: Grid shortest path (unweighted)
    grid10 = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    steps10 = grid_shortest_path_unweighted(grid10)
    assert steps10 == 4  # Must go around obstacle
    print("✓ Test 10: Grid shortest path (unweighted) → 4 steps")

    # Test 11: Maximum probability
    edges11 = [(0, 1, 0.5), (1, 2, 0.5), (0, 2, 0.2)]
    prob11 = max_probability_path(3, edges11, 0, 2)
    assert abs(prob11 - 0.25) < 0.01  # 0.5 * 0.5 = 0.25
    print("✓ Test 11: Maximum probability → 0.25")

    # Test 12: Multi-source Dijkstra
    graph12 = {
        0: [(1, 1), (2, 4)],
        1: [(2, 2)],
        2: [(3, 1)],
        3: []
    }
    dist12 = multi_source_dijkstra(graph12, [0, 3])
    assert dist12[2] == 3  # From 0: 4, From 3: 1, min=1 (backwards)
    print("✓ Test 12: Multi-source Dijkstra")

    # Test 13: Empty graph
    graph13 = {0: []}
    dist13 = dijkstra(graph13, 0)
    assert dist13 == {0: 0}
    print("✓ Test 13: Empty graph")

    # Test 14: Disconnected graph
    graph14 = {
        0: [(1, 1)],
        1: [],
        2: [(3, 1)],
        3: []
    }
    dist14 = dijkstra(graph14, 0)
    assert dist14[2] == float('inf')  # Can't reach node 2
    print("✓ Test 14: Disconnected graph")

    # Test 15: Min-max path
    graph15 = {
        0: [(1, 5), (2, 10)],
        1: [(3, 3)],
        2: [(3, 2)],
        3: []
    }
    min_max15 = min_max_path(graph15, 0, 3)
    assert min_max15 == 10  # Path 0→2→3 has max edge 10
    print("✓ Test 15: Min-max path → 10")

    # Test 16: Large graph (Dijkstra)
    import random
    large_graph = defaultdict(list)
    for i in range(100):
        for j in range(3):  # Each node connects to 3 others
            neighbor = random.randint(0, 99)
            weight = random.randint(1, 10)
            large_graph[i].append((neighbor, weight))
    dist16 = dijkstra(dict(large_graph), 0)
    assert len(dist16) == 100
    print("✓ Test 16: Large graph (100 nodes)")

    # Test 17: Floyd-Warshall with path reconstruction
    edges17 = [(0, 1, 5), (1, 2, 3), (0, 2, 10)]
    dist17, next17 = floyd_warshall_with_path(3, edges17)
    path17 = reconstruct_path_floyd(next17, 0, 2)
    assert path17 == [0, 1, 2]
    assert dist17[0][2] == 8
    print("✓ Test 17: Floyd-Warshall path reconstruction")

    # Test 18: Manhattan distance
    dist18 = manhattan_distance((0, 0), (3, 4))
    assert dist18 == 7  # |3-0| + |4-0| = 7
    print("✓ Test 18: Manhattan distance → 7")

    # Test 19: Euclidean distance
    dist19 = euclidean_distance((0, 0), (3, 4))
    assert abs(dist19 - 5.0) < 0.01  # sqrt(9 + 16) = 5
    print("✓ Test 19: Euclidean distance → 5.0")

    # Test 20: Build graph from edges
    edges20 = [(0, 1, 5), (1, 2, 3)]
    graph20 = build_graph_from_edges(edges20, directed=False)
    assert (1, 5) in graph20[0] and (0, 5) in graph20[1]
    print("✓ Test 20: Build undirected graph")

    print("\nAll tests passed! 🎉")
