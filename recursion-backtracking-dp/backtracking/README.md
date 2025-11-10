# Backtracking

**Difficulty**: Medium to Hard
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Backtracking?

Backtracking is an **algorithmic technique** for solving problems recursively by trying to build a solution incrementally, one piece at a time, and **removing** (backtracking) solutions that fail to satisfy the constraints.

**Key characteristics**:
- **Try all possibilities**: Explores all potential solutions
- **Prune invalid paths**: Abandons paths that can't lead to valid solutions
- **Recursive exploration**: Uses recursion to explore decision tree
- **State restoration**: Undoes choices to try alternatives (the "backtrack")

**Mental model**: Think of it as exploring a maze - when you hit a dead end, you backtrack to the last decision point and try a different path.

## When to Use Backtracking

✅ **Use Backtracking when**:
- Need to find **all possible solutions** (not just one)
- Problem involves making a sequence of choices
- Each choice has constraints that can be checked
- Need combinations, permutations, or subsets
- Problem asks to "generate all", "find all", or "list all"
- Can prune invalid paths early (constraint satisfaction)

❌ **Don't use Backtracking when**:
- Only need to find one solution (may be overkill)
- Problem has optimal substructure (use DP instead)
- No constraints to prune with (will be too slow)
- Problem is just iteration without choices

## Core Backtracking Pattern

### Universal Template

```python
def backtrack(path, choices):
    """
    Universal backtracking template.

    Args:
        path: current solution being built
        choices: remaining choices to explore
    """
    # BASE CASE: Valid complete solution
    if is_valid_solution(path):
        result.append(path.copy())  # Must copy!
        return

    # RECURSIVE CASE: Try each choice
    for choice in choices:
        # 1. MAKE CHOICE (add to path)
        path.append(choice)

        # 2. EXPLORE (recurse with updated state)
        backtrack(path, get_next_choices(choice))

        # 3. UNDO CHOICE (backtrack - remove from path)
        path.pop()
```

**The Three Steps**:
1. **Make choice**: Add element to current path
2. **Explore**: Recursively continue with new state
3. **Undo choice**: Remove element to try other options

**Why we need to undo**: Without undoing, we can't explore alternative branches!

## Common Backtracking Patterns

### Pattern 1: Subsets (Power Set)

**Problem**: Generate all subsets of a set [1, 2, 3]
**Output**: [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]

```python
def subsets(nums):
    """
    Generate all subsets (2^n subsets).

    Time: O(n × 2^n) - 2^n subsets, O(n) to copy each
    Space: O(n) recursion depth

    Decision tree: At each element, choose to include or exclude
    """
    result = []

    def backtrack(start, path):
        # Every path is a valid subset!
        result.append(path.copy())

        # Try adding each remaining element
        for i in range(start, len(nums)):
            path.append(nums[i])           # Make choice
            backtrack(i + 1, path)         # Explore (move to next element)
            path.pop()                     # Undo choice

    backtrack(0, [])
    return result
```

**Key insight**: Start index ensures we don't revisit elements (no duplicates like [1,2] and [2,1])

**Decision tree**:
```
                    []
           /        |         \
         [1]       [2]        [3]
        /   \       |
    [1,2]  [1,3]  [2,3]
      |
   [1,2,3]
```

### Pattern 2: Permutations

**Problem**: Generate all permutations of [1, 2, 3]
**Output**: [[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]]

```python
def permute(nums):
    """
    Generate all permutations (n! permutations).

    Time: O(n × n!) - n! permutations, O(n) to copy each
    Space: O(n) recursion depth

    Key difference from subsets: Use all elements, different orders matter
    """
    result = []

    def backtrack(path, remaining):
        # Base case: used all elements
        if not remaining:
            result.append(path.copy())
            return

        # Try each remaining element in this position
        for i in range(len(remaining)):
            # Make choice: add remaining[i] to path
            path.append(remaining[i])

            # Explore: recurse with remaining elements
            backtrack(path, remaining[:i] + remaining[i+1:])

            # Undo choice
            path.pop()

    backtrack([], nums)
    return result
```

