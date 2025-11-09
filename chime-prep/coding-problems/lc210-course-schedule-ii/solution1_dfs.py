"""
Course Schedule II - Approach 1: DFS with Cycle Detection
Time: O(V + E), Space: O(V + E)

Uses 3-state DFS to detect cycles and build topological order.
"""

def findOrder(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Find valid course order using DFS topological sort.

    Time: O(V + E) where V = numCourses, E = prerequisites
    Space: O(V + E) for graph + recursion stack
    """
    # Build adjacency list
    graph = {i: [] for i in range(numCourses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # States: 0=unvisited, 1=visiting, 2=visited
    state = [0] * numCourses
    result = []

    def dfs(course: int) -> bool:
        """
        DFS to detect cycle and build topological order.
        Returns False if cycle detected.
        """
        if state[course] == 1:  # Cycle detected
            return False
        if state[course] == 2:  # Already processed
            return True

        # Mark as visiting
        state[course] = 1

        # Visit all neighbors
        for neighbor in graph[course]:
            if not dfs(neighbor):
                return False

        # Mark as visited and add to result (post-order)
        state[course] = 2
        result.append(course)
        return True

    # Try DFS from each unvisited course
    for course in range(numCourses):
        if state[course] == 0:
            if not dfs(course):
                return []  # Cycle detected

    # Reverse because we added in post-order
    return result[::-1]


def findOrder_verbose(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Finding course order for {numCourses} courses")
    print(f"Prerequisites: {prerequisites}")
    print(f"{'='*60}")

    # Build adjacency list
    graph = {i: [] for i in range(numCourses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    print(f"\nAdjacency List (prereq → courses):")
    for course, neighbors in sorted(graph.items()):
        if neighbors:
            print(f"  {course} → {neighbors}")

    # States: 0=unvisited, 1=visiting, 2=visited
    state = [0] * numCourses
    result = []
    dfs_order = []  # Track DFS call order

    def dfs(course: int, indent: int = 0) -> bool:
        prefix = "  " * indent
        dfs_order.append(course)
        print(f"\n{prefix}→ DFS({course})")

        if state[course] == 1:
            print(f"{prefix}  ✗ Cycle detected! (already visiting)")
            return False
        if state[course] == 2:
            print(f"{prefix}  ✓ Already visited (skip)")
            return True

        # Mark as visiting
        state[course] = 1
        print(f"{prefix}  State[{course}] = visiting")

        # Visit neighbors
        neighbors = graph[course]
        if neighbors:
            print(f"{prefix}  Neighbors: {neighbors}")
            for neighbor in neighbors:
                if not dfs(neighbor, indent + 1):
                    return False
        else:
            print(f"{prefix}  No neighbors")

        # Mark as visited
        state[course] = 2
        result.append(course)
        print(f"{prefix}  State[{course}] = visited")
        print(f"{prefix}  Added to result: {course}")
        return True

    # Try DFS from each unvisited course
    print(f"\n{'='*60}")
    print("Starting DFS from each unvisited course:")
    print(f"{'='*60}")

    for course in range(numCourses):
        if state[course] == 0:
            print(f"\n--- Starting DFS from course {course} ---")
            if not dfs(course):
                print(f"\n{'='*60}")
                print("Result: [] (cycle detected)")
                print(f"{'='*60}")
                return []

    print(f"\n{'='*60}")
    print(f"DFS call order: {dfs_order}")
    print(f"Post-order result: {result}")
    print(f"Reversed (final): {result[::-1]}")
    print(f"{'='*60}")

    return result[::-1]


# Test cases
if __name__ == "__main__":
    print("Testing DFS Solution:")
    print("=" * 60)

    # Test 1: Basic case with multiple valid orders
    result1 = findOrder(4, [[1,0],[2,0],[3,1],[3,2]])
    assert len(result1) == 4
    assert result1[0] == 0  # Must start with 0
    assert result1.index(1) < result1.index(3)  # 1 before 3
    assert result1.index(2) < result1.index(3)  # 2 before 3
    print(f"✓ Test 1: Basic case → {result1}")

    # Test 2: Cycle detection
    result2 = findOrder(2, [[1,0],[0,1]])
    assert result2 == []
    print("✓ Test 2: Cycle detected → []")

    # Test 3: No prerequisites
    result3 = findOrder(3, [])
    assert len(result3) == 3
    print(f"✓ Test 3: No prerequisites → {result3}")

    # Test 4: Linear chain
    result4 = findOrder(4, [[1,0],[2,1],[3,2]])
    assert result4 == [0,1,2,3]
    print(f"✓ Test 4: Linear chain → {result4}")

    # Test 5: Complex graph
    result5 = findOrder(6, [[1,0],[2,0],[3,1],[4,1],[5,2],[5,3]])
    assert len(result5) == 6
    assert result5[0] == 0
    print(f"✓ Test 5: Complex graph → {result5}")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Test 1")
    print("=" * 60)
    findOrder_verbose(4, [[1,0],[2,0],[3,1],[3,2]])

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Cycle Detection")
    print("=" * 60)
    findOrder_verbose(2, [[1,0],[0,1]])

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(V + E)")
    print("  - V = numCourses, E = prerequisites")
    print("  - Build graph: O(E)")
    print("  - DFS visits each course once: O(V)")
    print("  - DFS processes each edge once: O(E)")
    print("  - Total: O(V + E)")
    print("\nSpace Complexity: O(V + E)")
    print("  - Adjacency list: O(V + E)")
    print("  - State array: O(V)")
    print("  - Result array: O(V)")
    print("  - Recursion stack: O(V) worst case")
    print("  - Total: O(V + E)")
    print("\nKey Insights:")
    print("  - 3 states distinguish between:")
    print("    0 (unvisited): not explored yet")
    print("    1 (visiting): in current DFS path")
    print("    2 (visited): completely processed")
    print("  - Cycle detection: if we see state=1, we're revisiting")
    print("    a node in the current path → cycle!")
    print("  - Post-order traversal: add to result AFTER visiting")
    print("    all neighbors, then reverse at the end")
    print("\nWhen to use:")
    print("  - Default choice for topological sort")
    print("  - When comfortable with recursion")
    print("  - When cycle detection is important")
