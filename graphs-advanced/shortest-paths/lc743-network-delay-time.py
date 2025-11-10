"""
LC 743 - Network Delay Time
Difficulty: Medium
Topics: Graph, Shortest Path, Dijkstra, Heap
LeetCode 75: Yes (Fundamental graph algorithm)

You are given a network of n nodes, labeled from 1 to n. You are also given times,
a list of travel times as directed edges times[i] = (ui, vi, wi), where ui is the
source node, vi is the target node, and wi is the time it takes for a signal to
travel from source to target.

We will send a signal from a given node k. Return the minimum time it takes for all
the n nodes to receive the signal. If it is impossible for all nodes to receive the
signal, return -1.

Example 1:
Input: times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2
Output: 2
Explanation: Signal sent from node 2 reaches nodes 1 and 3 in 1 time unit.
Then from node 3, it reaches node 4 in 1 time unit. Total time = 2.

Example 2:
Input: times = [[1,2,1]], n = 2, k = 1
Output: 1

Example 3:
Input: times = [[1,2,1]], n = 2, k = 2
Output: -1
Explanation: Node 2 cannot reach node 1, so not all nodes receive signal.

Constraints:
- 1 <= k <= n <= 100
- 1 <= times.length <= 6000
- times[i].length == 3
- 1 <= ui, vi <= n
- ui != vi
- 0 <= wi <= 100
- All the pairs (ui, vi) are unique (no duplicate edges)

Interview Context:
- Classic Dijkstra's algorithm application
- Tests understanding of single-source shortest path
- Common follow-up: "What if we need paths to all nodes?" (use Floyd-Warshall)
- Real-world application: network latency, packet routing
- Key insight: "time for all nodes" = maximum of all shortest paths
"""

import heapq
from collections import defaultdict
from typing import List


def networkDelayTime(times: List[List[int]], n: int, k: int) -> int:
    """
    Find minimum time for signal to reach all nodes using Dijkstra's algorithm.

    Time: O((E + V) log V) where E = edges, V = nodes
          - Each edge processed once: O(E log V) for heap operations
          - Each node processed once: O(V log V) for heap operations
          - Total: O((E + V) log V)

    Space: O(E + V)
           - Adjacency list: O(E) to store all edges
           - Priority queue: O(V) in worst case
           - Distances dict: O(V)
           - Total: O(E + V)

    Approach:
    1. Build adjacency list representation of graph
    2. Use Dijkstra to find shortest paths from source k to all nodes
    3. Return max of all shortest paths (time for slowest node)
    4. If any node unreachable, return -1

    Key insight: Signal travels in parallel to all nodes, so total time
    is determined by the node that takes longest to reach (max distance).
    """
    # Build adjacency list: node -> [(neighbor, weight), ...]
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    # Dijkstra's algorithm
    # Priority queue: (distance, node)
    pq = [(0, k)]  # Start from node k with distance 0

    # Track shortest distances to each node
    distances = {}

    while pq:
        time, node = heapq.heappop(pq)

        # Skip if we've already found a better path to this node
        if node in distances:
            continue

        # Record shortest distance to this node
        distances[node] = time

        # Explore neighbors
        for neighbor, weight in graph[node]:
            if neighbor not in distances:
                heapq.heappush(pq, (time + weight, neighbor))

    # Check if all nodes are reachable
    if len(distances) != n:
        return -1

    # Return max time (time for signal to reach all nodes)
    return max(distances.values())