**Alternative using visited set**:
```python
def permute_visited(nums):
    """Using visited set instead of slicing."""
    result = []
    visited = set()

    def backtrack(path):
        if len(path) == len(nums):
            result.append(path.copy())
            return

        for i in range(len(nums)):
            if i in visited:
                continue

            visited.add(i)                  # Mark as used
            path.append(nums[i])
            backtrack(path)
            path.pop()
            visited.remove(i)               # Unmark (backtrack)

    backtrack([])
    return result
```

### Pattern 3: Combinations

**Problem**: Generate all combinations of k numbers from [1..n]
**Example**: combinations(4, 2) → [[1,2], [1,3], [1,4], [2,3], [2,4], [3,4]]

```python
def combine(n, k):
    """
    Generate all k-length combinations.

    Time: O(k × C(n,k)) where C(n,k) = n!/(k!(n-k)!)
    Space: O(k) recursion depth

    Key: Similar to subsets but stop when path.length == k
    """
    result = []

    def backtrack(start, path):
        # Base case: found k elements
        if len(path) == k:
            result.append(path.copy())
            return

        # Try adding each number from start to n
        for i in range(start, n + 1):
            path.append(i)                  # Make choice
            backtrack(i + 1, path)          # Explore next
            path.pop()                      # Undo choice

    backtrack(1, [])
    return result
```

**Optimization - early termination**:
```python
def combine_optimized(n, k):
    """Prune branches that can't reach k elements."""
    result = []

    def backtrack(start, path):
        if len(path) == k:
            result.append(path.copy())
            return

        # Optimization: stop if not enough elements left
        need = k - len(path)            # How many more we need
        available = n - start + 1       # How many left to choose from

        if available < need:
            return  # Can't possibly get k elements

        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1, path)
            path.pop()

    backtrack(1, [])
    return result
```

### Pattern 4: Combination Sum

**Problem**: Find all combinations that sum to target
**Example**: candidates = [2,3,6,7], target = 7 → [[2,2,3], [7]]

```python
def combination_sum(candidates, target):
    """
    Find combinations that sum to target (can reuse elements).

    Time: O(n^(target/min)) in worst case
    Space: O(target/min) recursion depth

    Key: Can reuse same element, so don't increment start
    """
    result = []

    def backtrack(start, path, current_sum):
        # Base case: reached target
        if current_sum == target:
            result.append(path.copy())
            return

        # Prune: exceeded target
        if current_sum > target:
            return

        # Try each candidate
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            # Can reuse same element: pass i, not i+1
            backtrack(i, path, current_sum + candidates[i])
            path.pop()

    backtrack(0, [], 0)
    return result
```

**Variant: Each element used at most once**:
```python
def combination_sum2(candidates, target):
    """Each element used at most once."""
    result = []
    candidates.sort()  # Sort to handle duplicates

    def backtrack(start, path, current_sum):
        if current_sum == target:
            result.append(path.copy())
            return

        if current_sum > target:
            return

        for i in range(start, len(candidates)):
            # Skip duplicates
            if i > start and candidates[i] == candidates[i-1]:
                continue

            path.append(candidates[i])
            # Move to next: i+1 (can't reuse)
            backtrack(i + 1, path, current_sum + candidates[i])
            path.pop()

    backtrack(0, [], 0)
    return result
```

### Pattern 5: Palindrome Partitioning

**Problem**: Partition string into all possible palindrome substrings
**Example**: "aab" → [["a","a","b"], ["aa","b"]]

```python
def partition(s):
    """
    Partition string into palindromes.

    Time: O(n × 2^n) - 2^n partitions, O(n) to check palindrome
    Space: O(n) recursion depth

    Key: At each position, try all possible partition points
    """
    result = []

    def is_palindrome(sub):
        return sub == sub[::-1]

    def backtrack(start, path):
        # Base case: reached end of string
        if start == len(s):
            result.append(path.copy())
            return

        # Try all possible end positions
        for end in range(start + 1, len(s) + 1):
            substring = s[start:end]

            # Only continue if current substring is palindrome
            if is_palindrome(substring):
                path.append(substring)
                backtrack(end, path)        # Start from end
                path.pop()

    backtrack(0, [])
    return result
```

