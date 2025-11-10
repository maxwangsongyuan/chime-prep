"""
LC 133 - Clone Graph
Difficulty: Medium
Topics: DFS, BFS, Graph, Hash Table

Given a reference of a node in a connected undirected graph,
return a deep copy (clone) of the graph.

Each node in the graph contains a value (int) and a list (List[Node]) of its neighbors.

Example 1:
Input: adjList = [[2,4],[1,3],[2,4],[1,3]]
Output: [[2,4],[1,3],[2,4],[1,3]]

Example 2:
Input: adjList = [[]]
Output: [[]]

Example 3:
Input: adjList = []
Output: []
"""

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def cloneGraph_dfs(node: 'Node') -> 'Node':
    """
    Clone graph using DFS (recursive).

    Time: O(V + E) - visit each node and edge once
    Space: O(V) - recursion stack + hashmap
    """
    if not node:
        return None

    # HashMap to track old_node -> new_node mapping
    cloned = {}

    def dfs(node):
        """Recursively clone nodes."""
        if node in cloned:
            return cloned[node]

        # Create clone of current node
        clone = Node(node.val)
        cloned[node] = clone  # Mark as cloned BEFORE recursing (prevents cycles)

        # Recursively clone all neighbors
        for neighbor in node.neighbors:
            clone.neighbors.append(dfs(neighbor))

        return clone

    return dfs(node)


def cloneGraph_iterative(node: 'Node') -> 'Node':
    """
    Clone graph using iterative DFS with stack.

    Time: O(V + E)
    Space: O(V)
    """
    if not node:
        return None

    cloned = {node: Node(node.val)}
    stack = [node]

    while stack:
        curr = stack.pop()

        for neighbor in curr.neighbors:
            if neighbor not in cloned:
                # Create clone for neighbor
                cloned[neighbor] = Node(neighbor.val)
                stack.append(neighbor)

            # Add cloned neighbor to current clone's neighbors
            cloned[curr].neighbors.append(cloned[neighbor])

    return cloned[node]


def cloneGraph_verbose(node: 'Node') -> 'Node':
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print("Clone Graph - DFS Solution")
    print(f"{'='*60}")

    if not node:
        print("Empty graph - returning None")
        return None

    print(f"\nStarting node: {node.val}")

    cloned = {}
    clone_order = []

    def dfs(node, depth=0):
        """Recursively clone with logging."""
        indent = "  " * depth

        if node in cloned:
            print(f"{indent}Node {node.val} already cloned - returning existing clone")
            return cloned[node]

        print(f"{indent}Cloning node {node.val}")

        # Create clone
        clone = Node(node.val)
        cloned[node] = clone
        clone_order.append(node.val)

        neighbor_vals = [n.val for n in node.neighbors]
        print(f"{indent}  Neighbors: {neighbor_vals}")

        # Clone neighbors
        for i, neighbor in enumerate(node.neighbors):
            print(f"{indent}  Processing neighbor {i+1}/{len(node.neighbors)}: {neighbor.val}")
            clone.neighbors.append(dfs(neighbor, depth + 1))

        print(f"{indent}Finished cloning node {node.val}")
        return clone

    print(f"\n{'='*60}")
    print("DFS Traversal:")
    print(f"{'='*60}")

    result = dfs(node)

    print(f"\n{'='*60}")
    print("Cloning Summary:")
    print(f"{'='*60}")
    print(f"Clone order: {clone_order}")
    print(f"Total nodes cloned: {len(cloned)}")

    # Verify cloning
    print(f"\nVerification:")
    for original, clone in cloned.items():
        orig_neighbors = [n.val for n in original.neighbors]
        clone_neighbors = [n.val for n in clone.neighbors]
        print(f"  Node {original.val}: neighbors {orig_neighbors} -> {clone_neighbors}")
        print(f"    Different objects: {original is not clone}")

    print(f"{'='*60}")

    return result


# Alternative: BFS solution
def cloneGraph_bfs(node: 'Node') -> 'Node':
    """
    Clone graph using BFS.

    Time: O(V + E)
    Space: O(V)
    """
    if not node:
        return None

    from collections import deque

    cloned = {node: Node(node.val)}
    queue = deque([node])

    while queue:
        curr = queue.popleft()

        for neighbor in curr.neighbors:
            if neighbor not in cloned:
                # Create clone for neighbor
                cloned[neighbor] = Node(neighbor.val)
                queue.append(neighbor)

            # Add cloned neighbor to current clone's neighbors
            cloned[curr].neighbors.append(cloned[neighbor])

    return cloned[node]


# Helper functions for testing
def build_graph(adj_list):
    """Build graph from adjacency list."""
    if not adj_list:
        return None

    nodes = {i + 1: Node(i + 1) for i in range(len(adj_list))}

    for i, neighbors in enumerate(adj_list):
        node = nodes[i + 1]
        for neighbor_val in neighbors:
            node.neighbors.append(nodes[neighbor_val])

    return nodes[1] if nodes else None


