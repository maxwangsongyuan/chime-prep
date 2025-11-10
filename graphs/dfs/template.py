"""
DFS Template - Practice File

TODO: Implement DFS traversal
- Use recursion or explicit stack
- Mark nodes as visited
- Explore deeply before backtracking
"""

def dfs_recursive(graph, start, visited=None):
    """
    Recursive DFS template for adjacency list graph.

    Args:
        graph: dict mapping node -> list of neighbors
        start: starting node
        visited: set of visited nodes (optional)

    Returns:
        Set of all visited nodes
    """
    # TODO: Initialize visited set if not provided

    # TODO: Base case - if already visited, return

    # TODO: Mark current node as visited

    # TODO: Process current node (print, add to result, etc.)

    # TODO: Recursively visit all unvisited neighbors

    pass


def dfs_iterative(graph, start):
    """
    Iterative DFS using explicit stack.

    Args:
        graph: dict mapping node -> list of neighbors
        start: starting node

    Returns:
        List of nodes in DFS order
    """
    # TODO: Initialize stack with start node

    # TODO: Initialize visited set

    # TODO: Initialize result list

    # TODO: Implement DFS loop
    # while stack is not empty:
    #     pop node from stack
    #     if already visited, continue
    #     mark as visited
    #     add to result
    #     push all unvisited neighbors to stack

    pass


def has_cycle_directed(graph):
    """
    Detect cycle in directed graph using 3-color DFS.

    Args:
        graph: dict mapping node -> list of neighbors

    Returns:
        True if cycle exists, False otherwise
    """
    # TODO: Define color constants (WHITE=0, GRAY=1, BLACK=2)

    # TODO: Initialize color dictionary for all nodes

    # TODO: Define helper function dfs(node)
    #     if color is GRAY: return True (back edge = cycle)
    #     if color is BLACK: return False (already processed)
    #     mark as GRAY (exploring)
    #     for each neighbor:
    #         if dfs(neighbor): return True
    #     mark as BLACK (done)
    #     return False

    # TODO: Call dfs on all WHITE nodes

    pass


def dfs_grid(grid, start_row, start_col, visited=None):
    """
    DFS on a 2D grid (recursive).

    Args:
        grid: 2D list (m x n)
        start_row: starting row
        start_col: starting column
        visited: set of visited cells (optional)

    Returns:
        Set of all reachable cells
    """
    # TODO: Get dimensions

    # TODO: Initialize visited set if not provided

    # TODO: Base cases:
    #     - out of bounds
    #     - already visited
    #     - cell is obstacle (e.g., grid[row][col] == 0)

    # TODO: Mark current cell as visited

    # TODO: Recursively explore 4 directions
    #     dfs_grid(grid, row+1, col, visited)  # Down
    #     dfs_grid(grid, row-1, col, visited)  # Up
    #     dfs_grid(grid, row, col+1, visited)  # Right
    #     dfs_grid(grid, row, col-1, visited)  # Left

    pass


def find_all_paths(graph, start, target, path=None, visited=None):
    """
    Find all paths from start to target using DFS with backtracking.

    Args:
        graph: dict mapping node -> list of neighbors
        start: starting node
        target: target node
        path: current path (optional)
        visited: set of visited nodes in current path (optional)

    Returns:
        List of all paths from start to target
    """
    # TODO: Initialize path and visited if not provided

    # TODO: Add current node to path and visited

    # TODO: Base case - if reached target, return path

    # TODO: Initialize result list for all paths

    # TODO: Recursively explore all neighbors
    #     for neighbor in graph[start]:
    #         if neighbor not in visited:
    #             paths = find_all_paths(graph, neighbor, target, path[:], visited.copy())
    #             result.extend(paths)

    # TODO: Return result

    pass


def count_connected_components(graph):
    """
    Count number of connected components using DFS.

    Args:
        graph: dict mapping node -> list of neighbors

    Returns:
        Number of connected components
    """
    # TODO: Initialize visited set

    # TODO: Initialize component count

    # TODO: Define helper dfs function to explore component

    # TODO: For each node in graph:
    #     if not visited:
    #         run dfs to explore entire component
    #         increment component count

    pass


# Test your implementation
if __name__ == "__main__":
    # Example graph (adjacency list)
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    # Test recursive DFS
    visited = dfs_recursive(graph, 'A')
    print(f"DFS recursive from A: {visited}")
    # Expected: {'A', 'B', 'C', 'D', 'E', 'F'}

    # Test iterative DFS
    result = dfs_iterative(graph, 'A')
    print(f"DFS iterative from A: {result}")
    # Expected: ['A', 'C', 'F', 'E', 'B', 'D'] (order may vary)

    # Test cycle detection
    # Directed graph with cycle
    graph_with_cycle = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A']  # Back to A = cycle
    }
    has_cycle = has_cycle_directed(graph_with_cycle)
    print(f"Graph with cycle: {has_cycle}")
    # Expected: True

    # Directed acyclic graph (DAG)
    dag = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    has_cycle = has_cycle_directed(dag)
    print(f"DAG has cycle: {has_cycle}")
    # Expected: False

    # Test grid DFS
    grid = [
        [1, 1, 0],
        [1, 1, 0],
        [0, 0, 1]
    ]
    reachable = dfs_grid(grid, 0, 0)
    print(f"Reachable cells from (0,0): {reachable}")
    # Expected: {(0,0), (0,1), (1,0), (1,1)}

    # Test find all paths
    simple_graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }
    all_paths = find_all_paths(simple_graph, 'A', 'D')
    print(f"All paths from A to D: {all_paths}")
    # Expected: [['A', 'B', 'D'], ['A', 'C', 'D']]

    # Test connected components
    disconnected_graph = {
        'A': ['B'],
        'B': ['A'],
        'C': ['D'],
        'D': ['C'],
        'E': []
    }
    components = count_connected_components(disconnected_graph)
    print(f"Number of connected components: {components}")
    # Expected: 3 (A-B, C-D, E)