### Pattern 6: N-Queens

**Problem**: Place N queens on N×N board so no two attack each other
**Constraint**: No two queens in same row, column, or diagonal

```python
def solve_n_queens(n):
    """
    Place N queens on N×N board.

    Time: O(n!) - try n positions in row 1, (n-1) in row 2, etc.
    Space: O(n) recursion depth

    Key: Track columns, diagonals to check conflicts in O(1)
    """
    result = []
    board = [['.'] * n for _ in range(n)]

    # Track occupied columns and diagonals
    cols = set()
    diag1 = set()  # row - col is constant for \ diagonal
    diag2 = set()  # row + col is constant for / diagonal

    def backtrack(row):
        # Base case: placed all queens
        if row == n:
            # Convert board to string format
            result.append([''.join(row) for row in board])
            return

        # Try placing queen in each column
        for col in range(n):
            # Check if position is under attack
            if (col in cols or
                (row - col) in diag1 or
                (row + col) in diag2):
                continue

            # Make choice: place queen
            board[row][col] = 'Q'
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            # Explore: move to next row
            backtrack(row + 1)

            # Undo choice: remove queen
            board[row][col] = '.'
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return result
```

### Pattern 7: Generate Parentheses

**Problem**: Generate all valid combinations of n pairs of parentheses
**Example**: n=3 → ["((()))", "(()())", "(())()", "()(())", "()()()"]

```python
def generate_parenthesis(n):
    """
    Generate all valid parentheses combinations.

    Time: O(4^n / sqrt(n)) - Catalan number
    Space: O(n) recursion depth

    Key: Track open and close counts, prune invalid paths
    """
    result = []

    def backtrack(path, open_count, close_count):
        # Base case: used all parentheses
        if len(path) == 2 * n:
            result.append(''.join(path))
            return

        # Can add open parenthesis if haven't used all
        if open_count < n:
            path.append('(')
            backtrack(path, open_count + 1, close_count)
            path.pop()

        # Can add close parenthesis if it matches an open one
        if close_count < open_count:
            path.append(')')
            backtrack(path, open_count, close_count + 1)
            path.pop()

    backtrack([], 0, 0)
    return result
```

---

## Backtracking vs Other Techniques

### Backtracking vs Dynamic Programming

| Aspect | Backtracking | Dynamic Programming |
|--------|--------------|---------------------|
| Goal | Find all solutions | Find optimal solution |
| Approach | Try all possibilities | Build up from subproblems |
| Time | Exponential (with pruning) | Polynomial (usually) |
| Space | O(depth) recursion | O(n) or O(n²) table |
| Use when | Need all solutions | Need best solution |

**Example**: Coin change
- Backtracking: Find all ways to make change
- DP: Find minimum coins to make change

### Backtracking vs DFS

**Similarity**: Both are recursive exploration
**Difference**:
- DFS: Explores graph/tree structure
- Backtracking: Builds solutions with choice/undo pattern

**Backtracking IS a form of DFS**, but with:
1. Choice making at each step
2. Constraint checking
3. Explicit undoing (backtracking)

---

## Time & Space Complexity

### Common Complexities

| Problem Type | Time Complexity | Space Complexity | # Solutions |
|--------------|----------------|------------------|-------------|
| Subsets | O(n × 2^n) | O(n) | 2^n |
| Permutations | O(n × n!) | O(n) | n! |
| Combinations C(n,k) | O(k × C(n,k)) | O(k) | n!/(k!(n-k)!) |
| N-Queens | O(n!) | O(n) | varies |
| Generate Parentheses | O(4^n / √n) | O(n) | Catalan number |

### Why Exponential?

Backtracking explores all possibilities in a decision tree:
```
Subsets of [1,2,3]:
- Each element: 2 choices (include/exclude)
- Total: 2 × 2 × 2 = 2^n = 8 subsets

Permutations of [1,2,3]:
- Position 1: 3 choices
- Position 2: 2 choices (one used)
- Position 3: 1 choice (two used)
- Total: 3 × 2 × 1 = 3! = 6 permutations
```

### Pruning Reduces Complexity