def graph_to_adj_list(node):
    """Convert graph to adjacency list for comparison."""
    if not node:
        return []

    visited = {}
    adj_list = []

    def dfs(node):
        if node.val in visited:
            return

        visited[node.val] = len(adj_list)
        neighbor_vals = sorted([n.val for n in node.neighbors])
        adj_list.append(neighbor_vals)

        for neighbor in node.neighbors:
            dfs(neighbor)

    dfs(node)
    return adj_list


def verify_clone(original, clone):
    """Verify that clone is a deep copy."""
    if not original and not clone:
        return True

    if not original or not clone:
        return False

    visited_orig = set()
    visited_clone = set()

    def dfs(orig, cln):
        if orig.val != cln.val:
            return False

        if orig is cln:  # Same object = not a clone!
            return False

        if orig in visited_orig:
            return True

        visited_orig.add(orig)
        visited_clone.add(cln)

        if len(orig.neighbors) != len(cln.neighbors):
            return False

        # Check neighbors match
        orig_vals = sorted([n.val for n in orig.neighbors])
        clone_vals = sorted([n.val for n in cln.neighbors])

        if orig_vals != clone_vals:
            return False

        # Recursively verify neighbors
        for o_neighbor, c_neighbor in zip(
            sorted(orig.neighbors, key=lambda x: x.val),
            sorted(cln.neighbors, key=lambda x: x.val)
        ):
            if not dfs(o_neighbor, c_neighbor):
                return False

        return True

    return dfs(original, clone)


# Test cases
if __name__ == "__main__":
    print("Testing DFS Solution:")
    print("=" * 60)

    # Test 1: Four-node graph
    adj_list1 = [[2, 4], [1, 3], [2, 4], [1, 3]]
    graph1 = build_graph(adj_list1)
    clone1 = cloneGraph_dfs(graph1)
    result1 = graph_to_adj_list(clone1)
    assert result1 == adj_list1
    assert verify_clone(graph1, clone1)
    print("✓ Test 1: Four-node graph → cloned correctly")

    # Test 2: Single node
    adj_list2 = [[]]
    graph2 = build_graph(adj_list2)
    clone2 = cloneGraph_dfs(graph2)
    result2 = graph_to_adj_list(clone2)
    assert result2 == adj_list2
    assert verify_clone(graph2, clone2)
    print("✓ Test 2: Single node → cloned correctly")

    # Test 3: Empty graph
    graph3 = None
    clone3 = cloneGraph_dfs(graph3)
    assert clone3 is None
    print("✓ Test 3: Empty graph → None")

    # Test 4: Two-node graph
    adj_list4 = [[2], [1]]
    graph4 = build_graph(adj_list4)
    clone4 = cloneGraph_dfs(graph4)
    result4 = graph_to_adj_list(clone4)
    assert result4 == adj_list4
    assert verify_clone(graph4, clone4)
    print("✓ Test 4: Two-node graph → cloned correctly")

    # Test 5: Triangle graph
    adj_list5 = [[2, 3], [1, 3], [1, 2]]
    graph5 = build_graph(adj_list5)
    clone5 = cloneGraph_dfs(graph5)
    result5 = graph_to_adj_list(clone5)
    assert result5 == adj_list5
    assert verify_clone(graph5, clone5)
    print("✓ Test 5: Triangle graph → cloned correctly")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Four-node graph")
    print("=" * 60)
    graph_verbose = build_graph([[2, 4], [1, 3], [2, 4], [1, 3]])
    cloneGraph_verbose(graph_verbose)

    # Compare DFS vs BFS vs Iterative
    print("\n" + "=" * 60)
    print("Algorithm Comparison:")
    print("=" * 60)

    test_graph = build_graph([[2, 4], [1, 3], [2, 4], [1, 3]])

    # Need to rebuild for each test since cloning modifies references
    dfs_clone = cloneGraph_dfs(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]))
    iter_clone = cloneGraph_iterative(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]))
    bfs_clone = cloneGraph_bfs(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]))

    print("All methods produce valid clones:")
    print(f"  DFS recursive: {verify_clone(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]), dfs_clone)}")
    print(f"  DFS iterative: {verify_clone(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]), iter_clone)}")
    print(f"  BFS: {verify_clone(build_graph([[2, 4], [1, 3], [2, 4], [1, 3]]), bfs_clone)}")

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(V + E)")
    print("  - V = number of vertices (nodes)")
    print("  - E = number of edges")
    print("  - Visit each node once: O(V)")
    print("  - Process each edge once: O(E)")
    print("\nSpace Complexity: O(V)")
    print("  - HashMap storing V nodes: O(V)")
    print("  - Recursion stack (DFS): O(V) worst case")
    print("  - Queue (BFS): O(V) worst case")
    print("\nKey Insight:")
    print("  Must track old -> new mapping BEFORE recursing")
    print("  to handle cycles in undirected graph!")
