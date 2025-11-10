"""
LC 200 - Number of Islands
Difficulty: Medium
Topics: BFS, DFS, Grid Traversal

Given an m x n 2D binary grid which represents a map of '1's (land) and '0's (water),
return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally
or vertically. You may assume all four edges of the grid are all surrounded by water.

Example 1:
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1

Example 2:
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
"""

from collections import deque

def numIslands(grid: list[list[str]]) -> int:
    """
    Count number of islands using BFS.

    Time: O(m * n) - visit each cell once
    Space: O(min(m, n)) - queue size in worst case
    """
    if not grid or not grid[0]:
        return 0

    m, n = len(grid), len(grid[0])
    islands = 0

    def bfs(row, col):
        """BFS to mark all connected land as visited."""
        queue = deque([(row, col)])
        grid[row][col] = '0'  # Mark as visited

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # Check bounds and if it's land
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == '1':
                    grid[nr][nc] = '0'  # Mark as visited
                    queue.append((nr, nc))

    # Scan grid for islands
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                bfs(i, j)  # Explore entire island
                islands += 1

    return islands


def numIslands_verbose(grid: list[list[str]]) -> int:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print("Number of Islands - BFS Solution")
    print(f"{'='*60}")

    if not grid or not grid[0]:
        return 0

    m, n = len(grid), len(grid[0])

    print(f"\nInitial Grid ({m}x{n}):")
    for i, row in enumerate(grid):
        print(f"  Row {i}: {' '.join(row)}")

    islands = 0
    original_grid = [row[:] for row in grid]  # Deep copy for display

    def bfs(start_row, start_col):
        """BFS to explore entire island."""
        print(f"\n  Starting BFS from ({start_row}, {start_col})")
        queue = deque([(start_row, start_col)])
        grid[start_row][start_col] = '0'
        cells_explored = [(start_row, start_col)]

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        dir_names = ['→', '↓', '←', '↑']

        while queue:
            r, c = queue.popleft()
            print(f"    Processing ({r},{c})")

            for (dr, dc), dir_name in zip(directions, dir_names):
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == '1':
                    print(f"      {dir_name} Found land at ({nr},{nc}) - adding to queue")
                    grid[nr][nc] = '0'
                    queue.append((nr, nc))
                    cells_explored.append((nr, nc))

        print(f"  Island cells: {cells_explored}")
        print(f"  Island size: {len(cells_explored)}")

    print(f"\n{'='*60}")
    print("Finding Islands:")
    print(f"{'='*60}")

    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                islands += 1
                print(f"\n--- Island #{islands} ---")
                bfs(i, j)

    print(f"\n{'='*60}")
    print("Final Result:")
    print(f"{'='*60}")
    print(f"Total islands found: {islands}")

    print(f"\nOriginal Grid:")
    for i, row in enumerate(original_grid):
        print(f"  Row {i}: {' '.join(row)}")

    print(f"{'='*60}")

    return islands


# Alternative: DFS solution for comparison
def numIslands_dfs(grid: list[list[str]]) -> int:
    """
    Count islands using DFS (recursion).

    Time: O(m * n)
    Space: O(m * n) - recursion stack in worst case
    """
    if not grid or not grid[0]:
        return 0

    m, n = len(grid), len(grid[0])
    islands = 0

    def dfs(row, col):
        """DFS to mark all connected land."""
        if row < 0 or row >= m or col < 0 or col >= n or grid[row][col] == '0':
            return

        grid[row][col] = '0'  # Mark visited

        # Explore all 4 directions
        dfs(row + 1, col)  # Down
        dfs(row - 1, col)  # Up
        dfs(row, col + 1)  # Right
        dfs(row, col - 1)  # Left

    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                dfs(i, j)
                islands += 1

    return islands


# Test cases
if __name__ == "__main__":
    print("Testing BFS Solution:")
    print("=" * 60)

    # Test 1: Single large island
    grid1 = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    assert numIslands([row[:] for row in grid1]) == 1
    print("✓ Test 1: Single large island → 1")

    # Test 2: Three islands
    grid2 = [
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]
    assert numIslands([row[:] for row in grid2]) == 3
    print("✓ Test 2: Three islands → 3")

    # Test 3: No islands
    grid3 = [
        ["0","0","0"],
        ["0","0","0"]
    ]
    assert numIslands([row[:] for row in grid3]) == 0
    print("✓ Test 3: No islands → 0")

    # Test 4: All land (one island)
    grid4 = [
        ["1","1"],
        ["1","1"]
    ]
    assert numIslands([row[:] for row in grid4]) == 1
    print("✓ Test 4: All land → 1")

    # Test 5: Diagonal lands (separate islands)
    grid5 = [
        ["1","0","1"],
        ["0","1","0"],
        ["1","0","1"]
    ]
    assert numIslands([row[:] for row in grid5]) == 5
    print("✓ Test 5: Diagonal lands → 5")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 2")
    print("=" * 60)
    grid_verbose = [
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]
    numIslands_verbose(grid_verbose)

    # Compare BFS vs DFS
    print("\n" + "=" * 60)
    print("BFS vs DFS Comparison:")
    print("=" * 60)

    test_grid = [
        ["1","1","0","0","0"],
        ["1","1","0","0","0"],
        ["0","0","1","0","0"],
        ["0","0","0","1","1"]
    ]

    bfs_result = numIslands([row[:] for row in test_grid])
    dfs_result = numIslands_dfs([row[:] for row in test_grid])

    print(f"BFS result: {bfs_result}")
    print(f"DFS result: {dfs_result}")
    print(f"Both methods give same answer: {bfs_result == dfs_result}")

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(m * n)")
    print("  - m = number of rows")
    print("  - n = number of columns")
    print("  - Visit each cell at most once")
    print("\nSpace Complexity:")
    print("  BFS: O(min(m, n)) - queue size")
    print("  DFS: O(m * n) - recursion stack in worst case")
    print("\nWhen to use BFS vs DFS:")
    print("  BFS: More intuitive for 'spreading' visualization")
    print("  DFS: Simpler code with recursion")
    print("  Both work equally well for this problem!")