Without pruning: Explore all 2^n or n! paths
With pruning: Skip invalid branches early

**Example: N-Queens**
- Without pruning: O(n^n) - try all positions
- With pruning: O(n!) - skip attacked positions

---

## Optimization Techniques

### 1. Early Termination (Pruning)

**Bad**:
```python
def backtrack(path):
    if len(path) > k:
        return  # Too late! Already explored too deep
    # ...
```

**Good**:
```python
def backtrack(path):
    if len(path) == k:
        result.append(path.copy())
        return  # Stop exactly when needed
    # ...
```

### 2. Sort Input for Better Pruning

```python
def combination_sum(candidates, target):
    candidates.sort()  # Sort first!

    def backtrack(start, path, current_sum):
        if current_sum == target:
            result.append(path.copy())
            return

        for i in range(start, len(candidates)):
            # Early termination: if current too large, rest will be too
            if current_sum + candidates[i] > target:
                break  # Don't need to try remaining
            # ...
```

### 3. Skip Duplicates

```python
def subsetsWithDup(nums):
    nums.sort()  # Sort to group duplicates
    result = []

    def backtrack(start, path):
        result.append(path.copy())

        for i in range(start, len(nums)):
            # Skip duplicates: if same as previous and we didn't use previous
            if i > start and nums[i] == nums[i-1]:
                continue
            # ...
```

### 4. Use Sets/Flags Instead of Lists

**Slow** (checking in list is O(n)):
```python
if candidate in path:  # O(n) check
    continue
```

**Fast** (checking in set is O(1)):
```python
if candidate in visited_set:  # O(1) check
    continue
```

### 5. Pass Minimal State

**Bad** (creates new list each time):
```python
backtrack(remaining[:i] + remaining[i+1:])  # O(n) copy
```

**Good** (use index instead):
```python
backtrack(i + 1)  # O(1)
```

---

## Common Mistakes

### 1. Forgetting to Copy Path

```python
# ❌ Wrong: all results point to same list
result.append(path)

# ✓ Correct: create new copy
result.append(path.copy())
```

**Why**: Without copy, all results reference the same list object!

### 2. Not Undoing Choice (Missing Backtrack)

```python
# ❌ Wrong: no backtrack
path.append(choice)
backtrack(...)
# Missing: path.pop()

# ✓ Correct: undo choice
path.append(choice)
backtrack(...)
path.pop()  # Restore state!
```

### 3. Wrong Base Case

```python
# ❌ Wrong: checking after modification
path.append(choice)
if len(path) == k:
    result.append(path.copy())

# ✓ Correct: check before modification
if len(path) == k:
    result.append(path.copy())
    return
```

### 4. Infinite Recursion

```python
# ❌ Wrong: can reuse same index
def backtrack(start, path):
    path.append(nums[start])
    backtrack(start, path)  # Same start! Infinite!

# ✓ Correct: move forward
def backtrack(start, path):
    path.append(nums[start])
    backtrack(start + 1, path)  # Next element
```

### 5. Modifying Input

```python
# ❌ Wrong: modifies nums
nums.pop(i)
backtrack(nums)
nums.insert(i, value)  # Hard to restore correctly

# ✓ Correct: use index or copy
backtrack(nums[:i] + nums[i+1:])  # New list
# or
backtrack(i + 1)  # Use index
```

---

## LeetCode Problems by Pattern

### Subsets Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 78 | Subsets | Medium | Classic power set |
| 90 | Subsets II | Medium | Handle duplicates |
| 320 | Generalized Abbreviation | Medium | Binary choice variant |

### Permutations Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 46 | Permutations | Medium | Classic permutations |
| 47 | Permutations II | Medium | Handle duplicates |
| 31 | Next Permutation | Medium | Lexicographic order |
| 60 | Permutation Sequence | Hard | kth permutation |

### Combinations Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 77 | Combinations | Medium | Classic combinations |
| 39 | Combination Sum | Medium | Can reuse elements |
| 40 | Combination Sum II | Medium | Each element once |
| 216 | Combination Sum III | Medium | Fixed k elements |
| 377 | Combination Sum IV | Medium | Order matters (DP better) |

