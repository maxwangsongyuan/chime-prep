"""
Union-Find (Disjoint Set Union) Template - Practice File

TODO: Implement Union-Find data structure and common algorithms
- Basic UnionFind class with path compression
- Union by rank optimization
- Cycle detection in graphs
- Count connected components
- Kruskal's MST algorithm
- Account merge pattern
- Union by size variant
"""


class UnionFind:
    """
    Union-Find data structure with path compression and union by rank.

    Time: O(α(n)) ≈ O(1) amortized for both find and union
    Space: O(n)
    """

    def __init__(self, n):
        """
        Initialize n disjoint sets.

        Args:
            n: number of elements (0 to n-1)
        """
        # TODO: Initialize parent array - each node is its own parent
        #     self.parent = list(range(n))

        # TODO: Initialize rank array - all ranks start at 0
        #     self.rank = [0] * n

        # TODO: Track number of disjoint sets
        #     self.count = n

        pass

    def find(self, x):
        """
        Find root of element x with path compression.

        Args:
            x: element to find root of

        Returns:
            root of x
        """
        # TODO: Implement path compression
        #     if self.parent[x] != x:
        #         # Recursively find root and compress path
        #         self.parent[x] = self.find(self.parent[x])
        #     return self.parent[x]

        pass

    def union(self, x, y):
        """
        Union sets containing x and y using union by rank.

        Args:
            x, y: elements to merge

        Returns:
            True if merged, False if already in same set
        """
        # TODO: Find roots of both elements
        #     root_x = self.find(x)
        #     root_y = self.find(y)

        # TODO: Check if already in same set
        #     if root_x == root_y:
        #         return False

        # TODO: Union by rank - attach smaller tree under larger tree
        #     if self.rank[root_x] < self.rank[root_y]:
        #         self.parent[root_x] = root_y
        #     elif self.rank[root_x] > self.rank[root_y]:
        #         self.parent[root_y] = root_x
        #     else:
        #         # Equal rank - attach either way and increment rank
        #         self.parent[root_y] = root_x
        #         self.rank[root_x] += 1

        # TODO: Decrement count of disjoint sets
        #     self.count -= 1
        #     return True

        pass

    def connected(self, x, y):
        """
        Check if x and y are in same set.

        Args:
            x, y: elements to check

        Returns:
            True if in same set, False otherwise
        """
        # TODO: Compare roots
        #     return self.find(x) == self.find(y)

        pass

    def get_count(self):
        """
        Get number of disjoint sets.

        Returns:
            count of disjoint sets
        """
        # TODO: Return count
        #     return self.count

        pass


class UnionFindBySize:
    """
    Union-Find with union by size instead of rank.
    Sometimes preferred for tracking component sizes.
    """

    def __init__(self, n):
        """Initialize with size tracking."""
        # TODO: Initialize parent array
        #     self.parent = list(range(n))

        # TODO: Initialize size array - all start with size 1
        #     self.size = [1] * n

        pass

    def find(self, x):
        """Find with path compression."""
        # TODO: Same as basic find
        #     if self.parent[x] != x:
        #         self.parent[x] = self.find(self.parent[x])
        #     return self.parent[x]

        pass

    def union(self, x, y):
        """Union by size - attach smaller to larger."""
        # TODO: Find roots
        #     root_x = self.find(x)
        #     root_y = self.find(y)

        # TODO: Check if same set
        #     if root_x == root_y:
        #         return False

        # TODO: Attach smaller to larger
        #     if self.size[root_x] < self.size[root_y]:
        #         self.parent[root_x] = root_y
        #         self.size[root_y] += self.size[root_x]
        #     else:
        #         self.parent[root_y] = root_x
        #         self.size[root_x] += self.size[root_y]

        #     return True

        pass

    def get_size(self, x):
        """Get size of set containing x."""
        # TODO: Find root and return its size
        #     root = self.find(x)
        #     return self.size[root]

        pass


def find_iterative(uf, x):
    """
    Iterative find to avoid recursion stack overflow.
    Useful for very large inputs.

    Args:
        uf: UnionFind instance
        x: element to find root of

    Returns:
        root of x
    """
    # TODO: Find root without recursion
    #     root = x
    #     while uf.parent[root] != root:
    #         root = uf.parent[root]

    # TODO: Compress path
    #     while x != root:
    #         next_node = uf.parent[x]
    #         uf.parent[x] = root
    #         x = next_node

    # TODO: Return root
    #     return root

    pass


