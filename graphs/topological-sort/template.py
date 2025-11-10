"""
Topological Sort Template - Practice File

TODO: Implement topological sorting algorithms
- DFS-based (post-order)
- Kahn's algorithm (BFS-based)
- Cycle detection
"""

def topological_sort_dfs(graph):
    """
    Topological sort using DFS (post-order).

    Args:
        graph: dict mapping node -> list of neighbors (directed)

    Returns:
        List of nodes in topological order, or None if cycle exists
    """
    # TODO: Initialize visited set

    # TODO: Initialize recursion stack for cycle detection

    # TODO: Initialize result list

    # TODO: Define helper dfs function
    #     if node in rec_stack: return False (cycle!)
    #     if node in visited: return True (already processed)
    #     add node to rec_stack
    #     for each neighbor:
    #         if not dfs(neighbor): return False
    #     remove node from rec_stack
    #     add node to visited
    #     append node to result (AFTER exploring neighbors)
    #     return True

    # TODO: Call dfs on all unvisited nodes

    # TODO: Return reversed result (or None if cycle)

    pass


def topological_sort_kahn(graph):
    """
    Topological sort using Kahn's algorithm (BFS).

    Args:
        graph: dict mapping node -> list of neighbors (directed)

    Returns:
        List of nodes in topological order, or None if cycle exists
    """
    # TODO: Calculate in-degree for all nodes
    #     in_degree = {node: 0 for node in graph}
    #     for node in graph:
    #         for neighbor in graph[node]:
    #             in_degree[neighbor] += 1

    # TODO: Initialize queue with nodes that have in-degree 0

    # TODO: Initialize result list

    # TODO: Process queue
    #     while queue:
    #         pop node from queue
    #         add to result
    #         for each neighbor:
    #             reduce in-degree by 1
    #             if in-degree becomes 0: add to queue

    # TODO: Check if all nodes processed (no cycle)
    #     return result if len(result) == len(graph) else None

    pass


def has_cycle_directed(graph):
    """
    Detect cycle in directed graph.

    Args:
        graph: dict mapping node -> list of neighbors

    Returns:
        True if cycle exists, False otherwise
    """
    # TODO: Use 3-color DFS
    # WHITE (0) = unvisited
    # GRAY (1) = currently exploring
    # BLACK (2) = completely explored

    # TODO: Initialize color dict

    # TODO: Define helper dfs function
    #     if color is GRAY: return True (back edge = cycle)
    #     if color is BLACK: return False (already done)
    #     mark as GRAY
    #     for each neighbor:
    #         if dfs(neighbor): return True
    #     mark as BLACK
    #     return False

    # TODO: Call dfs on all unvisited nodes

    pass


def can_finish_courses(num_courses, prerequisites):
    """
    Determine if you can finish all courses given prerequisites.
    (LC 207 - Course Schedule)

    Args:
        num_courses: int, number of courses (0 to num_courses-1)
        prerequisites: list of [course, prereq] pairs

    Returns:
        True if possible to finish all courses, False otherwise
    """
    # TODO: Build adjacency list from prerequisites

    # TODO: Use topological sort (Kahn's or DFS)
    #     If topological order exists → can finish
    #     If cycle exists → cannot finish

    pass


def find_course_order(num_courses, prerequisites):
    """
    Return the ordering of courses you should take to finish all courses.
    (LC 210 - Course Schedule II)

    Args:
        num_courses: int
        prerequisites: list of [course, prereq] pairs

    Returns:
        List of course order, or empty list if impossible
    """
    # TODO: Build adjacency list

    # TODO: Run topological sort

    # TODO: Return order (or empty list if None)

    pass


def all_topological_orders(graph):
    """
    Find ALL possible topological orderings using backtracking.

    Args:
        graph: dict mapping node -> list of neighbors

    Returns:
        List of all possible topological orderings
    """
    # TODO: Calculate in-degree for all nodes

    # TODO: Initialize result list and current path

    # TODO: Define backtracking function
    #     if len(current) == len(graph): add to result and return
    #     for each node in graph:
    #         if node not in current and in_degree[node] == 0:
    #             add node to current
    #             reduce in_degree of neighbors
    #             recurse
    #             remove node from current (backtrack)
    #             restore in_degree of neighbors

    # TODO: Start backtracking

    pass


# Test your implementation
if __name__ == "__main__":
    # Example DAG
    dag = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D'],
        'D': []
    }

    # Test DFS topological sort
    topo_dfs = topological_sort_dfs(dag)
    print(f"DFS topological order: {topo_dfs}")
    # Expected: ['A', 'C', 'B', 'D'] or ['A', 'B', 'C', 'D']

    # Test Kahn's algorithm
    topo_kahn = topological_sort_kahn(dag)
    print(f"Kahn's topological order: {topo_kahn}")
    # Expected: ['A', 'B', 'C', 'D'] or ['A', 'C', 'B', 'D']

    # Test cycle detection
    # Graph with cycle
    graph_with_cycle = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A']
    }
    has_cycle = has_cycle_directed(graph_with_cycle)
    print(f"Graph with cycle: {has_cycle}")
    # Expected: True

    # DAG (no cycle)
    has_cycle_dag = has_cycle_directed(dag)
    print(f"DAG has cycle: {has_cycle_dag}")
    # Expected: False

    # Test course schedule
    # Prerequisites: [[1,0], [2,0], [3,1], [3,2]]
    # Course 1 needs 0, Course 2 needs 0, Course 3 needs 1 and 2
    can_finish = can_finish_courses(4, [[1,0], [2,0], [3,1], [3,2]])
    print(f"Can finish courses: {can_finish}")
    # Expected: True

    # Test course order
    course_order = find_course_order(4, [[1,0], [2,0], [3,1], [3,2]])
    print(f"Course order: {course_order}")
    # Expected: [0, 1, 2, 3] or [0, 2, 1, 3]

    # Test all topological orders
    small_dag = {
        'A': ['C'],
        'B': ['C'],
        'C': []
    }
    all_orders = all_topological_orders(small_dag)
    print(f"All topological orders: {all_orders}")
    # Expected: [['A', 'B', 'C'], ['B', 'A', 'C']]

    # Cycle in course schedule
    cannot_finish = can_finish_courses(2, [[0,1], [1,0]])
    print(f"Can finish circular prerequisites: {cannot_finish}")
    # Expected: False
