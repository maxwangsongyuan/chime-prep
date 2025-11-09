"""
Rotting Oranges - Multi-Source BFS
Time: O(mn), Space: O(mn)

Start BFS from all initial rotten oranges simultaneously.
"""

from collections import deque

def orangesRotting(grid: list[list[int]]) -> int:
    """
    Find minimum time for all oranges to rot.

    Time: O(mn) where m,n = grid dimensions
    Space: O(mn) for queue
    """
    m, n = len(grid), len(grid[0])
    queue = deque()
    fresh = 0

    # Find all initial rotten oranges and count fresh
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j))
            elif grid[i][j] == 1:
                fresh += 1

    # If no fresh oranges, return 0
    if fresh == 0:
        return 0

    minutes = 0
    directions = [(0,1), (1,0), (0,-1), (-1,0)]

    # BFS level by level
    while queue:
        # Process all oranges at current time
        level_size = len(queue)

        for _ in range(level_size):
            r, c = queue.popleft()

            # Try to rot adjacent fresh oranges
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2  # Rot it
                    fresh -= 1
                    queue.append((nr, nc))

        # Only increment time if we rotted something
        if queue:
            minutes += 1

    # Check if any fresh oranges remain
    return minutes if fresh == 0 else -1


def orangesRotting_verbose(grid: list[list[int]]) -> int:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Rotting Oranges - Multi-Source BFS")
    print(f"{'='*60}")

    m, n = len(grid), len(grid[0])

    print(f"\nInitial Grid ({m}x{n}):")
    for i, row in enumerate(grid):
        symbols = []
        for val in row:
            if val == 0:
                symbols.append('□')  # Empty
            elif val == 1:
                symbols.append('🍊')  # Fresh
            else:
                symbols.append('🤢')  # Rotten
        print(f"  Row {i}: {' '.join(symbols)} → {row}")

    queue = deque()
    fresh = 0

    print(f"\n{'='*60}")
    print("Initialization:")
    print(f"{'='*60}")

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j))
                print(f"  Found rotten at ({i},{j}) → add to queue")
            elif grid[i][j] == 1:
                fresh += 1

    print(f"\nInitial state:")
    print(f"  Rotten oranges: {list(queue)}")
    print(f"  Fresh count: {fresh}")

    if fresh == 0:
        print(f"\nNo fresh oranges! Return 0")
        print(f"{'='*60}")
        return 0

    minutes = 0
    directions = [(0,1), (1,0), (0,-1), (-1,0)]
    dir_names = ['→', '↓', '←', '↑']

    print(f"\n{'='*60}")
    print("BFS Process:")
    print(f"{'='*60}")

    while queue:
        level_size = len(queue)
        print(f"\n--- Minute {minutes} ---")
        print(f"Queue size: {level_size}")
        print(f"Processing: {list(queue)}")

        rotted_this_minute = []

        for _ in range(level_size):
            r, c = queue.popleft()
            print(f"\n  Processing rotten at ({r},{c}):")

            # Try all 4 directions
            for (dr, dc), dir_name in zip(directions, dir_names):
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if grid[nr][nc] == 1:
                        print(f"    {dir_name} ({nr},{nc}): Fresh → Rot it!")
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
                        rotted_this_minute.append((nr, nc))
                    elif grid[nr][nc] == 2:
                        print(f"    {dir_name} ({nr},{nc}): Already rotten")
                    else:
                        print(f"    {dir_name} ({nr},{nc}): Empty")
                else:
                    print(f"    {dir_name}: Out of bounds")

        if rotted_this_minute:
            print(f"\n  Rotted this minute: {rotted_this_minute}")
            print(f"  Fresh remaining: {fresh}")

            # Show grid state
            print(f"\n  Grid after minute {minutes}:")
            for i, row in enumerate(grid):
                symbols = []
                for val in row:
                    if val == 0:
                        symbols.append('□')
                    elif val == 1:
                        symbols.append('🍊')
                    else:
                        symbols.append('🤢')
                print(f"    Row {i}: {' '.join(symbols)}")

        if queue:
            minutes += 1

    print(f"\n{'='*60}")
    print(f"Final Result:")
    print(f"{'='*60}")
    print(f"  Total minutes: {minutes}")
    print(f"  Fresh remaining: {fresh}")

    if fresh > 0:
        print(f"  ✗ Some oranges unreachable!")
        print(f"  Returning: -1")
        print(f"{'='*60}")
        return -1
    else:
        print(f"  ✓ All oranges rotted!")
        print(f"  Returning: {minutes}")
        print(f"{'='*60}")
        return minutes


