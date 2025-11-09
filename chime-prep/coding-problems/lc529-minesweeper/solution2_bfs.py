"""
Minesweeper - Approach 2: BFS (Iterative)
Time: O(m×n), Space: O(m×n)

Iterative approach using queue. No stack overflow risk.
"""

from collections import deque

def updateBoard(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    BFS solution - iteratively reveal squares using queue.

    Time: O(m×n) - visit each cell at most once
    Space: O(m×n) - queue can hold up to m×n elements
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    # Base case: If click on mine, game over
    if board[r][c] == 'M':
        board[r][c] = 'X'
        return board

    # BFS using queue
    queue = deque([(r, c)])
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),           (0, 1),
                  (1, -1),  (1, 0),  (1, 1)]

    while queue:
        row, col = queue.popleft()

        # Skip if already processed
        if board[row][col] != 'E':
            continue

        # Count adjacent mines
        mine_count = 0
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1

        if mine_count > 0:
            # Has adjacent mines, show count and stop expanding
            board[row][col] = str(mine_count)
        else:
            # No adjacent mines, mark as 'B' and add neighbors to queue
            board[row][col] = 'B'
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'E':
                    queue.append((nr, nc))

    return board


def updateBoard_verbose(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    BFS solution with detailed step-by-step explanation.
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    print(f"\nProcessing click at position [{r}, {c}]")
    print(f"Cell value: '{board[r][c]}'")

    if board[r][c] == 'M':
        board[r][c] = 'X'
        print("Clicked on mine! Game over.")
        return board

    queue = deque([(r, c)])
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),           (0, 1),
                  (1, -1),  (1, 0),  (1, 1)]

    step = 0
    while queue:
        step += 1
        row, col = queue.popleft()

        print(f"\nStep {step}: Processing cell [{row}, {col}]")
        print(f"  Current value: '{board[row][col]}'")

        if board[row][col] != 'E':
            print("  → Already processed, skipping")
            continue

        # Count adjacent mines
        mine_count = 0
        adjacent_mines = []
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1
                adjacent_mines.append([nr, nc])

        if mine_count > 0:
            board[row][col] = str(mine_count)
            print(f"  → Found {mine_count} adjacent mine(s) at {adjacent_mines}")
            print(f"  → Marking as '{mine_count}' and stopping expansion")
        else:
            board[row][col] = 'B'
            print(f"  → No adjacent mines, marking as 'B'")
            neighbors_added = []
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'E':
                    queue.append((nr, nc))
                    neighbors_added.append([nr, nc])
            if neighbors_added:
                print(f"  → Adding {len(neighbors_added)} neighbors to queue: {neighbors_added}")
            print(f"  Queue size: {len(queue)}")

    return board


# Test cases
if __name__ == "__main__":
    print("Testing BFS Solution:")
    print("=" * 60)

    # Test 1: Click on empty square
    board1 = [["E", "E", "E", "E", "E"],
              ["E", "E", "M", "E", "E"],
              ["E", "E", "E", "E", "E"],
              ["E", "E", "E", "E", "E"]]
    click1 = [3, 0]
    expected1 = [["B", "1", "E", "1", "B"],
                 ["B", "1", "M", "1", "B"],
                 ["B", "1", "1", "1", "B"],
                 ["B", "B", "B", "B", "B"]]
    result1 = updateBoard([row[:] for row in board1], click1)
    status1 = "✓" if result1 == expected1 else "✗"
    print(f"{status1} Test 1: Click on empty square")

    # Test 2: Click on mine
    board2 = [["B", "1", "E", "1", "B"],
              ["B", "1", "M", "1", "B"],
              ["B", "1", "1", "1", "B"],
              ["B", "B", "B", "B", "B"]]
    click2 = [1, 2]
    expected2 = [["B", "1", "E", "1", "B"],
                 ["B", "1", "X", "1", "B"],
                 ["B", "1", "1", "1", "B"],
                 ["B", "B", "B", "B", "B"]]
    result2 = updateBoard([row[:] for row in board2], click2)
    status2 = "✓" if result2 == expected2 else "✗"
    print(f"{status2} Test 2: Click on mine")

    # Test 3: All blank board
    board3 = [["E", "E", "E", "E"],
              ["E", "E", "E", "E"],
              ["E", "E", "E", "E"]]
    click3 = [0, 0]
    result3 = updateBoard([row[:] for row in board3], click3)
    all_blank = all(cell == "B" for row in result3 for cell in row)
    status3 = "✓" if all_blank else "✗"
    print(f"{status3} Test 3: All blank board")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    board4 = [["E", "E", "E"],
              ["E", "M", "E"],
              ["E", "E", "E"]]
    click4 = [0, 0]
    updateBoard_verbose([row[:] for row in board4], click4)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(m × n)")
    print("  - Each cell visited at most once")
    print("  - O(1) work per cell (check 8 neighbors)")
    print("  - Total: O(m × n)")
    print("\nSpace Complexity: O(m × n)")
    print("  - Queue can hold up to m × n elements")
    print("  - Worst case: entire board in queue")
    print("\nAdvantages over DFS:")
    print("  - No stack overflow risk")
    print("  - Better for large boards")
    print("  - Easier to control traversal order")
    print("\nWhen to use:")
    print("  - Production code")
    print("  - Large boards")
    print("  - When stack overflow is a concern")
