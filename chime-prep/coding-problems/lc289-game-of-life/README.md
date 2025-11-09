# Game of Life (LC 289)

**Difficulty**: Medium
**Topics**: Array, Matrix, Simulation
**Chime Frequency**: ⭐⭐⭐ Medium (Onsite)

## Problem

Update board state in-place according to Conway's Game of Life rules:
1. Any live cell with <2 live neighbors dies (underpopulation)
2. Any live cell with 2-3 live neighbors lives
3. Any live cell with >3 live neighbors dies (overpopulation)
4. Any dead cell with exactly 3 live neighbors becomes live (reproduction)

**Input**: `board` - m×n matrix (0=dead, 1=live)
**Output**: Update board in-place to next state

**Constraints**:
- m, n ≤ 25
- board[i][j] is 0 or 1
- Must update simultaneously (not cell-by-cell)

## Examples

```python
Input: [[0,1,0],
        [0,0,1],
        [1,1,1],
        [0,0,0]]

Output: [[0,0,0],
         [1,0,1],
         [0,1,1],
         [0,1,0]]
```

## Approach 1: Copy Board

**Idea**: Create copy of board, count neighbors from original, update in-place

**Time**: O(mn)
**Space**: O(mn) for copy

**Pros**: Simple, clear separation of read/write
**Cons**: Extra space

## Approach 2: In-Place with State Encoding

**Idea**: Use extra bits to encode next state while preserving current state

**State Encoding**:
- 0 (00 in binary) = dead → dead
- 1 (01) = live → dead
- 2 (10) = dead → live
- 3 (11) = live → live

**Time**: O(mn)
**Space**: O(1)

**Key Insight**: `state & 1` gives current, `state >> 1` gives next

**Pros**: O(1) space, elegant bit manipulation
**Cons**: More complex logic

## Comparison

| Approach | Time | Space | Clarity | Interview |
|----------|------|-------|---------|-----------|
| Copy | O(mn) | O(mn) | High | Start here |
| In-place | O(mn) | O(1) | Medium | Follow-up |

## Interview Tips

**If asked "How to do in-place?"**:
> "Encode both current and next state in same cell using bits. Use 2 bits: lower bit = current state, upper bit = next state."

**If asked "How to count neighbors?"**:
> "Check all 8 directions. For in-place, use `board[r][c] & 1` to get original state, ignoring the next state bit."

## Chime Context

- Medium frequency in onsite
- Often asked as follow-up: "Now do it in O(1) space"
- Tests: grid traversal, state management, bit manipulation
