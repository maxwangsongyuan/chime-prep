# Minesweeper (LeetCode 529)

**Difficulty**: Medium
**Topics**: Array, Matrix, DFS, BFS
**Companies**: Chime (reported as "game-style" coding problem)

## Problem Statement

You are given an `m x n` char matrix `board` representing the game board where:
- `'M'` represents an unrevealed mine
- `'E'` represents an unrevealed empty square
- `'B'` represents a revealed blank square with no adjacent mines
- Digit (`'1'` to `'8'`) represents a revealed square with that many adjacent mines
- `'X'` represents a revealed mine

You are also given an integer array `click` where `click = [clickr, clickc]` representing the next click position.

Return the board after revealing this position according to these rules:

1. If a mine `'M'` is revealed, the game is over - change it to `'X'`
2. If an empty square `'E'` with **no adjacent mines** is revealed, change it to `'B'` and reveal all adjacent unrevealed squares recursively
3. If an empty square `'E'` with **at least one adjacent mine** is revealed, change it to a digit (`'1'` to `'8'`) representing the number of adjacent mines
4. Return the board when no more squares can be revealed

## Examples

### Example 1:
```
Input:
board = [["E","E","E","E","E"],
         ["E","E","M","E","E"],
         ["E","E","E","E","E"],
         ["E","E","E","E","E"]]
click = [3,0]

Output:
[["B","1","E","1","B"],
 ["B","1","M","1","B"],
 ["B","1","1","1","B"],
 ["B","B","B","B","B"]]

Explanation:
Click at [3,0] reveals 'E' with no adjacent mines → 'B'
Recursively reveal all adjacent empty squares
```

### Example 2:
```
Input:
board = [["B","1","E","1","B"],
         ["B","1","M","1","B"],
         ["B","1","1","1","B"],
         ["B","B","B","B","B"]]
click = [1,2]

Output:
[["B","1","E","1","B"],
 ["B","1","X","1","B"],
 ["B","1","1","1","B"],
 ["B","B","B","B","B"]]

Explanation: Click on mine → Game over
```

## Constraints
- m == board.length
- n == board[i].length
- 1 ≤ m, n ≤ 50
- board[i][j] is one of: 'M', 'E', 'B', or digit '1' to '8'
- click.length == 2
- 0 ≤ clickr < m
- 0 ≤ clickc < n
- board[clickr][clickc] is either 'M' or 'E'

---

## 💡 Approach 1: DFS (Recursive)

### Intuition
Use depth-first search to recursively reveal squares. When we hit a square with adjacent mines, stop expanding in that direction.

### Algorithm
1. **Base case**: If click is on mine → change to 'X' and return
2. Count adjacent mines
3. If count > 0 → mark with count, stop recursion
4. If count == 0 → mark as 'B', recursively reveal all 8 neighbors

### Complexity Analysis
- **Time**: O(m × n) worst case
  - In worst case, we visit every cell once
  - Each cell does O(1) work (checking 8 neighbors)
  - Total: O(8 × m × n) = O(m × n)

- **Space**: O(m × n) worst case
  - Recursion stack depth = number of revealed squares
  - Worst case: entire board is revealed
  - O(m × n) for call stack

### Code
See [solution1_dfs.py](solution1_dfs.py)

---

## 💡 Approach 2: BFS (Iterative)

### Intuition
Use breadth-first search with a queue. This is more intuitive and easier to debug.

### Algorithm
1. Use queue to track squares to reveal
2. For each square from queue:
   - Count adjacent mines
   - If count > 0 → mark and don't add neighbors
   - If count == 0 → mark as 'B' and add all neighbors to queue
3. Continue until queue is empty

### Complexity Analysis
- **Time**: O(m × n)
  - Each cell visited at most once
  - O(1) work per cell
  - Total: O(m × n)

- **Space**: O(m × n)
  - Queue can hold up to m × n elements
  - In practice, much smaller (only boundary cells)

### Code
See [solution2_bfs.py](solution2_bfs.py)

---

## 💡 Approach 3: Optimized BFS with Early Marking

