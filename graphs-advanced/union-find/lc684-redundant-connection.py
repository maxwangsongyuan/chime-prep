"""
LC 684 - Redundant Connection
Difficulty: Medium
Topics: Union-Find, Graph, Tree
LeetCode 75: No (but very common in interviews)

In this problem, a tree is an undirected graph that is connected and has no cycles.
You are given a graph that started as a tree with n nodes labeled from 1 to n,
with one additional edge added. The added edge has two different vertices chosen
from 1 to n, and was not an edge that already existed. The graph is represented
as an array edges of length n where edges[i] = [ai, bi] indicates that there is
an edge between nodes ai and bi in the graph.

Return an edge that can be removed so that the resulting graph is a tree of n nodes.
If there are multiple answers, return the answer that occurs last in the input.

Example 1:
Input: edges = [[1,2],[1,3],[2,3]]
Output: [2,3]
Explanation: Tree can be: 1-2, 1-3 (removing 2-3)

Example 2:
Input: edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]
Output: [1,4]
Explanation: This creates a cycle 1-2-3-4-1

Constraints:
- n == edges.length
- 3 <= n <= 1000
- edges[i].length == 2
- 1 <= ai < bi <= n
- ai != bi
- There are no repeated edges
- The given graph is connected

Interview Context:
- Classic Union-Find application for cycle detection
- Tests understanding of when to detect cycles vs when to create unions
- Shows difference between directed and undirected cycle detection
- Common follow-up: "What if we want to find ALL redundant edges?"
- Key insight: First edge that creates a cycle is the redundant one
"""


class UnionFind:
    def __init__(self, n):
        """
        Initialize Union-Find with n elements (1 to n).

        Time: O(n)
        Space: O(n)
        """
        # Note: Using n+1 size to handle 1-indexed nodes
        self.parent = list(range(n + 1))
        self.rank = [0] * (n + 1)

    def find(self, x):
        """
        Find root of x with path compression.

        Time: O(α(n)) amortized
        Space: O(α(n)) for recursion stack
        """
        if self.parent[x] != x:
            # Path compression: make x point directly to root
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        """
        Union sets containing x and y.

        Returns:
            False if x and y already in same set (would create cycle)
            True if successfully merged

        Time: O(α(n)) amortized
        """
        root_x = self.find(x)
        root_y = self.find(y)

        # Already in same set - adding this edge would create a cycle!
        if root_x == root_y:
            return False

        # Union by rank - attach smaller tree under larger
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True


def findRedundantConnection(edges):
    """
    Find redundant edge using Union-Find cycle detection.

    Time: O(n · α(n)) where n is number of edges
          ≈ O(n) since α(n) ≈ 1 for practical n
    Space: O(n) for Union-Find data structure

    Approach:
    1. Process edges in order they appear
    2. For each edge, try to union the two nodes
    3. If union fails (nodes already connected), this edge creates a cycle
    4. Return the first edge that creates a cycle

    Key insight:
    - A tree with n nodes has exactly n-1 edges
    - Adding one more edge (the nth edge) MUST create a cycle
    - We want to find which edge completes the cycle
    """
    n = len(edges)
    uf = UnionFind(n)

    for u, v in edges:
        # If u and v already connected, adding this edge creates cycle
        if not uf.union(u, v):
            return [u, v]

    # Should never reach here based on problem constraints
    return []


def findRedundantConnection_verbose(edges):
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 60)
    print("Finding Redundant Connection - Detailed Walkthrough")
    print("=" * 60)
    print(f"Input edges: {edges}")
    print(f"Number of nodes: {len(edges)}")
    print("\nProcessing edges in order:")
    print("-" * 60)

    n = len(edges)
    uf = UnionFind(n)

    # Helper to show current state
    def show_state():
        """Display current parent array and components."""
        print(f"  Parent array: {uf.parent[1:n+1]}")
        # Group nodes by root
        from collections import defaultdict
        components = defaultdict(list)
        for node in range(1, n + 1):
            root = uf.find(node)
            components[root].append(node)
        print(f"  Components: {list(components.values())}")

    for i, (u, v) in enumerate(edges, 1):
        print(f"\nStep {i}: Processing edge [{u}, {v}]")

        # Find roots before union
        root_u = uf.find(u)
        root_v = uf.find(v)

        print(f"  Node {u} root: {root_u}")
        print(f"  Node {v} root: {root_v}")

        # Check if already connected
        if root_u == root_v:
            print(f"  ⚠️  CYCLE DETECTED! Nodes {u} and {v} already connected.")
            print(f"  ✓ This is the redundant edge: [{u}, {v}]")
            show_state()
            print("\n" + "=" * 60)
            print(f"Result: Redundant edge is [{u}, {v}]")
            print("=" * 60)
            return [u, v]

        # Union the sets
        print(f"  ✓ Connecting {u} and {v} (merging components)")
        uf.union(u, v)
        show_state()

    print("\n" + "=" * 60)
    print("No redundant edge found (shouldn't happen)")
    print("=" * 60)
    return []


