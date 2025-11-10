"""
LC 210 - Course Schedule II
Difficulty: Medium
Topics: Graph, Topological Sort, DFS, BFS
Chime Frequency: ⭐⭐⭐⭐ High

There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1.
You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that
you must take course bi first if you want to take course ai.

Return the ordering of courses you should take to finish all courses.
If there are many valid answers, return any of them.
If it is impossible to finish all courses, return an empty array.

Example 1:
Input: numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]
Explanation: There are 2 courses. To take course 1, you should have finished course 0.
So the correct course order is [0,1].

Example 2:
Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,2,1,3] or [0,1,2,3]
Explanation: There are 4 courses. To take course 3 you should have finished both courses 1 and 2.
Both [0,1,2,3] and [0,2,1,3] are valid answers.

Example 3:
Input: numCourses = 1, prerequisites = []
Output: [0]

Chime Context:
- Common in system dependency questions
- Tests understanding of DAG and cycle detection
- May be extended to "what if courses have time costs?"
"""

from collections import deque


def findOrder_kahn(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Topological sort using Kahn's algorithm (BFS with in-degree).

    Time: O(V + E) - V courses, E prerequisites
    Space: O(V + E) - graph + in-degree + queue

    Approach:
    1. Build adjacency list graph
    2. Calculate in-degree for each course
    3. Start with courses that have no prerequisites (in-degree 0)
    4. Process courses, reducing in-degree of dependent courses
    5. If processed all courses → valid order, else cycle exists
    """
    # Build adjacency list: prereq -> [courses that depend on it]
    graph = {i: [] for i in range(numCourses)}
    in_degree = {i: 0 for i in range(numCourses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Start with courses that have no prerequisites
    queue = deque([course for course in range(numCourses) if in_degree[course] == 0])
    order = []

    while queue:
        course = queue.popleft()
        order.append(course)

        # Reduce in-degree of courses that depend on current course
        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    # If processed all courses, return order; else cycle exists
    return order if len(order) == numCourses else []


def findOrder_dfs(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Topological sort using DFS (post-order with cycle detection).

    Time: O(V + E)
    Space: O(V + E)

    Approach:
    1. Build adjacency list graph
    2. Use 3-color DFS for cycle detection
    3. Add courses to result AFTER exploring all dependencies (post-order)
    4. Reverse result to get correct order
    """
    # Build adjacency list
    graph = {i: [] for i in range(numCourses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    # 3-color cycle detection
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {i: WHITE for i in range(numCourses)}
    order = []
    has_cycle = False

    def dfs(course):
        nonlocal has_cycle

        if color[course] == GRAY:
            # Back edge = cycle detected
            has_cycle = True
            return

        if color[course] == BLACK:
            # Already processed
            return

        # Mark as exploring
        color[course] = GRAY

        # Explore all dependent courses
        for next_course in graph[course]:
            dfs(next_course)
            if has_cycle:
                return

        # Mark as done
        color[course] = BLACK
        # Add to result AFTER exploring all dependencies
        order.append(course)

    # Process all courses
    for course in range(numCourses):
        if color[course] == WHITE:
            dfs(course)
            if has_cycle:
                return []

    # Reverse for correct topological order
    return order[::-1]


def findOrder_verbose(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Verbose version with detailed logging (Kahn's algorithm).
    """
    print(f"\n{'='*60}")
    print(f"Course Schedule II - Kahn's Algorithm")
    print(f"{'='*60}")
    print(f"Number of courses: {numCourses}")
    print(f"Prerequisites: {prerequisites}")

    # Build graph
    graph = {i: [] for i in range(numCourses)}
    in_degree = {i: 0 for i in range(numCourses)}

    print(f"\nBuilding graph...")
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1
        print(f"  Course {prereq} → Course {course}")

    print(f"\nIn-degree:")
    for course in range(numCourses):
        deps = [p for p, c in prerequisites if c == course]
        print(f"  Course {course}: {in_degree[course]} prerequisites {deps if deps else '(none)'}")

    # Find starting courses
    start_courses = [c for c in range(numCourses) if in_degree[c] == 0]
    print(f"\nStarting courses (no prerequisites): {start_courses}")

    queue = deque(start_courses)
    order = []
    step = 1

    print(f"\n{'='*60}")
    print("Processing courses:")
    print(f"{'='*60}")

    while queue:
        course = queue.popleft()
        order.append(course)

        print(f"\nStep {step}: Take course {course}")
        print(f"  Current order: {order}")

        # Update dependent courses
        for next_course in graph[course]:
            in_degree[next_course] -= 1
            print(f"  → Course {next_course} in-degree: {in_degree[next_course] + 1} → {in_degree[next_course]}")

            if in_degree[next_course] == 0:
                queue.append(next_course)
                print(f"  → Course {next_course} ready! Added to queue")

        if queue:
            print(f"  Queue: {list(queue)}")

        step += 1

    print(f"\n{'='*60}")
    print("Result:")
    print(f"{'='*60}")

    if len(order) == numCourses:
        print(f"✓ Valid course order: {order}")
        print(f"  Processed all {numCourses} courses")

        # Verify order
        print(f"\nVerification:")
        taken = set()
        for i, course in enumerate(order):
            prereqs = [p for p, c in prerequisites if c == course]
            if all(p in taken for p in prereqs):
                print(f"  Step {i+1}: Course {course} ✓ (prerequisites {prereqs if prereqs else 'none'} satisfied)")
            else:
                print(f"  Step {i+1}: Course {course} ✗ (missing prerequisites)")
            taken.add(course)
    else:
        print(f"✗ Impossible to finish all courses (cycle detected)")
        print(f"  Processed: {len(order)}/{numCourses} courses")
        print(f"  Stuck courses: {[c for c in range(numCourses) if c not in order]}")
        order = []

    print(f"{'='*60}")

    return order


# Test cases
if __name__ == "__main__":
    print("Testing Kahn's Algorithm:")
    print("=" * 60)

    # Test 1: Simple linear dependency
    assert findOrder_kahn(2, [[1, 0]]) == [0, 1]
    print("✓ Test 1: Linear dependency → [0, 1]")

    # Test 2: Multiple valid orders
    result2 = findOrder_kahn(4, [[1,0], [2,0], [3,1], [3,2]])
    assert len(result2) == 4 and result2[0] == 0
    print(f"✓ Test 2: Multiple valid orders → {result2}")

    # Test 3: Single course
    assert findOrder_kahn(1, []) == [0]
    print("✓ Test 3: Single course → [0]")

    # Test 4: Cycle (impossible)
    assert findOrder_kahn(2, [[0, 1], [1, 0]]) == []
    print("✓ Test 4: Cycle → [] (impossible)")

    # Test 5: Complex DAG
    result5 = findOrder_kahn(6, [[1,0], [2,0], [3,1], [3,2], [4,3], [5,3]])
    assert len(result5) == 6 and result5[0] == 0
    print(f"✓ Test 5: Complex DAG → {result5}")

    # Test 6: No prerequisites
    result6 = findOrder_kahn(3, [])
    assert len(result6) == 3
    print(f"✓ Test 6: No prerequisites → {result6}")

    # Test 7: All courses depend on course 0
    result7 = findOrder_kahn(4, [[1,0], [2,0], [3,0]])
    assert result7[0] == 0 and len(result7) == 4
    print(f"✓ Test 7: All depend on course 0 → {result7}")

    print("\n" + "=" * 60)
    print("Testing DFS Algorithm:")
    print("=" * 60)

    # Test DFS version
    assert findOrder_dfs(2, [[1, 0]]) == [0, 1]
    print("✓ Test 1 (DFS): Linear dependency → [0, 1]")

    result_dfs2 = findOrder_dfs(4, [[1,0], [2,0], [3,1], [3,2]])
    assert len(result_dfs2) == 4 and result_dfs2[0] == 0
    print(f"✓ Test 2 (DFS): Multiple valid orders → {result_dfs2}")

    assert findOrder_dfs(2, [[0, 1], [1, 0]]) == []
    print("✓ Test 4 (DFS): Cycle → [] (impossible)")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    findOrder_verbose(4, [[1,0], [2,0], [3,1], [3,2]])

    # Compare algorithms
    print("\n" + "=" * 60)
    print("Algorithm Comparison:")
    print("=" * 60)

    test_case = (6, [[1,0], [2,0], [3,1], [3,2], [4,3], [5,3]])
    kahn_result = findOrder_kahn(*test_case)
    dfs_result = findOrder_dfs(*test_case)

    print(f"Kahn's (BFS): {kahn_result}")
    print(f"DFS:          {dfs_result}")
    print(f"Both valid: {len(kahn_result) == len(dfs_result) == 6}")

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(V + E)")
    print("  - V = number of courses")
    print("  - E = number of prerequisites")
    print("  - Build graph: O(E)")
    print("  - Process each course once: O(V)")
    print("  - Process each edge once: O(E)")
    print("\nSpace Complexity: O(V + E)")
    print("  - Adjacency list: O(V + E)")
    print("  - In-degree array (Kahn's): O(V)")
    print("  - Queue (Kahn's): O(V)")
    print("  - Recursion stack (DFS): O(V)")
    print("  - Color/visited tracking: O(V)")

    print("\n" + "=" * 60)
    print("When to Use Each Approach:")
    print("=" * 60)
    print("Kahn's Algorithm (BFS):")
    print("  ✓ More intuitive (start with no dependencies)")
    print("  ✓ Natural cycle detection (count processed)")
    print("  ✓ Easy to track 'levels' or 'rounds'")
    print("  ✓ Better for parallel processing scenarios")
    print("\nDFS Approach:")
    print("  ✓ More concise code")
    print("  ✓ Natural for recursive problems")
    print("  ✓ Can track paths more easily")
    print("  ✓ Familiar pattern if you know DFS well")

    print("\n" + "=" * 60)
    print("Common Interview Follow-ups:")
    print("=" * 60)
    print("1. What if courses have different durations?")
    print("   → Use Kahn's with level tracking (BFS levels = time units)")
    print("\n2. What if you can take multiple courses simultaneously?")
    print("   → Return list of sets, where each set is courses at same level")
    print("\n3. How to find the LONGEST path in the course graph?")
    print("   → DP on DAG: dp[course] = max(dp[prereq]) + 1")
    print("\n4. What if some courses are optional?")
    print("   → Modify to only check reachability from required courses")

    print("\n" + "=" * 60)
    print("Chime Interview Tips:")
    print("=" * 60)
    print("• Always clarify: can courses be taken in parallel?")
    print("• Ask about constraints: max number of courses?")
    print("• Discuss both algorithms and trade-offs")
    print("• Mention: 'This is topological sort on a DAG'")
    print("• Common extension: weighted edges (course duration)")
