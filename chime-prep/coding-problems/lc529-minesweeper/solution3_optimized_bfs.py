"""
Minesweeper - Approach 3: Optimized BFS with Early Marking
Time: O(m×n), Space: O(min(m,n))

Optimized BFS that marks cells as visited when adding to queue.
Better average space complexity.
"""

from collections import deque

def updateBoard(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    Optimized BFS - mark as visited when adding to queue.

    Time: O(m×n) - visit each cell at most once
    Space: O(min(m,n)) - queue bounded by frontier width
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    # Base case: If click on mine, game over
    if board[r][c] == 'M':
        board[r][c] = 'X'
        return board

    # If already not 'E', nothing to do
    if board[r][c] != 'E':
        return board

    # BFS with early marking
    queue = deque([(r, c)])
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),           (0, 1),
                  (1, -1),  (1, 0),  (1, 1)]

    while queue:
        row, col = queue.popleft()

        # Count adjacent mines
        mine_count = 0
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1

        if mine_count > 0:
            # Has adjacent mines, mark with count
            board[row][col] = str(mine_count)
        else:
            # No adjacent mines, mark as 'B' and expand
            board[row][col] = 'B'
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                # Only add if in bounds and unrevealed
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'E':
                    # Mark immediately to prevent duplicates in queue
                    board[nr][nc] = 'B'  # Temporary mark
                    queue.append((nr, nc))

    return board


def updateBoard_with_tracking(board: list[list[str]], click: list[int]) -> list[list[str]]:
    """
    Optimized BFS with queue size tracking.
    Shows space optimization compared to standard BFS.
    """
    m, n = len(board), len(board[0])
    r, c = click[0], click[1]

    print(f"\nProcessing click at position [{r}, {c}]")
    print(f"Board size: {m} × {n}")

    if board[r][c] == 'M':
        board[r][c] = 'X'
        print("Clicked on mine! Game over.")
        return board

    if board[r][c] != 'E':
        print("Cell already revealed, nothing to do.")
        return board

    queue = deque([(r, c)])
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),           (0, 1),
                  (1, -1),  (1, 0),  (1, 1)]

    max_queue_size = 1
    step = 0

    while queue:
        step += 1
        current_queue_size = len(queue)
        max_queue_size = max(max_queue_size, current_queue_size)

        row, col = queue.popleft()

        print(f"\nStep {step}: Processing [{row}, {col}]")
        print(f"  Queue size: {current_queue_size}")

        # Count adjacent mines
        mine_count = 0
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'M':
                mine_count += 1

        if mine_count > 0:
            board[row][col] = str(mine_count)
            print(f"  → {mine_count} adjacent mine(s), marking as '{mine_count}'")
        else:
            board[row][col] = 'B'
            neighbors_added = 0
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == 'E':
                    board[nr][nc] = 'B'  # Early marking
                    queue.append((nr, nc))
                    neighbors_added += 1
            print(f"  → No mines, marked as 'B', added {neighbors_added} neighbors")

    print(f"\n✓ Completed in {step} steps")
    print(f"✓ Max queue size: {max_queue_size}")
    print(f"✓ Space efficiency: {max_queue_size}/{m*n} = {max_queue_size/(m*n)*100:.1f}%")

    return board


# Test cases
if __name__ == "__main__":
    print("Testing Optimized BFS Solution:")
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

    # Test 2: Corner click
    board2 = [["E", "E", "E"],
              ["E", "M", "E"],
              ["E", "E", "E"]]
    click2 = [0, 0]
    result2 = updateBoard([row[:] for row in board2], click2)
    # Check that corners are revealed
    status2 = "✓" if result2[0][0] == '1' else "✗"
    print(f"{status2} Test 2: Corner click with adjacent mine")

    # Test 3: Large blank area
    board3 = [["E", "E", "E", "E"],
              ["E", "E", "E", "E"],
              ["E", "E", "E", "E"],
              ["E", "E", "E", "E"]]
    click3 = [1, 1]
    result3 = updateBoard([row[:] for row in board3], click3)
    all_blank = all(cell == "B" for row in result3 for cell in row)
    status3 = "✓" if all_blank else "✗"
    print(f"{status3} Test 3: Large blank area")

    # Space efficiency demonstration
    print("\n" + "=" * 60)
    print("SPACE EFFICIENCY DEMONSTRATION")
    print("=" * 60)
    board4 = [["E", "E", "E", "E", "E"],
              ["E", "E", "M", "E", "E"],
              ["E", "E", "E", "E", "E"],
              ["E", "E", "E", "E", "E"]]
    click4 = [3, 0]
    updateBoard_with_tracking([row[:] for row in board4], click4)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(m × n)")
    print("  - Same as standard BFS")
    print("  - Each cell processed once")
    print("\nSpace Complexity: O(min(m, n))")
    print("  - Better average case than standard BFS")
    print("  - Queue size bounded by frontier width")
    print("  - For square board: ~O(√n) on average")
    print("  - Best case: O(1) if only click cell revealed")
    print("  - Worst case: O(m × n) if entire board revealed")
    print("\nKey Optimization:")
    print("  - Mark cells when adding to queue (not when processing)")
    print("  - Prevents duplicates in queue")
    print("  - Reduces queue size significantly")
    print("\nAdvantages:")
    print("  - Better average space complexity")
    print("  - Fewer duplicate cells in queue")
    print("  - Still O(m × n) worst case but better constants")
    print("\nWhen to use:")
    print("  - Memory-constrained environments")
    print("  - Large boards")
    print("  - When asked to optimize space")
