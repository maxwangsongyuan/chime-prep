# Course Schedule II (LC 210)

**Difficulty**: Medium
**Topics**: Graph, Topological Sort, DFS, BFS
**Chime Frequency**: ⭐⭐⭐⭐ High (Onsite)

## Problem

Return the ordering of courses you should take to finish all courses. If impossible, return [].

**Input**:
- `numCourses`: total number of courses (labeled 0 to numCourses-1)
- `prerequisites`: array of pairs [a, b] where b must be taken before a

**Output**: Array representing a valid course order, or [] if impossible

**Constraints**:
- 1 ≤ numCourses ≤ 2000
- 0 ≤ prerequisites.length ≤ numCourses * (numCourses - 1)
- All pairs are unique

## Examples

```python
Input: numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,2,1,3] or [0,1,2,3]
Explanation:
  - Take course 0 first
  - Then can take 1 or 2 (both depend only on 0)
  - Finally take 3 (depends on 1 and 2)

Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: []
Explanation: Cycle detected (0→1→0), impossible to complete
```

## Approach 1: DFS with Cycle Detection

**Idea**: Build adjacency list, use DFS with 3 states (unvisited/visiting/visited) to detect cycles and build topological order

**Time**: O(V + E) where V = courses, E = prerequisites
**Space**: O(V + E) for graph + recursion stack

**States**:
- 0 = unvisited (white)
- 1 = visiting (gray) - in current DFS path
- 2 = visited (black) - completely processed

**Pros**: Natural recursion, easy cycle detection
**Cons**: Post-order traversal means result needs reversing

## Approach 2: Kahn's Algorithm (BFS Topological Sort)

**Idea**: Start with courses having no prerequisites (in-degree=0), process level-by-level, removing edges

**Time**: O(V + E)
**Space**: O(V + E)

**Algorithm**:
1. Calculate in-degree for each course
2. Queue all courses with in-degree = 0
3. Process queue: add to result, decrement neighbors' in-degree
4. If result.length < numCourses, cycle exists

**Pros**: Intuitive BFS, no reversal needed
**Cons**: Need to track in-degrees

## Comparison

| Approach | Time | Space | Cycle Detection | Result Order |
|----------|------|-------|-----------------|--------------|
| DFS | O(V+E) | O(V+E) | 3 states | Needs reverse |
| Kahn's BFS | O(V+E) | O(V+E) | Count check | Natural order |

## Interview Tips

**If asked "How to detect cycle?"**:
> "In DFS: if we revisit a node in the current path (state=visiting), we have a cycle. In BFS: if processed nodes < total nodes, remaining nodes form a cycle."

**If asked "Why topological sort?"**:
> "Topological sort gives a linear ordering of vertices such that for every directed edge u→v, u comes before v. This is exactly what we need for prerequisite dependencies."

## Chime Context

- **High frequency** in onsite rounds
- Follow-up: "What if some courses have multiple valid orders?"
- System design: Course recommendation system with dependencies

