"""
Game of Life - Approach 2: In-Place with State Encoding
Time: O(mn), Space: O(1)

Use 2 bits to encode current and next state:
  bit 0 (LSB) = current state
  bit 1 = next state
"""

def gameOfLife(board: list[list[int]]) -> None:
    """
    Update board in-place using bit encoding.

    State encoding:
      0 (00) = dead → dead
      1 (01) = live → dead
      2 (10) = dead → live
      3 (11) = live → live

    Time: O(mn)
    Space: O(1)
    """
    m, n = len(board), len(board[0])
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    # First pass: encode next state in bit 1
    for i in range(m):
        for j in range(n):
            # Count live neighbors (use & 1 to get current state)
            live = 0
            for dr, dc in directions:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and (board[r][c] & 1):
                    live += 1

            # Apply rules and set bit 1
            current = board[i][j] & 1
            if current == 1 and (live == 2 or live == 3):
                board[i][j] = 3  # 11: live → live
            elif current == 0 and live == 3:
                board[i][j] = 2  # 10: dead → live
            # Otherwise stays 0 or 1 (dead→dead or live→dead)

    # Second pass: shift right to get next state
    for i in range(m):
        for j in range(n):
            board[i][j] >>= 1


def gameOfLife_verbose(board: list[list[int]]) -> None:
    """
    Verbose version with detailed state tracking.
    """
    print(f"\n{'='*60}")
    print(f"Game of Life - In-Place Bit Encoding")
    print(f"{'='*60}")

    m, n = len(board), len(board[0])

    print(f"\nInitial Board ({m}x{n}):")
    for row in board:
        print(f"  {row}")

    print(f"\nState Encoding:")
    print(f"  0 (00) = dead → dead")
    print(f"  1 (01) = live → dead")
    print(f"  2 (10) = dead → live")
    print(f"  3 (11) = live → live")

    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    print(f"\n{'='*60}")
    print("First Pass: Encode next state in bit 1")
    print(f"{'='*60}")

    for i in range(m):
        for j in range(n):
            # Count live neighbors
            live = 0
            neighbors_info = []

            for dr, dc in directions:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n:
                    current_state = board[r][c] & 1
                    if current_state:
                        live += 1
                        neighbors_info.append(f"({r},{c})✓")
                    else:
                        neighbors_info.append(f"({r},{c})✗")

            current = board[i][j] & 1
            print(f"\nCell ({i},{j}): {'Live' if current else 'Dead'} (value={board[i][j]})")
            print(f"  Neighbors: {' '.join(neighbors_info)}")
            print(f"  Live count: {live}")

            # Apply rules
            if current == 1 and (live == 2 or live == 3):
                board[i][j] = 3  # 11: live → live
                print(f"  → Will live (2-3 neighbors)")
                print(f"  → Encoded as 3 (11 binary)")
            elif current == 0 and live == 3:
                board[i][j] = 2  # 10: dead → live
                print(f"  → Will become live (3 neighbors)")
                print(f"  → Encoded as 2 (10 binary)")
            elif current == 1:
                # Stays 1: live → dead
                print(f"  → Will die ({live} neighbors)")
                print(f"  → Stays 1 (01 binary)")
            else:
                # Stays 0: dead → dead
                print(f"  → Will stay dead ({live} ≠ 3)")
                print(f"  → Stays 0 (00 binary)")

    print(f"\n{'='*60}")
    print("Board after encoding (before shift):")
    print(f"{'='*60}")
    for row in board:
        print(f"  {row}")

    print(f"\n{'='*60}")
    print("Second Pass: Right shift to extract next state")
    print(f"{'='*60}")

    for i in range(m):
        for j in range(n):
            old_val = board[i][j]
            board[i][j] >>= 1
            print(f"Cell ({i},{j}): {old_val} >> 1 = {board[i][j]}")

    print(f"\n{'='*60}")
    print("Final Board:")
    print(f"{'='*60}")
    for row in board:
        print(f"  {row}")
    print(f"{'='*60}")


def gameOfLife_detailed(board: list[list[int]]) -> None:
    """
    Extra detailed version showing binary representation.
    """
    print(f"\n{'='*60}")
    print(f"EXTRA DETAILED - Binary State Tracking")
    print(f"{'='*60}")

    m, n = len(board), len(board[0])

    print(f"\nInitial Board:")
    for i, row in enumerate(board):
        binary_repr = [f"{val:02b}" for val in row]
        print(f"  Row {i}: {row} → binary: {binary_repr}")

    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    # First pass
    for i in range(m):
        for j in range(n):
            live = 0
            for dr, dc in directions:
                r, c = i + dr, j + dc
                if 0 <= r < m and 0 <= c < n and (board[r][c] & 1):
                    live += 1

            current = board[i][j] & 1
            if current == 1 and (live == 2 or live == 3):
                board[i][j] = 3
            elif current == 0 and live == 3:
                board[i][j] = 2

    print(f"\nAfter encoding:")
    for i, row in enumerate(board):
        binary_repr = [f"{val:02b}" for val in row]
        print(f"  Row {i}: {row} → binary: {binary_repr}")

    # Second pass
    for i in range(m):
        for j in range(n):
            board[i][j] >>= 1

    print(f"\nAfter right shift:")
    for i, row in enumerate(board):
        binary_repr = [f"{val:02b}" for val in row]
        print(f"  Row {i}: {row} → binary: {binary_repr}")
    print(f"{'='*60}")


# Test cases
if __name__ == "__main__":
    print("Testing In-Place Solution:")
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
    print("BINARY REPRESENTATION - Blinker")
    print("=" * 60)
    board_detailed = [[0,0,0],[1,1,1],[0,0,0]]
    gameOfLife_detailed(board_detailed)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(mn)")
    print("  - First pass (encode): O(mn)")
    print("  - Second pass (shift): O(mn)")
    print("  - Total: O(mn)")
    print("\nSpace Complexity: O(1)")
    print("  - No extra space used")
    print("  - Only modify board in-place")
    print("\nKey Insight:")
    print("  - Use 2 bits per cell:")
    print("    Bit 0 (LSB): current state")
    print("    Bit 1: next state")
    print("  - Reading: board[i][j] & 1 → current state")
    print("  - Writing: board[i][j] |= (next << 1)")
    print("  - Final: board[i][j] >>= 1 → extract next state")
    print("\nState Transitions:")
    print("  00 (0): dead → dead")
    print("  01 (1): live → dead")
    print("  10 (2): dead → live")
    print("  11 (3): live → live")
    print("\nAdvantages:")
    print("  - O(1) space complexity")
    print("  - Elegant bit manipulation")
    print("  - True in-place modification")
    print("\nDisadvantages:")
    print("  - More complex logic")
    print("  - Harder to debug")
    print("  - Need to understand bit operations")
    print("\nWhen to use:")
    print("  - Follow-up: 'Can you do it in O(1) space?'")
    print("  - When space optimization is important")
    print("  - Shows strong bit manipulation skills")