# Test cases
if __name__ == "__main__":
    print("Testing Multi-Source BFS Solution:")
    print("=" * 60)

    # Test 1: Example case
    grid1 = [[2,1,1],[1,1,0],[0,1,1]]
    assert orangesRotting(grid1) == 4
    print("✓ Test 1: Example case → 4 minutes")

    # Test 2: Impossible case
    grid2 = [[2,1,1],[0,1,1],[1,0,1]]
    assert orangesRotting(grid2) == -1
    print("✓ Test 2: Isolated orange → -1")

    # Test 3: No fresh oranges
    grid3 = [[0,2]]
    assert orangesRotting(grid3) == 0
    print("✓ Test 3: No fresh oranges → 0")

    # Test 4: All fresh (no rotten)
    grid4 = [[1]]
    assert orangesRotting(grid4) == -1
    print("✓ Test 4: All fresh, no rotten → -1")

    # Test 5: Multiple rotten sources
    grid5 = [[2,1,1],[1,1,1],[1,1,2]]
    assert orangesRotting(grid5) == 2
    print("✓ Test 5: Multiple sources → 2 minutes")

    # Test 6: Single rotten, single fresh
    grid6 = [[2,1]]
    assert orangesRotting(grid6) == 1
    print("✓ Test 6: Adjacent → 1 minute")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example Case")
    print("=" * 60)
    grid_verbose = [[2,1,1],[1,1,0],[0,1,1]]
    orangesRotting_verbose(grid_verbose)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Impossible Case")
    print("=" * 60)
    grid_impossible = [[2,1,1],[0,1,1],[1,0,1]]
    orangesRotting_verbose(grid_impossible)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Multiple Sources")
    print("=" * 60)
    grid_multi = [[2,1,1],[1,1,1],[1,1,2]]
    orangesRotting_verbose(grid_multi)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(mn)")
    print("  - m = rows, n = columns")
    print("  - Initial scan to find rotten/fresh: O(mn)")
    print("  - BFS visits each cell at most once: O(mn)")
    print("  - Total: O(mn)")
    print("\nSpace Complexity: O(mn)")
    print("  - Queue can hold up to mn cells")
    print("  - Worst case: all cells are rotten initially")
    print("\nKey Algorithm: Multi-Source BFS")
    print("  1. Initialize:")
    print("     - Add ALL initial rotten oranges to queue")
    print("     - Count fresh oranges")
    print("  2. BFS level-by-level:")
    print("     - Each level = 1 minute")
    print("     - Process all oranges at current time")
    print("     - Rot adjacent fresh oranges")
    print("     - Add newly rotten to queue")
    print("  3. Check:")
    print("     - If fresh count = 0 → success")
    print("     - Else → some unreachable → return -1")
    print("\nWhy Multi-Source BFS?")
    print("  - Need simultaneous spreading from all rotten")
    print("  - Single-source BFS would give wrong timing")
    print("  - Level-by-level = accurate time tracking")
    print("\nCommon Mistakes:")
    print("  - Forgetting to count fresh oranges")
    print("  - Not checking if fresh remains at end")
    print("  - Incrementing time even when queue empty")
    print("  - Starting from single source instead of all")
    print("\nWhen to use:")
    print("  - Multi-source spreading problems")
    print("  - Time-based simulation on grid")
    print("  - Level-by-level expansion needed")