def has_cycle(n, edges):
    """
    Pattern 1: Detect cycle in undirected graph.

    Args:
        n: number of nodes (0 to n-1)
        edges: list of [u, v] edges

    Returns:
        True if graph has cycle, False otherwise
    """
    # TODO: Initialize union-find
    #     uf = UnionFind(n)

    # TODO: Process each edge
    #     for u, v in edges:
    #         # If already connected, adding edge creates cycle
    #         if uf.connected(u, v):
    #             return True
    #         # Otherwise, union the nodes
    #         uf.union(u, v)

    # TODO: No cycle found
    #     return False

    pass


def count_components(n, edges):
    """
    Pattern 2: Count number of connected components.

    Args:
        n: number of nodes
        edges: list of [u, v] edges

    Returns:
        number of connected components
    """
    # TODO: Initialize union-find with n components
    #     uf = UnionFind(n)

    # TODO: Union all edges
    #     for u, v in edges:
    #         uf.union(u, v)

    # TODO: Return final count
    #     return uf.get_count()

    pass


def valid_path(n, edges, source, destination):
    """
    Pattern 3: Check if path exists between two nodes.

    Args:
        n: number of nodes
        edges: list of [u, v] edges
        source: start node
        destination: end node

    Returns:
        True if path exists, False otherwise
    """
    # TODO: Build union-find from edges
    #     uf = UnionFind(n)
    #     for u, v in edges:
    #         uf.union(u, v)

    # TODO: Check if source and destination are connected
    #     return uf.connected(source, destination)

    pass


def kruskal_mst(n, edges):
    """
    Pattern 4: Minimum Spanning Tree using Kruskal's algorithm.

    Args:
        n: number of nodes
        edges: list of [weight, u, v] tuples

    Returns:
        (mst_edges, total_weight) tuple
    """
    # TODO: Sort edges by weight
    #     edges.sort()

    # TODO: Initialize union-find and result
    #     uf = UnionFind(n)
    #     mst = []
    #     total_weight = 0

    # TODO: Process edges in order
    #     for weight, u, v in edges:
    #         # Add edge if doesn't create cycle
    #         if uf.union(u, v):
    #             mst.append((u, v, weight))
    #             total_weight += weight
    #
    #             # MST complete when n-1 edges added
    #             if len(mst) == n - 1:
    #                 break

    # TODO: Return MST edges and total weight
    #     return mst, total_weight

    pass


def account_merge(accounts):
    """
    Pattern 5: Merge accounts with common emails.

    Args:
        accounts: list of [name, email1, email2, ...] lists

    Returns:
        merged accounts
    """
    # TODO: Import defaultdict for grouping
    #     from collections import defaultdict

    # TODO: Initialize union-find for accounts
    #     uf = UnionFind(len(accounts))
    #     email_to_id = {}  # Map email to account index

    # TODO: Build unions based on common emails
    #     for i, account in enumerate(accounts):
    #         for email in account[1:]:  # Skip name
    #             if email in email_to_id:
    #                 # Email seen before - union accounts
    #                 uf.union(i, email_to_id[email])
    #             else:
    #                 # New email - map to this account
    #                 email_to_id[email] = i

    # TODO: Group emails by root account
    #     root_to_emails = defaultdict(set)
    #     for email, account_id in email_to_id.items():
    #         root = uf.find(account_id)
    #         root_to_emails[root].add(email)

    # TODO: Build result with sorted emails
    #     result = []
    #     for root, emails in root_to_emails.items():
    #         name = accounts[root][0]
    #         result.append([name] + sorted(emails))

    # TODO: Return merged accounts
    #     return result

    pass


def num_islands(grid):
    """
    Pattern 6: Count islands in 2D grid using Union-Find.

    Args:
        grid: 2D list of '1' (land) and '0' (water)

    Returns:
        number of islands
    """
    # TODO: Handle empty grid
    #     if not grid or not grid[0]:
    #         return 0

    # TODO: Get dimensions
    #     rows, cols = len(grid), len(grid[0])

    # TODO: Initialize union-find for all cells
    #     # Add one extra node for water cells
    #     uf = UnionFind(rows * cols + 1)
    #     water = rows * cols  # Index for water node

    # TODO: Helper to convert (r, c) to index
    #     def get_index(r, c):
    #         return r * cols + c

    # TODO: Union all land cells with their land neighbors
    #     for r in range(rows):
    #         for c in range(cols):
    #             if grid[r][c] == '1':
    #                 # Check 4 neighbors
    #                 for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
    #                     nr, nc = r + dr, c + dc
    #                     if 0 <= nr < rows and 0 <= nc < cols:
    #                         if grid[nr][nc] == '1':
    #                             uf.union(get_index(r, c), get_index(nr, nc))
    #             else:
    #                 # Water cell - union with water node
    #                 uf.union(get_index(r, c), water)

    # TODO: Count unique land components (exclude water)
    #     land_roots = set()
    #     for r in range(rows):
    #         for c in range(cols):
    #             if grid[r][c] == '1':
    #                 land_roots.add(uf.find(get_index(r, c)))

    # TODO: Return count
    #     return len(land_roots)

    pass


