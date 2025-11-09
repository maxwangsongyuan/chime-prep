# Rotting Oranges (LC 994)

**Difficulty**: Medium
**Topics**: BFS, Grid, Queue
**Chime Frequency**: ⭐⭐⭐⭐ High (Onsite)

## Problem

In a grid, each cell can be:
- 0: Empty
- 1: Fresh orange
- 2: Rotten orange

Every minute, any fresh orange adjacent (4-directionally) to a rotten orange becomes rotten.

Return minimum minutes until no fresh oranges remain, or -1 if impossible.

**Input**: `grid` - m×n matrix
**Output**: Integer (minutes elapsed, or -1)

**Constraints**:
- m, n ≤ 10
- grid[i][j] is 0, 1, or 2

## Examples

```python
Input: [[2,1,1],
        [1,1,0],
        [0,1,1]]
Output: 4

Explanation:
  Minute 0: [[2,1,1],    Minute 1: [[2,2,1],    Minute 2: [[2,2,2],
             [1,1,0],               [2,1,0],               [2,2,0],
             [0,1,1]]               [0,1,1]]               [0,1,1]]

  Minute 3: [[2,2,2],    Minute 4: [[2,2,2],
             [2,2,0],               [2,2,0],
             [0,2,1]]               [0,2,2]]

Input: [[2,1,1],
        [0,1,1],
        [1,0,1]]
Output: -1
Explanation: Fresh orange at (2,0) is isolated
```

## Approach: Multi-Source BFS

**Idea**: Start BFS from all initial rotten oranges simultaneously, spread level-by-level

**Time**: O(mn)
**Space**: O(mn) for queue

**Algorithm**:
1. Count fresh oranges, add all rotten to queue
2. BFS level-by-level (each level = 1 minute)
3. For each rotten, rot adjacent fresh oranges
4. If fresh count reaches 0, return minutes; else return -1

**Key Insight**: Multi-source BFS = start with all sources in queue at once

## Interview Tips

**If asked "Why BFS not DFS?"**:
> "We need level-by-level spreading to track time accurately. BFS processes all oranges at the same distance (time) together."

**If asked "How to track time?"**:
> "Use level-by-level BFS. Each level represents one minute. Process all oranges in current level before moving to next."

## Chime Context

- High frequency in onsite rounds
- Tests: multi-source BFS, grid traversal, time simulation
- Common follow-up: "What if oranges can spread diagonally?"
