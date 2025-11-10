"""
BFS Template - Practice File

TODO: Implement BFS traversal
- Use a queue (deque)
- Mark nodes as visited
- Process level by level
"""

from collections import deque

def bfs_basic(graph, start):
    """
    Basic BFS template for adjacency list graph.

    Args:
        graph: dict mapping node -> list of neighbors
        start: starting node

    Returns:
        List of nodes in BFS order
    """
    # TODO: Initialize queue with start node

    # TODO: Initialize visited set

    # TODO: Initialize result list to store BFS order

    # TODO: Implement BFS loop
    # while queue is not empty:
    #     pop node from queue
    #     add to result
    #     for each neighbor:
    #         if not visited:
    #             mark as visited
    #             add to queue

    pass


def bfs_with_distance(graph, start, target):
    """
    BFS to find shortest distance to target.

    Args:
        graph: dict mapping node -> list of neighbors
        start: starting node
        target: target node

    Returns:
        Shortest distance to target, or -1 if unreachable
    """
    # TODO: Initialize queue with (node, distance) tuple

    # TODO: Initialize visited set

    # TODO: Implement BFS with distance tracking

    pass


def bfs_grid(grid, start_row, start_col):
    """
    BFS on a 2D grid.

    Args:
        grid: 2D list (m x n)
        start_row: starting row
        start_col: starting column

    Returns:
        Set of all reachable cells
    """
    # TODO: Get dimensions

    # TODO: Initialize queue with starting position

    # TODO: Initialize visited set

    # TODO: Define 4 directions (up, down, left, right)

    # TODO: Implement BFS
    # while queue:
    #     pop (row, col) from queue
    #     for each direction:
    #         calculate new_row, new_col
    #         check if in bounds and not visited
    #         mark as visited and add to queue

    pass


def multi_source_bfs(graph, sources):
    """
    BFS starting from multiple sources simultaneously.

    Args:
        graph: dict mapping node -> list of neighbors
        sources: list of starting nodes

    Returns:
        Dict mapping node -> minimum distance from any source
    """
    # TODO: Initialize queue with all sources

    # TODO: Initialize distance dict for all sources (distance = 0)

    # TODO: Implement multi-source BFS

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

    # Test basic BFS
    result = bfs_basic(graph, 'A')
    print(f"BFS from A: {result}")
    # Expected: ['A', 'B', 'C', 'D', 'E', 'F'] (order may vary within levels)

    # Test BFS with distance
    distance = bfs_with_distance(graph, 'A', 'F')
    print(f"Distance from A to F: {distance}")
    # Expected: 2

    # Test grid BFS
    grid = [
        [1, 1, 0],
        [1, 1, 0],
        [0, 0, 1]
    ]
    reachable = bfs_grid(grid, 0, 0)
    print(f"Reachable cells from (0,0): {reachable}")
    # Expected: {(0,0), (0,1), (1,0), (1,1)}

    # Test multi-source BFS
    distances = multi_source_bfs(graph, ['A', 'D'])
    print(f"Distances from A or D: {distances}")
    # Expected: {'A': 0, 'D': 0, 'B': 1, 'C': 1, 'E': 1, 'F': 2}