### Intuition
Mark cells as visited when adding to queue (not when processing) to avoid duplicates in queue.

### Algorithm
Same as BFS but mark as visited immediately when adding to queue.

### Complexity Analysis
- **Time**: O(m × n) - same as BFS
- **Space**: O(min(m, n)) - better average case
  - Queue size is bounded by the "frontier" width
  - For a square board, frontier is roughly √n
  - Best case: O(1) if only click cell revealed
  - Worst case: O(m × n) if entire board revealed

### Code
See [solution3_optimized_bfs.py](solution3_optimized_bfs.py)

---

## 🎯 Comparison of Approaches

| Approach | Time | Space | Pros | Cons | When to Use |
|----------|------|-------|------|------|-------------|
| DFS (Recursive) | O(m×n) | O(m×n) | Clean code | Stack overflow risk | Small boards, interviews |
| BFS (Iterative) | O(m×n) | O(m×n) | No stack overflow | More code | Production, large boards |
| Optimized BFS | O(m×n) | O(min(m,n)) | Best space | Slightly complex | Memory-constrained |

## 🎤 Interview Discussion Points

### When Interviewer Asks: "Can you do it another way?"

**DFS → BFS**
> "Instead of recursion, we can use an iterative approach with a queue. This avoids stack overflow for large boards and gives us more control over the traversal."

**BFS → Optimized BFS**
> "We can optimize space by marking cells as visited when we add them to the queue, not when we process them. This prevents duplicates in the queue."

### Complexity Explanation
> "Time is O(m×n) because in the worst case we visit every cell once. Space is O(m×n) for the recursion stack or queue, though in practice it's much smaller since we only expand blank squares."

### Follow-up Questions You Might Get

**Q: What if the board is huge (1000×1000)?**
A: Use BFS to avoid stack overflow. Consider chunking or lazy evaluation for very large boards.

**Q: How would you handle multiplayer?**
A: Need synchronization - only one player can reveal a cell. Use locks or atomic operations.

**Q: Can we parallelize this?**
A: Yes, but need careful synchronization. Could divide board into regions and process independently, then merge boundaries.

**Q: What if we want to support "flag" functionality?**
A: Add another cell state 'F' for flagged. Don't reveal flagged cells even if adjacent blank is revealed.

---

## 🧪 Test Cases

```python
# Basic reveal
board = [["E","E","E"],
         ["E","M","E"],
         ["E","E","E"]]
click = [0,0]
# Should reveal numbers around mine

# Click on mine
board = [["M"]]
click = [0,0]
# Should return [["X"]]

# Large blank area
board = [["E","E","E","E"],
         ["E","E","E","E"],
         ["E","E","E","E"]]
click = [0,0]
# Should reveal entire board as 'B'

# Edge case: already revealed
board = [["B","1"],
         ["B","1"]]
click = [0,0]
# Should return unchanged

# Multiple mines
board = [["E","E","M"],
         ["E","M","E"],
         ["M","E","E"]]
click = [2,2]
# Should show appropriate counts
```

## 🎯 Key Edge Cases to Test

1. **Click on mine** → Game over
2. **Entire board is blank** → All becomes 'B'
3. **Single cell board** → Edge case for neighbors
4. **Click on already revealed** → No change
5. **Click adjacent to multiple mines** → Show correct count
6. **Corner and edge clicks** → Fewer than 8 neighbors

## 🔗 Related Problems
- [LeetCode 200 - Number of Islands](https://leetcode.com/problems/number-of-islands/)
- [LeetCode 733 - Flood Fill](https://leetcode.com/problems/flood-fill/)
- [LeetCode 994 - Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
- [LeetCode 289 - Game of Life](https://leetcode.com/problems/game-of-life/)

## 💡 Common Mistakes to Avoid

1. **Not handling bounds correctly** → Check i, j in valid range
2. **Infinite recursion** → Mark visited before recursing
3. **Wrong neighbor count** → Remember diagonals (8 directions)
4. **Modifying board while iterating** → Can cause issues with BFS
5. **Not stopping at numbers** → Only expand 'B' squares
