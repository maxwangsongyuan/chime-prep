"""
Game of Life - Approach 1: Copy Board
Time: O(mn), Space: O(mn)

Simple approach: copy board, count from original, update in-place.
"""

def gameOfLife(board: list[list[int]]) -> None:
    """
    Update board in-place to next state.

    Time: O(mn) where m,n = board dimensions
    Space: O(mn) for copy
    """
    m, n = len(board), len(board[0])
    copy = [[board[i][j] for j in range(n)] for i in range(m)]

    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    for i in range(m):
        for j in range(n):
            # Count live neighbors from copy
            live = 0
            for dr, dc in directions:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and copy[r][c] == 1:
                    live += 1

            # Apply rules
            if copy[i][j] == 1:  # Currently live
                if live < 2 or live > 3:
                    board[i][j] = 0  # Dies
            else:  # Currently dead
                if live == 3:
                    board[i][j] = 1  # Becomes live


def gameOfLife_verbose(board: list[list[int]]) -> None:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Game of Life - Copy Board Approach")
    print(f"{'='*60}")

    m, n = len(board), len(board[0])

    print(f"\nInitial Board ({m}x{n}):")
    for row in board:
        print(f"  {row}")

    # Create copy
    copy = [[board[i][j] for j in range(n)] for i in range(m)]
    print(f"\nCopy created")

    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    print(f"\n{'='*60}")
    print("Processing each cell:")
    print(f"{'='*60}")

    for i in range(m):
        for j in range(n):
            # Count live neighbors
            live = 0
            neighbors_info = []

            for dr, dc in directions:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n:
                    if copy[r][c] == 1:
                        live += 1
                        neighbors_info.append(f"({r},{c})✓")
                    else:
                        neighbors_info.append(f"({r},{c})✗")

            current = copy[i][j]
            print(f"\nCell ({i},{j}): {'Live' if current else 'Dead'}")
            print(f"  Neighbors: {' '.join(neighbors_info)}")
            print(f"  Live count: {live}")

            # Apply rules
            if current == 1:  # Currently live
                if live < 2:
                    board[i][j] = 0
                    print(f"  → Dies (underpopulation: {live} < 2)")
                elif live > 3:
                    board[i][j] = 0
                    print(f"  → Dies (overpopulation: {live} > 3)")
                else:
                    print(f"  → Lives ({live} neighbors)")
            else:  # Currently dead
                if live == 3:
                    board[i][j] = 1
                    print(f"  → Becomes live (reproduction: {live} = 3)")
                else:
                    print(f"  → Stays dead ({live} ≠ 3)")

    print(f"\n{'='*60}")
    print("Final Board:")
    print(f"{'='*60}")
    for row in board:
        print(f"  {row}")
    print(f"{'='*60}")


# Test cases
if __name__ == "__main__":
    print("Testing Copy Board Solution:")
    print("=" * 60)

    # Test 1: Example from problem
    board1 = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    gameOfLife(board1)
    expected1 = [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
    assert board1 == expected1
    print("✓ Test 1: Example case")

    # Test 2: Still life (block)
    board2 = [[1,1],[1,1]]
    gameOfLife(board2)
    expected2 = [[1,1],[1,1]]
    assert board2 == expected2
    print("✓ Test 2: Still life (block)")

    # Test 3: Oscillator (blinker)
    board3 = [[0,0,0],[1,1,1],[0,0,0]]
    gameOfLife(board3)
    expected3 = [[0,1,0],[0,1,0],[0,1,0]]
    assert board3 == expected3
    print("✓ Test 3: Oscillator (blinker)")

    # Test 4: All dead
    board4 = [[0,0],[0,0]]
    gameOfLife(board4)
    expected4 = [[0,0],[0,0]]
    assert board4 == expected4
    print("✓ Test 4: All dead")

    # Test 5: Single cell dies
    board5 = [[1]]
    gameOfLife(board5)
    expected5 = [[0]]
    assert board5 == expected5
    print("✓ Test 5: Single cell dies")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example Case")
    print("=" * 60)
    board_verbose = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    gameOfLife_verbose(board_verbose)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Blinker Oscillator")
    print("=" * 60)
    board_blinker = [[0,0,0],[1,1,1],[0,0,0]]
    gameOfLife_verbose(board_blinker)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(mn)")
    print("  - m = number of rows, n = number of columns")
    print("  - Visit each cell once: O(mn)")
    print("  - For each cell, check 8 neighbors: O(1)")
    print("  - Total: O(mn)")
    print("\nSpace Complexity: O(mn)")
    print("  - Create copy of entire board: O(mn)")
    print("  - No additional space needed")
    print("\nKey Logic:")
    print("  1. Create copy of original board")
    print("  2. For each cell in original:")
    print("     - Count live neighbors from copy")
    print("     - Apply Game of Life rules")
    print("     - Update cell in original board")
    print("  3. Copy preserves original state while updating")
    print("\nGame of Life Rules:")
    print("  Live cell:")
    print("    - < 2 live neighbors → dies (underpopulation)")
    print("    - 2-3 live neighbors → lives")
    print("    - > 3 live neighbors → dies (overpopulation)")
    print("  Dead cell:")
    print("    - Exactly 3 live neighbors → becomes live (reproduction)")
    print("\nAdvantages:")
    print("  - Simple and clear logic")
    print("  - Easy to understand and debug")
    print("  - Good starting solution in interviews")
    print("\nDisadvantages:")
    print("  - O(mn) extra space for copy")
    print("  - Not optimal for space complexity")
    print("\nWhen to use:")
    print("  - As initial solution before optimizing")
    print("  - When clarity is more important than space")
    print("  - Good for explaining the problem")
