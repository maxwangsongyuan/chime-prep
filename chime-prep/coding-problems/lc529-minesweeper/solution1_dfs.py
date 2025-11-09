"""
Minesweeper - Approach 1: DFS (Recursive)
Time: O(m×n), Space: O(m×n)

Most intuitive approach using recursion. Good for interviews.
"""

def updateBoard(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    DFS solution - recursively reveal squares.

    Time: O(m×n) - worst case visit every cell once
    Space: O(m×n) - recursion stack depth
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    # Base case: If click on mine, game over
    if board[r][c] == 'M':
        board[r][c] = 'X'
        return board

    # DFS helper function
    def dfs(r: int, c: int):
        # Out of bounds check
        if r < 0 or r >= m or c < 0 or c >= n:
            return

        # Already revealed or is a mine
        if board[r][c] != 'E':
            return

        # Count adjacent mines
        mine_count = 0
        directions = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),           (0, 1),
                      (1, -1),  (1, 0),  (1, 1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1

        # If has adjacent mines, show count and stop
        if mine_count > 0:
            board[r][c] = str(mine_count)
        else:
            # No adjacent mines, reveal as blank and recurse
            board[r][c] = 'B'
            for dr, dc in directions:
                dfs(r + dr, c + dc)

    # Start DFS from clicked position
    dfs(r, c)
    return board


def updateBoard_verbose(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    DFS solution with detailed explanation.
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    print(f"\nProcessing click at position [{r}, {c}]")
    print(f"Cell value: '{board[r][c]}'")

    # Game over if mine clicked
    if board[r][c] == 'M':
        board[r][c] = 'X'
        print("Clicked on mine! Game over.")
        return board

    def dfs(r: int, c: int, depth: int = 0):
        indent = "  " * depth

        # Bounds check
        if r < 0 or r >= m or c < 0 or c >= n:
            return

        # Already processed or is mine
        if board[r][c] != 'E':
            return

        print(f"{indent}DFS at [{r}, {c}]")

        # Count adjacent mines (8 directions)
        mine_count = 0
        directions = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),           (0, 1),
                      (1, -1),  (1, 0),  (1, 1)]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1

        if mine_count > 0:
            board[r][c] = str(mine_count)
            print(f"{indent}→ Found {mine_count} adjacent mine(s), marking as '{mine_count}'")
        else:
            board[r][c] = 'B'
            print(f"{indent}→ No adjacent mines, marking as 'B' and expanding...")
            for dr, dc in directions:
                dfs(r + dr, c + dc, depth + 1)

    dfs(r, c)
    return board


# Test cases
if __name__ == "__main__":
    print("Testing DFS Solution:")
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
    result1 = updateBoard(board1, click1)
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
    result2 = updateBoard(board2, click2)
    status2 = "✓" if result2 == expected2 else "✗"
    print(f"{status2} Test 2: Click on mine")

    # Test 3: Single cell board with mine
    board3 = [["M"]]
    click3 = [0, 0]
    expected3 = [["X"]]
    result3 = updateBoard(board3, click3)
    status3 = "✓" if result3 == expected3 else "✗"
    print(f"{status3} Test 3: Single cell with mine")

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
    print("  - Worst case: visit every cell once")
    print("  - Each cell does O(1) work (check 8 neighbors)")
    print("  - Total: O(8 × m × n) = O(m × n)")
    print("\nSpace Complexity: O(m × n)")
    print("  - Recursion stack depth = number of revealed squares")
    print("  - Worst case: entire board revealed")
    print("  - Call stack: O(m × n)")
    print("\nWhen to use:")
    print("  - Interviews (most intuitive)")
    print("  - Small boards (no stack overflow risk)")
    print("  - When code clarity is priority")
