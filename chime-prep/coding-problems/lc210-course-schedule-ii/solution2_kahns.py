"""
Course Schedule II - Approach 2: Kahn's Algorithm (BFS)
Time: O(V + E), Space: O(V + E)

Uses BFS with in-degree tracking for topological sort.
"""

from collections import deque, defaultdict

def findOrder(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Find valid course order using Kahn's algorithm (BFS topological sort).

    Time: O(V + E) where V = numCourses, E = prerequisites
    Space: O(V + E) for graph + queue
    """
    # Build adjacency list and in-degree count
    graph = defaultdict(list)
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Start with courses having no prerequisites
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    result = []

    while queue:
        course = queue.popleft()
        result.append(course)

        # Reduce in-degree for neighbors
        for neighbor in graph[course]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If all courses processed, no cycle
    return result if len(result) == numCourses else []


def findOrder_verbose(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Finding course order for {numCourses} courses (Kahn's)")
    print(f"Prerequisites: {prerequisites}")
    print(f"{'='*60}")

    # Build adjacency list and in-degree
    graph = defaultdict(list)
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    print(f"\nAdjacency List (prereq → courses):")
    for course in range(numCourses):
        if graph[course]:
            print(f"  {course} → {graph[course]}")

    print(f"\nInitial In-Degrees:")
    for i, deg in enumerate(in_degree):
        print(f"  Course {i}: {deg} prerequisite(s)")

    # Start with courses having no prerequisites
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    result = []

    print(f"\nInitial Queue (in-degree = 0): {list(queue)}")

    print(f"\n{'='*60}")
    print("BFS Processing:")
    print(f"{'='*60}")

    step = 1
    while queue:
        print(f"\nStep {step}:")
        print(f"  Queue: {list(queue)}")

        course = queue.popleft()
        result.append(course)
        print(f"  → Process course {course}")
        print(f"  → Result so far: {result}")

        # Reduce in-degree for neighbors
        neighbors = graph[course]
        if neighbors:
            print(f"  → Neighbors to update: {neighbors}")
            for neighbor in neighbors:
                old_degree = in_degree[neighbor]
                in_degree[neighbor] -= 1
                new_degree = in_degree[neighbor]
                print(f"     Course {neighbor}: in-degree {old_degree} → {new_degree}")

                if new_degree == 0:
                    queue.append(neighbor)
                    print(f"     ✓ Course {neighbor} ready (added to queue)")
        else:
            print(f"  → No neighbors")

        step += 1

    print(f"\n{'='*60}")
    print(f"Final Result: {result}")
    print(f"Courses processed: {len(result)}/{numCourses}")

    if len(result) < numCourses:
        print(f"✗ Cycle detected! Remaining courses have circular dependencies")
        print(f"Courses not processed: {[i for i in range(numCourses) if in_degree[i] > 0]}")
        print(f"{'='*60}")
        return []

    print(f"✓ All courses processed successfully")
    print(f"{'='*60}")
    return result


# Test cases
if __name__ == "__main__":
    print("Testing Kahn's Algorithm Solution:")
    print("=" * 60)

    # Test 1: Basic case
    result1 = findOrder(4, [[1,0],[2,0],[3,1],[3,2]])
    assert len(result1) == 4
    assert result1[0] == 0
    assert result1.index(1) < result1.index(3)
    assert result1.index(2) < result1.index(3)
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

    # Test 5: Multiple starting points
    result5 = findOrder(5, [[1,0],[2,0],[3,1],[4,2]])
    assert len(result5) == 5
    assert result5[0] == 0
    print(f"✓ Test 5: Multiple paths → {result5}")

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
    print("  - Build graph + in-degree: O(E)")
    print("  - Initialize queue: O(V)")
    print("  - BFS: each course processed once → O(V)")
    print("  - Each edge examined once → O(E)")
    print("  - Total: O(V + E)")
    print("\nSpace Complexity: O(V + E)")
    print("  - Adjacency list: O(V + E)")
    print("  - In-degree array: O(V)")
    print("  - Queue: O(V) worst case")
    print("  - Result array: O(V)")
    print("  - Total: O(V + E)")
    print("\nKey Insights:")
    print("  - In-degree = number of incoming edges (prerequisites)")
    print("  - Start with courses having in-degree = 0 (no prereqs)")
    print("  - When processing course, 'remove' its outgoing edges")
    print("    by decrementing neighbors' in-degrees")
    print("  - If neighbor's in-degree becomes 0, all its prereqs done")
    print("  - Cycle detection: if processed < total, remaining have cycle")
    print("\nAdvantages over DFS:")
    print("  - No recursion (better for large graphs)")
    print("  - Result in natural order (no reversal)")
    print("  - Intuitive level-by-level processing")
    print("  - Easy to understand and explain")
    print("\nWhen to use:")
    print("  - When asked for 'iterative' solution")
    print("  - When explaining to non-technical interviewer")
    print("  - When avoiding recursion depth issues")
    print("  - Good alternative if DFS seems complex")