def findRedundantConnection_iterative_find(edges):
    """
    Alternative implementation with iterative find (no recursion).

    Useful for very large inputs to avoid recursion stack overflow.
    """
    n = len(edges)
    parent = list(range(n + 1))
    rank = [0] * (n + 1)

    def find_iterative(x):
        """Iterative find with path compression."""
        # Find root
        root = x
        while parent[root] != root:
            root = parent[root]

        # Compress path
        while x != root:
            next_node = parent[x]
            parent[x] = root
            x = next_node

        return root

    def union(x, y):
        """Union with iterative find."""
        root_x = find_iterative(x)
        root_y = find_iterative(y)

        if root_x == root_y:
            return False

        # Union by rank
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1

        return True

    for u, v in edges:
        if not union(u, v):
            return [u, v]

    return []


# Test cases
if __name__ == "__main__":
    print("Testing Redundant Connection Detection:")
    print("=" * 60)

    # Test 1: Simple triangle (Example 1)
    edges1 = [[1, 2], [1, 3], [2, 3]]
    result1 = findRedundantConnection(edges1)
    assert result1 == [2, 3]
    print("✓ Test 1: Triangle [[1,2],[1,3],[2,3]] → [2,3]")

    # Test 2: Five nodes with cycle (Example 2)
    edges2 = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    result2 = findRedundantConnection(edges2)
    assert result2 == [1, 4]
    print("✓ Test 2: Five nodes [[1,2],[2,3],[3,4],[1,4],[1,5]] → [1,4]")

    # Test 3: Simple path then close cycle
    edges3 = [[1, 2], [2, 3], [3, 4], [4, 5], [1, 5]]
    result3 = findRedundantConnection(edges3)
    assert result3 == [1, 5]
    print("✓ Test 3: Path with closing edge → [1,5]")

    # Test 4: Square with diagonal
    edges4 = [[1, 2], [2, 3], [3, 4], [1, 4], [2, 4]]
    result4 = findRedundantConnection(edges4)
    assert result4 == [2, 4]
    print("✓ Test 4: Square with diagonal → [2,4]")

    # Test 5: Star pattern with cycle
    edges5 = [[1, 2], [1, 3], [1, 4], [2, 3]]
    result5 = findRedundantConnection(edges5)
    assert result5 == [2, 3]
    print("✓ Test 5: Star with cycle → [2,3]")

    # Test 6: Long chain then close
    edges6 = [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 1]]
    result6 = findRedundantConnection(edges6)
    assert result6 == [6, 1]
    print("✓ Test 6: Long chain closed → [6,1]")

    # Test 7: Multiple possible answers (return last)
    edges7 = [[1, 2], [1, 3], [2, 3]]
    result7 = findRedundantConnection(edges7)
    assert result7 == [2, 3]  # Last edge that creates cycle
    print("✓ Test 7: Return last redundant edge → [2,3]")

    # Test 8: Larger graph
    edges8 = [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 1]]
    result8 = findRedundantConnection(edges8)
    assert result8 == [8, 1]
    print("✓ Test 8: Larger cycle (8 nodes) → [8,1]")

    # Test 9: Minimum case (3 nodes)
    edges9 = [[1, 2], [2, 3], [1, 3]]
    result9 = findRedundantConnection(edges9)
    assert result9 == [1, 3]
    print("✓ Test 9: Minimum case (3 nodes) → [1,3]")

    # Test 10: Iterative version
    result10 = findRedundantConnection_iterative_find(edges1)
    assert result10 == [2, 3]
    print("✓ Test 10: Iterative find version works correctly")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 1")
    print("=" * 60)

    edges_demo1 = [[1, 2], [1, 3], [2, 3]]
    findRedundantConnection_verbose(edges_demo1)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 2")
    print("=" * 60)

    edges_demo2 = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    findRedundantConnection_verbose(edges_demo2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n · α(n)) ≈ O(n)")
    print("  - Process each of n edges: O(n)")
    print("  - Each union/find operation: O(α(n)) ≈ O(1) amortized")
    print("  - α(n) is inverse Ackermann function")
    print("  - For any practical n, α(n) ≤ 4")
    print("  - So effectively linear time!")
    print("\nSpace Complexity: O(n)")
    print("  - Parent array: O(n)")
    print("  - Rank array: O(n)")
    print("  - Recursion stack: O(α(n)) ≈ O(1)")
    print("  - Total: O(n)")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Why Union-Find is Perfect Here:")
    print("   - Need to detect cycles as we add edges")
    print("   - Union-Find maintains connected components efficiently")
    print("   - union() returns false when nodes already connected")
    print("   - This is EXACTLY when adding edge would create cycle!")
    print("\n2. Processing Order Matters:")
    print("   - We process edges in the order given")
    print("   - First edge that creates cycle is the answer")
    print("   - If multiple valid answers, we want the LAST one")
    print("   - That's why we process sequentially, not sort or reorder")
    print("\n3. 1-Indexed Nodes:")
    print("   - Problem uses nodes 1 to n (not 0 to n-1)")
    print("   - We allocate size n+1 for parent/rank arrays")
    print("   - Index 0 is unused, indices 1 to n are used")
    print("   - Alternative: map node IDs to 0-indexed internally")
    print("\n4. Tree Property:")
    print("   - Tree with n nodes has exactly n-1 edges")
    print("   - Problem gives us n edges (one extra)")
    print("   - That extra edge must create a cycle")
    print("   - We find which edge completes the cycle")

    print("\n" + "=" * 60)
    print("Why This Approach Works:")
    print("=" * 60)
    print("State Invariant Before Processing Edge [u, v]:")
    print("  • All previous edges have been added to Union-Find")
    print("  • Union-Find tracks all connected components so far")
    print("  • No cycles exist yet (we stopped at first cycle)")
    print("\nWhen Processing Edge [u, v]:")
    print("  • Case 1: u and v in DIFFERENT components")
    print("    - Can safely add edge (no cycle created)")
    print("    - Merge the two components")
    print("  • Case 2: u and v in SAME component")
    print("    - Already a path from u to v!")
    print("    - Adding edge [u, v] creates a cycle")
    print("    - This is the redundant edge!")
    print("\nWhy Return This Edge:")
    print("  • Removing it leaves us with n-1 edges (a tree)")
    print("  • All other edges were needed to connect components")
    print("  • This edge is redundant because u and v already connected")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Trying to use DFS/BFS for cycle detection:")
    print("   - Would need to rebuild graph after each edge")
    print("   - O(n²) time complexity")
    print("   - Union-Find is O(n) - much better!")
    print("\n❌ Forgetting 1-indexed nodes:")
    print("   - Using parent = [0] * n instead of [0] * (n+1)")
    print("   - Causes index out of bounds!")
    print("\n❌ Processing edges in wrong order:")
    print("   - Sorting edges would give wrong answer")
    print("   - Must process in given order to find last redundant edge")
    print("\n❌ Not checking union() return value:")
    print("   - union() returns False when cycle detected")
    print("   - This is how we identify the redundant edge!")
    print("\n❌ Using visited set instead of Union-Find:")
    print("   - Visited set only tracks single traversal")
    print("   - Doesn't maintain connected component information")
    print("   - Can't efficiently detect if edge creates cycle")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start by explaining what makes an edge redundant:")
    print("  - An edge is redundant if its endpoints are already connected")
    print("  - Adding it would create a cycle in the tree")
    print("• Mention why Union-Find is ideal:")
    print("  - Efficiently tracks connected components")
    print("  - union() naturally detects when cycle would form")
    print("  - Near-constant time operations with optimizations")
    print("• Walk through a small example (3-4 nodes):")
    print("  - Show how components merge with each edge")
    print("  - Demonstrate when union() returns false (cycle detected)")
    print("• Discuss time complexity:")
    print("  - O(n · α(n)) ≈ O(n) with path compression + union by rank")
    print("  - Much better than O(n²) DFS approach")
    print("• Consider edge cases:")
    print("  - Minimum case: 3 nodes forming triangle")
    print("  - Multiple ways to remove cycle (return last)")
    print("  - Large graphs (up to 1000 nodes)")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: What if we want to find ALL possible edges to remove?")
    print("A: Build full graph first, then for each edge:")
    print("   - Check if removing it leaves graph connected")
    print("   - Can use DFS/BFS or check if edge is a bridge")
    print("   - Time: O(n²) as we check each edge")
    print("\nQ: What if edges were given in reverse order?")
    print("A: Same algorithm works! Process in given order.")
    print("   We find first edge that creates cycle in that order.")
    print("\nQ: How to handle directed graphs?")
    print("A: Union-Find doesn't work for directed cycles.")
    print("   Need DFS with color marking (white/gray/black)")
    print("   or topological sort approach.")
    print("\nQ: What if we want the FIRST redundant edge instead of LAST?")
    print("A: Process edges in reverse order!")
    print("   Build Union-Find from last edge to first.")
    print("   Return first edge that fails union().")
    print("\nQ: Can you do this without Union-Find?")
    print("A: Yes, but less efficient:")
    print("   - Build graph incrementally with DFS cycle check")
    print("   - Time: O(n²) as each edge needs O(n) cycle detection")
    print("   - Space: O(n) for graph adjacency list")
    print("\nQ: What about weighted edges? Remove smallest weight?")
    print("A: Different problem! Need to:")
    print("   - Find all edges in cycle")
    print("   - Remove edge with maximum weight")
    print("   - This is closer to Maximum Spanning Tree problem")

    print("\n" + "=" * 60)
    print("Comparison: Union-Find vs DFS Cycle Detection")
    print("=" * 60)
    print("| Approach     | Time       | Space | When to Use            |")
    print("|--------------|------------|-------|------------------------|")
    print("| Union-Find   | O(n·α(n))  | O(n)  | Best for this problem  |")
    print("| DFS per edge | O(n²)      | O(n)  | Small graphs only      |")
    print("| Build + DFS  | O(n)       | O(n)  | If need full cycle     |")
    print("\nVerdict: Union-Find is optimal for this problem!")
    print("  • Processes edges incrementally")
    print("  • Detects cycles as they form")
    print("  • Near-linear time complexity")
    print("  • Conceptually simple to implement")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 685: Redundant Connection II (directed graph version)")
    print("• LC 547: Number of Provinces (count components)")
    print("• LC 261: Graph Valid Tree (check if valid tree)")
    print("• LC 1135: Connecting Cities With Minimum Cost (MST)")
    print("• LC 721: Accounts Merge (Union-Find with hashing)")
    print("• LC 200: Number of Islands (grid Union-Find)")
    print("• LC 323: Number of Connected Components (graph basics)")

    print("\n" + "=" * 60)
    print("Visual Example - Edge Processing:")
    print("=" * 60)
    print("Edges: [[1,2], [1,3], [2,3]]")
    print("\nStep 1: Add [1,2]")
    print("  Components: {1,2}, {3}")
    print("  Union successful ✓")
    print("\nStep 2: Add [1,3]")
    print("  Components: {1,2,3}")
    print("  Union successful ✓")
    print("\nStep 3: Add [2,3]")
    print("  find(2) = 1, find(3) = 1")
    print("  Both have same root!")
    print("  Union fails - CYCLE DETECTED ❌")
    print("  Return [2,3]")
    print("\nGraph after removing [2,3]:")
    print("    1")
    print("   / \\")
    print("  2   3")
    print("This is a valid tree!")

    print("\n" + "=" * 60)
    print("Understanding Union-Find for This Problem:")
    print("=" * 60)
    print("Key Insight: Union-Find answers the question:")
    print('  "Are nodes u and v already in the same component?"')
    print("\nIf YES (same component):")
    print("  • There's already a path from u to v")
    print("  • Adding edge [u,v] creates a cycle")
    print("  • This edge is REDUNDANT")
    print("\nIf NO (different components):")
    print("  • No path exists from u to v yet")
    print("  • Adding edge [u,v] connects two components")
    print("  • This edge is NEEDED for the tree")
    print("\nThis is why union() returning False identifies redundant edge!")