### Partition/Split Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 131 | Palindrome Partitioning | Medium | String partitioning |
| 132 | Palindrome Partitioning II | Hard | Min cuts (DP better) |
| 93 | Restore IP Addresses | Medium | 4-part partition |

### Board/Grid Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 51 | N-Queens | Hard | Classic constraint problem |
| 52 | N-Queens II | Hard | Count solutions |
| 79 | Word Search | Medium | Grid DFS + backtrack |
| 212 | Word Search II | Hard | Trie + backtrack |
| 37 | Sudoku Solver | Hard | Constraint propagation |

### Generate Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 22 | Generate Parentheses | Medium | Valid combinations |
| 17 | Letter Combinations | Medium | Phone number mapping |
| 784 | Letter Case Permutation | Medium | Binary choice variant |

### Graph/Tree Pattern
| # | Problem | Difficulty | Key Concept |
|---|---------|------------|-------------|
| 257 | Binary Tree Paths | Easy | Path enumeration |
| 113 | Path Sum II | Medium | All root-to-leaf paths |
| 126 | Word Ladder II | Hard | All shortest paths |

---

## Interview Tips

### When to Recognize Backtracking

**Keywords in problem**:
- "Generate all"
- "Find all"
- "List all"
- "All possible"
- "All combinations/permutations"

**Problem characteristics**:
- Need multiple solutions (not just one or optimal)
- Making sequence of choices
- Constraints that can prune paths

### How to Approach

1. **Identify decision tree**: What choices at each step?
2. **Define state**: What info needed to make next choice?
3. **Find constraints**: When to prune/stop?
4. **Base case**: When is solution complete?
5. **Code template**: Use 3-step pattern (choose, explore, undo)

### Explanation Strategy

When explaining your solution:

1. **Draw the decision tree** (first few levels)
2. **Show one complete path** from root to solution
3. **Explain the backtracking step** - why we undo
4. **Mention pruning** if you optimize
5. **State complexity** - usually exponential

### Common Follow-ups

**Q: Can you optimize this?**
- Sort input for early termination
- Skip duplicates
- Use sets instead of lists for O(1) lookup

**Q: How many solutions are there?**
- Subsets: 2^n
- Permutations: n!
- Combinations: n!/(k!(n-k)!)

**Q: Can you do this iteratively?**
- Usually harder, but possible with explicit stack
- Recursion is more natural for backtracking

**Q: What if input has duplicates?**
- Sort first
- Skip duplicate choices: `if i > start and nums[i] == nums[i-1]: continue`

---

## Backtracking Template Checklist

Before coding, verify:

1. ✓ What are we choosing at each step?
2. ✓ What's the base case (valid solution)?
3. ✓ What constraints can prune branches?
4. ✓ Do we need to copy path when saving?
5. ✓ Are we properly undoing choices?
6. ✓ Does start index prevent revisiting?

---

## Related Techniques

**Backtracking is related to**:
- **DFS**: Backtracking is DFS with choice/undo
- **Branch and Bound**: Backtracking with optimization bounds
- **Constraint Satisfaction**: Backtracking with constraints
- **Dynamic Programming**: Both recursive, but DP caches solutions

**When to use what**:
- Backtracking: Need all solutions
- DFS: Exploring graph/tree
- DP: Need optimal solution with overlapping subproblems
- Greedy: Local choices lead to global optimum

---

## Visual: Backtracking Process

```
Example: Generate subsets of [1,2,3]

                        []
                    /   |   \
          include 1  skip 1
                 /         \
              [1]           []
             /  \          /  \
      include 2  skip 2   include 2  skip 2
          /        \        /          \
       [1,2]      [1]     [2]          []
       /  \       / \     / \          / \
      /    \     /   \   /   \        /   \
  [1,2,3] [1,2] [1,3] [1] [2,3] [2] [3]  []

  At each node:
  1. Make choice (add element or skip)
  2. Explore (recurse)
  3. Undo choice (backtrack to try other branch)
```

---

*Remember: Backtracking is about trying all possibilities with smart pruning. The three-step pattern (choose, explore, undo) is your friend!*