def redundant_connection(edges):
    """
    Pattern 7: Find edge that creates cycle (redundant edge).

    Args:
        edges: list of [u, v] edges

    Returns:
        [u, v] edge that creates cycle
    """
    # TODO: Initialize union-find (nodes are 1-indexed)
    #     n = len(edges)
    #     uf = UnionFind(n + 1)

    # TODO: Find first edge that creates cycle
    #     for u, v in edges:
    #         if uf.connected(u, v):
    #             return [u, v]  # This edge creates cycle
    #         uf.union(u, v)

    # TODO: Should not reach here if input is valid
    #     return []

    pass


def earliest_moment_friends(logs, n):
    """
    Pattern 8: Find earliest moment when everyone is connected.

    Args:
        logs: list of [timestamp, u, v] friendship logs
        n: number of people (0 to n-1)

    Returns:
        earliest timestamp when all connected, or -1
    """
    # TODO: Sort logs by timestamp
    #     logs.sort()

    # TODO: Initialize union-find
    #     uf = UnionFind(n)

    # TODO: Process friendships in chronological order
    #     for timestamp, u, v in logs:
    #         uf.union(u, v)
    #         # Check if everyone is connected (1 component)
    #         if uf.get_count() == 1:
    #             return timestamp

    # TODO: Not everyone connected
    #     return -1

    pass