def networkDelayTime_verbose(times: List[List[int]], n: int, k: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    Shows exactly how Dijkstra's algorithm explores the graph.
    """
    print("=" * 70)
    print("Network Delay Time - Dijkstra's Algorithm Walkthrough")
    print("=" * 70)
    print(f"Network: {n} nodes, Start: node {k}")
    print(f"Edges: {times}")
    print()

    # Build graph
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    print("Adjacency List:")
    for node in sorted(graph.keys()):
        neighbors = ', '.join(f"{v}(weight={w})" for v, w in graph[node])
        print(f"  Node {node} → [{neighbors}]")
    print()

    # Dijkstra's algorithm with logging
    pq = [(0, k)]
    distances = {}
    step = 0

    print("Dijkstra's Algorithm Execution:")
    print("-" * 70)

    while pq:
        step += 1
        time, node = heapq.heappop(pq)

        print(f"\nStep {step}:")
        print(f"  Popped: (time={time}, node={node})")

        if node in distances:
            print(f"  ✗ Already visited node {node} with better time {distances[node]}")
            continue

        distances[node] = time
        print(f"  ✓ First visit to node {node}, distance = {time}")

        # Show current state
        print(f"  Visited nodes: {dict(sorted(distances.items()))}")

        # Explore neighbors
        if graph[node]:
            print(f"  Exploring neighbors of node {node}:")
            for neighbor, weight in graph[node]:
                if neighbor not in distances:
                    new_time = time + weight
                    heapq.heappush(pq, (new_time, neighbor))
                    print(f"    → Node {neighbor}: time={time} + weight={weight} = {new_time} (added to queue)")
                else:
                    print(f"    → Node {neighbor}: already visited (time={distances[neighbor]})")
        else:
            print(f"  Node {node} has no outgoing edges")

        print(f"  Priority Queue: {sorted(pq)}")

    print("\n" + "=" * 70)
    print("Final Results:")
    print("=" * 70)
    print(f"Nodes reached: {len(distances)} out of {n}")
    print(f"Shortest distances: {dict(sorted(distances.items()))}")

    if len(distances) != n:
        unreached = set(range(1, n + 1)) - set(distances.keys())
        print(f"❌ Unreachable nodes: {sorted(unreached)}")
        print(f"Result: -1 (not all nodes can be reached)")
        return -1

    max_time = max(distances.values())
    slowest_node = [node for node, dist in distances.items() if dist == max_time][0]
    print(f"✓ All nodes reached!")
    print(f"Slowest node: {slowest_node} with time = {max_time}")
    print(f"Result: {max_time} (minimum time for all nodes to receive signal)")
    return max_time


def networkDelayTime_bellman_ford(times: List[List[int]], n: int, k: int) -> int:
    """
    Alternative solution using Bellman-Ford algorithm.

    Time: O(V · E) - must relax all edges V-1 times
    Space: O(V) - distances array only

    Note: Bellman-Ford is slower than Dijkstra for this problem since
    all weights are non-negative. However, it's more versatile as it
    can handle negative weights (though not relevant for network delays).

    Use Bellman-Ford when:
    - Graph has negative weights
    - Need to detect negative cycles
    - Graph is dense (E ≈ V²)
    - Simplicity preferred over performance
    """
    # Initialize distances
    distances = [float('inf')] * (n + 1)  # 1-indexed
    distances[k] = 0

    # Relax all edges n-1 times
    for _ in range(n - 1):
        for u, v, w in times:
            if distances[u] != float('inf'):
                distances[v] = min(distances[v], distances[u] + w)

    # Check if all nodes reachable
    max_time = 0
    for i in range(1, n + 1):
        if distances[i] == float('inf'):
            return -1
        max_time = max(max_time, distances[i])

    return max_time


# Test cases
if __name__ == "__main__":
    print("Testing Network Delay Time:")
    print("=" * 70)

    # Test 1: Example 1 - tree structure
    times1 = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
    n1, k1 = 4, 2
    result1 = networkDelayTime(times1, n1, k1)
    assert result1 == 2
    print("✓ Test 1: Tree structure → 2")

    # Test 2: Example 2 - single edge
    times2 = [[1, 2, 1]]
    n2, k2 = 2, 1
    result2 = networkDelayTime(times2, n2, k2)
    assert result2 == 1
    print("✓ Test 2: Single edge → 1")

    # Test 3: Example 3 - unreachable node
    times3 = [[1, 2, 1]]
    n3, k3 = 2, 2
    result3 = networkDelayTime(times3, n3, k3)
    assert result3 == -1
    print("✓ Test 3: Unreachable node → -1")

    # Test 4: Complete graph
    times4 = [[1, 2, 1], [1, 3, 4], [2, 3, 2], [3, 4, 1]]
    n4, k4 = 4, 1
    result4 = networkDelayTime(times4, n4, k4)
    assert result4 == 4
    print("✓ Test 4: Complete graph → 4")

    # Test 5: Single node
    times5 = []
    n5, k5 = 1, 1
    result5 = networkDelayTime(times5, n5, k5)
    assert result5 == 0
    print("✓ Test 5: Single node → 0")

    # Test 6: Parallel edges (different weights)
    times6 = [[1, 2, 1], [1, 3, 2], [2, 4, 3], [3, 4, 1]]
    n6, k6 = 4, 1
    result6 = networkDelayTime(times6, n6, k6)
    assert result6 == 4
    print("✓ Test 6: Parallel paths → 4")

    # Test 7: All nodes directly connected to source
    times7 = [[1, 2, 5], [1, 3, 3], [1, 4, 8]]
    n7, k7 = 4, 1
    result7 = networkDelayTime(times7, n7, k7)
    assert result7 == 8
    print("✓ Test 7: Star graph → 8 (max direct edge)")

    # Test 8: Long chain
    times8 = [[1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1]]
    n8, k8 = 5, 1
    result8 = networkDelayTime(times8, n8, k8)
    assert result8 == 4
    print("✓ Test 8: Chain graph → 4")

    # Test 9: Disconnected components
    times9 = [[1, 2, 1], [3, 4, 1]]
    n9, k9 = 4, 1
    result9 = networkDelayTime(times9, n9, k9)
    assert result9 == -1
    print("✓ Test 9: Disconnected graph → -1")

    # Test 10: Cycle with multiple paths
    times10 = [[1, 2, 1], [2, 3, 2], [3, 1, 3], [1, 3, 4]]
    n10, k10 = 3, 1
    result10 = networkDelayTime(times10, n10, k10)
    assert result10 == 3
    print("✓ Test 10: Cycle with shortcuts → 3")

    # Test 11: Bellman-Ford comparison
    times11 = [[1, 2, 1], [2, 3, 2], [1, 3, 5]]
    n11, k11 = 3, 1
    result_dijkstra = networkDelayTime(times11, n11, k11)
    result_bellman = networkDelayTime_bellman_ford(times11, n11, k11)
    assert result_dijkstra == result_bellman == 3
    print("✓ Test 11: Dijkstra vs Bellman-Ford → both give 3")

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH")
    print("=" * 70)

    # Detailed walkthrough of Example 1
    times_demo = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
    n_demo, k_demo = 4, 2
    networkDelayTime_verbose(times_demo, n_demo, k_demo)

    print("\n" + "=" * 70)
    print("Algorithm Analysis:")
    print("=" * 70)

    print("\n1. Why Dijkstra's Algorithm?")
    print("-" * 70)
    print("✓ Optimal for single-source shortest path with non-negative weights")
    print("✓ Time complexity: O((E + V) log V) - efficient with heap")
    print("✓ Guaranteed to find shortest paths in one pass")
    print("✓ No negative weights in network delays (time ≥ 0)")
    print()
    print("Alternative: Bellman-Ford")
    print("  • Time: O(V·E) - slower for this problem")
    print("  • Use only if negative weights possible")
    print("  • Can detect negative cycles")

    print("\n2. Key Algorithmic Insights:")
    print("-" * 70)
    print("a) Signal Propagation vs Shortest Path:")
    print("   • Signal travels in PARALLEL to all reachable nodes")
    print("   • Total time = MAX of all individual shortest paths")
    print("   • NOT sum of paths (common mistake!)")
    print()
    print("b) Why Priority Queue?")
    print("   • Always process closest unvisited node first")
    print("   • Guarantees we find shortest path on first visit")
    print("   • No need to revisit nodes (skip if already in distances)")
    print()
    print("c) Graph Representation:")
    print("   • Adjacency list: efficient for sparse graphs")
    print("   • Space: O(E) vs O(V²) for adjacency matrix")
    print("   • Typical networks are sparse (E << V²)")

    print("\n3. Time Complexity Breakdown:")
    print("-" * 70)
    print("Building adjacency list: O(E)")
    print("Dijkstra's algorithm:")
    print("  • Each node added to heap once: O(V log V)")
    print("  • Each edge explored once: O(E log V)")
    print("  • Total: O((E + V) log V)")
    print("Finding max distance: O(V)")
    print()
    print("Overall: O((E + V) log V)")
    print()
    print("Space Complexity:")
    print("  • Adjacency list: O(E)")
    print("  • Priority queue: O(V) worst case")
    print("  • Distances dict: O(V)")
    print("  • Total: O(E + V)")

    print("\n4. Common Edge Cases:")
    print("-" * 70)
    print("✓ Single node (n=1): return 0")
    print("✓ Disconnected graph: return -1")
    print("✓ Start node unreachable to some nodes: return -1")
    print("✓ All nodes directly connected: return max direct edge")
    print("✓ Long chain: sum of edges in chain")
    print("✓ Multiple paths to same node: shortest one wins")

    print("\n5. Common Mistakes:")
    print("-" * 70)
    print("❌ Using sum instead of max of distances")
    print("   Wrong: return sum(distances.values())")
    print("   ✓ Right: return max(distances.values())")
    print()
    print("❌ Not checking if all nodes reachable")
    print("   Wrong: return max(distances.values()) without checking len")
    print("   ✓ Right: if len(distances) != n: return -1")
    print()
    print("❌ Not handling already-visited nodes in priority queue")
    print("   Wrong: process all items from pq even if visited")
    print("   ✓ Right: if node in distances: continue")
    print()
    print("❌ Using 0-indexed nodes when problem uses 1-indexed")
    print("   Wrong: range(n) for 1-indexed problem")
    print("   ✓ Right: nodes labeled 1 to n, use directly")

    print("\n6. Optimization Techniques:")
    print("-" * 70)
    print("a) Early termination:")
    print("   • Could exit when len(distances) == n")
    print("   • But finding max still requires O(V) scan")
    print("   • Usually not worth the extra check")
    print()
    print("b) Visited set vs distances dict:")
    print("   • Using 'node in distances' serves dual purpose")
    print("   • Both marks visited AND stores distance")
    print("   • More memory efficient than separate visited set")
    print()
    print("c) Heap optimization:")
    print("   • Python heapq is min-heap by default (perfect!)")
    print("   • Always pop smallest distance first")
    print("   • For max-heap, negate values")

    print("\n7. Interview Tips:")
    print("-" * 70)
    print("• Start by clarifying node indexing (0 or 1-based)")
    print("• Draw the graph for small examples")
    print("• Mention why Dijkstra over Bellman-Ford (non-negative weights)")
    print("• Explain the 'max distance' insight clearly")
    print("• Walk through priority queue operations step-by-step")
    print("• Test with disconnected graph case")
    print("• Discuss time/space complexity trade-offs")

    print("\n8. Follow-up Questions:")
    print("-" * 70)
    print("Q: What if we need shortest paths between ALL pairs of nodes?")
    print("A: Use Floyd-Warshall (O(V³)) or run Dijkstra from each node (O(V(E+V)logV))")
    print()
    print("Q: What if network delays can be negative?")
    print("A: Use Bellman-Ford instead (O(V·E)), can handle negatives")
    print()
    print("Q: How would you handle real-time network monitoring?")
    print("A: Incremental algorithms, caching, preprocessing for common queries")
    print()
    print("Q: What if we want the k shortest paths instead of just shortest?")
    print("A: Yen's algorithm or modified Dijkstra with k-shortest paths")
    print()
    print("Q: How to minimize maximum delay (min-max problem)?")
    print("A: Binary search on delay + modified Dijkstra/DFS")

    print("\n9. Related Problems:")
    print("-" * 70)
    print("• LC 787: Cheapest Flights Within K Stops (Dijkstra with constraints)")
    print("• LC 1514: Path with Maximum Probability (modified cost function)")
    print("• LC 1631: Path With Minimum Effort (min-max path)")
    print("• LC 1334: Find City With Smallest Number of Neighbors (threshold)")
    print("• LC 778: Swim in Rising Water (binary search + pathfinding)")

    print("\n" + "=" * 70)
    print("Comparison: Dijkstra vs Other Algorithms")
    print("=" * 70)
    print("| Algorithm       | Time       | Space | Handles Neg? | Use Case                |")
    print("|-----------------|------------|-------|--------------|-------------------------|")
    print("| Dijkstra        | O(E log V) | O(V)  | No           | Non-neg weights (BEST)  |")
    print("| Bellman-Ford    | O(V·E)     | O(V)  | Yes          | Neg weights, detection  |")
    print("| Floyd-Warshall  | O(V³)      | O(V²) | Yes          | All-pairs shortest path |")
    print("| BFS             | O(V+E)     | O(V)  | N/A          | Unweighted graphs only  |")
    print()
    print("For this problem: Dijkstra is optimal! ✓")

    print("\n" + "=" * 70)
    print("Visual Example - How Dijkstra Works:")
    print("=" * 70)
    print("""
Graph: times = [[2,1,1],[2,3,1],[3,4,1]], n=4, k=2

      1
      ↑
      | 1
      |
  k→  2 ──1──→ 3 ──1──→ 4

Step-by-step:
1. Start: distances = {2: 0}, queue = [(0, 2)]
2. Pop (0, 2): Visit neighbors 1 and 3
   - Node 1: distance = 0 + 1 = 1, add (1, 1) to queue
   - Node 3: distance = 0 + 1 = 1, add (1, 3) to queue
   distances = {2: 0}, queue = [(1, 1), (1, 3)]

3. Pop (1, 1): No neighbors, mark visited
   distances = {2: 0, 1: 1}, queue = [(1, 3)]

4. Pop (1, 3): Visit neighbor 4
   - Node 4: distance = 1 + 1 = 2, add (2, 4) to queue
   distances = {2: 0, 1: 1, 3: 1}, queue = [(2, 4)]

5. Pop (2, 4): No neighbors, mark visited
   distances = {2: 0, 1: 1, 3: 1, 4: 2}, queue = []

Result: max(0, 1, 1, 2) = 2 ✓
All nodes reached! Signal takes 2 time units.
""")

    print("=" * 70)
    print("All tests passed! 🎉")
    print("=" * 70)