# Test your implementation
if __name__ == "__main__":
    print("Testing Union-Find Implementation:")
    print("=" * 60)

    # Test 1: Basic Union-Find operations
    uf = UnionFind(5)
    assert uf.get_count() == 5
    uf.union(0, 1)
    assert uf.get_count() == 4
    assert uf.connected(0, 1) == True
    assert uf.connected(0, 2) == False
    uf.union(1, 2)
    assert uf.connected(0, 2) == True
    assert uf.get_count() == 3
    print("✓ Test 1: Basic operations (union, find, connected)")

    # Test 2: Union returns False when already connected
    uf2 = UnionFind(3)
    assert uf2.union(0, 1) == True
    assert uf2.union(0, 1) == False  # Already connected
    print("✓ Test 2: Union returns False when already connected")

    # Test 3: Cycle detection
    edges = [[0, 1], [1, 2], [2, 0]]  # Triangle - has cycle
    assert has_cycle(3, edges) == True

    edges2 = [[0, 1], [1, 2]]  # No cycle
    assert has_cycle(3, edges2) == False
    print("✓ Test 3: Cycle detection")

    # Test 4: Count connected components
    edges = [[0, 1], [2, 3]]  # Two components: {0,1}, {2,3}, {4}
    assert count_components(5, edges) == 3

    edges2 = [[0, 1], [1, 2], [3, 4]]  # Two components: {0,1,2}, {3,4}
    assert count_components(5, edges2) == 2
    print("✓ Test 4: Count connected components")

    # Test 5: Valid path
    edges = [[0, 1], [1, 2], [2, 3]]
    assert valid_path(4, edges, 0, 3) == True
    assert valid_path(4, edges, 1, 2) == True

    edges2 = [[0, 1], [2, 3]]
    assert valid_path(4, edges2, 0, 3) == False
    print("✓ Test 5: Valid path existence")

    # Test 6: Kruskal's MST
    edges = [
        (1, 0, 1),  # weight, u, v
        (2, 0, 2),
        (3, 1, 2),
        (4, 1, 3),
        (5, 2, 3)
    ]
    mst, weight = kruskal_mst(4, edges)
    assert len(mst) == 3  # MST has n-1 edges
    assert weight == 7  # 1 + 2 + 4 = 7
    print("✓ Test 6: Kruskal's MST → weight = 7")

    # Test 7: Account merge
    accounts = [
        ["John", "john@a.com", "john@b.com"],
        ["John", "john@a.com", "john@c.com"],
        ["Mary", "mary@a.com"]
    ]
    result = account_merge(accounts)
    assert len(result) == 2
    # Find John's merged account
    john_account = [acc for acc in result if acc[0] == "John"][0]
    assert sorted(john_account[1:]) == ["john@a.com", "john@b.com", "john@c.com"]
    print("✓ Test 7: Account merge")

    # Test 8: Number of islands
    grid = [
        ['1', '1', '0', '0', '0'],
        ['1', '1', '0', '0', '0'],
        ['0', '0', '1', '0', '0'],
        ['0', '0', '0', '1', '1']
    ]
    assert num_islands(grid) == 3

    grid2 = [
        ['1', '0', '1'],
        ['0', '1', '0'],
        ['1', '0', '1']
    ]
    assert num_islands(grid2) == 5
    print("✓ Test 8: Number of islands")

    # Test 9: Redundant connection
    edges = [[1, 2], [1, 3], [2, 3]]
    assert redundant_connection(edges) == [2, 3]

    edges2 = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    assert redundant_connection(edges2) == [1, 4]
    print("✓ Test 9: Redundant connection")

    # Test 10: Earliest moment all friends
    logs = [
        [20190101, 0, 1],
        [20190104, 3, 4],
        [20190107, 2, 3],
        [20190211, 1, 5],
        [20190224, 2, 4],
        [20190301, 0, 3],
        [20190312, 1, 2],
        [20190322, 4, 5]
    ]
    result = earliest_moment_friends(logs, 6)
    assert result == 20190301
    print("✓ Test 10: Earliest moment all friends → 20190301")

    # Test 11: Union by size
    uf_size = UnionFindBySize(5)
    uf_size.union(0, 1)
    uf_size.union(2, 3)
    assert uf_size.get_size(0) == 2
    assert uf_size.get_size(2) == 2
    assert uf_size.get_size(4) == 1
    uf_size.union(0, 2)
    assert uf_size.get_size(0) == 4
    print("✓ Test 11: Union by size")

    # Test 12: Edge cases
    uf_empty = UnionFind(0)
    assert uf_empty.get_count() == 0

    uf_single = UnionFind(1)
    assert uf_single.get_count() == 1
    assert uf_single.find(0) == 0
    print("✓ Test 12: Edge cases (empty, single element)")

    # Test 13: Path compression (verify by repeated finds)
    uf_compress = UnionFind(10)
    for i in range(9):
        uf_compress.union(i, i + 1)  # Create long chain

    # After find, path should be compressed
    root = uf_compress.find(0)
    assert uf_compress.find(9) == root
    assert uf_compress.find(5) == root
    print("✓ Test 13: Path compression")

    # Test 14: Multiple components merging
    uf_merge = UnionFind(8)
    uf_merge.union(0, 1)
    uf_merge.union(2, 3)
    uf_merge.union(4, 5)
    uf_merge.union(6, 7)
    assert uf_merge.get_count() == 4

    uf_merge.union(0, 2)
    assert uf_merge.get_count() == 3

    uf_merge.union(4, 6)
    assert uf_merge.get_count() == 2

    uf_merge.union(1, 5)
    assert uf_merge.get_count() == 1
    print("✓ Test 14: Multiple components merging")

    # Test 15: Empty edges
    assert count_components(5, []) == 5  # All isolated
    assert has_cycle(5, []) == False
    print("✓ Test 15: Empty edges")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)

    print("\nComplexity Analysis:")
    print("=" * 60)
    print("With both optimizations (path compression + union by rank):")
    print("  • find(x): O(α(n)) ≈ O(1) amortized")
    print("  • union(x, y): O(α(n)) ≈ O(1) amortized")
    print("  • Space: O(n) for parent and rank arrays")
    print("\nα(n) is the inverse Ackermann function:")
    print("  • Grows EXTREMELY slowly")
    print("  • For all practical n, α(n) ≤ 4")
    print("  • Even for n = 2^65536, α(n) = 5")

    print("\n" + "=" * 60)
    print("Key Implementation Tips:")
    print("=" * 60)
    print("1. Path Compression:")
    print("   • Flatten tree during find()")
    print("   • Make nodes point directly to root")
    print("   • Recursive: self.parent[x] = self.find(self.parent[x])")
    print("\n2. Union by Rank:")
    print("   • Attach smaller tree under larger tree")
    print("   • Rank = upper bound on tree height")
    print("   • Only increment rank when merging equal ranks")
    print("\n3. Union by Size (alternative):")
    print("   • Track actual node count instead of rank")
    print("   • Attach smaller size tree under larger size")
    print("   • Useful when you need component sizes")
    print("\n4. Iterative Find:")
    print("   • Avoids recursion stack overflow")
    print("   • Two-pass: find root, then compress path")
    print("   • Use for very large inputs")

    print("\n" + "=" * 60)
    print("Common Problem Patterns:")
    print("=" * 60)
    print("1. Cycle Detection: Check if edge creates cycle")
    print("2. Connected Components: Count disjoint sets")
    print("3. Path Existence: Check if nodes are connected")
    print("4. MST (Kruskal): Build minimum spanning tree")
    print("5. Account Merge: Merge groups with common elements")
    print("6. Grid Islands: Count islands in 2D grid")
    print("7. Redundant Edge: Find edge that creates cycle")
    print("8. Earliest Connection: Find when all nodes connect")
