# Dynamic Programming

**Difficulty**: Medium to Hard
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Dynamic Programming?

Dynamic Programming (DP) is an **optimization technique** that breaks down complex problems into simpler overlapping subproblems and stores their results to avoid redundant computations.

**Key characteristics**:
- **Optimal substructure**: Optimal solution contains optimal solutions to subproblems
- **Overlapping subproblems**: Same subproblems solved multiple times
- **Memoization or tabulation**: Store results to avoid recomputation
- **Time-space tradeoff**: Use extra memory to reduce time complexity

**DP vs other techniques**:
```
Greedy: Makes locally optimal choice (may not be globally optimal)
DP:     Considers all possibilities, guarantees optimal solution

Divide & Conquer: Subproblems are independent (merge sort, quick sort)
DP:               Subproblems overlap (Fibonacci, coin change)

Backtracking: Explores all paths, backtracks on invalid paths
DP:           Remembers subproblem results, avoids re-exploration
```

---

## When to Use Dynamic Programming

✅ **Use DP when**:
- Problem asks for **optimal value** (minimum, maximum, longest, shortest)
- Problem asks for **number of ways** to do something
- Problem involves making **choices** at each step
- Brute force has **overlapping subproblems**
- Problem can be broken into **similar smaller problems**
- Future decisions depend on **earlier decisions**

❌ **Don't use DP when**:
- Greedy approach works and is simpler
- No overlapping subproblems (use divide & conquer)
- Problem requires **all possible solutions** (use backtracking)
- State space is too large to store

**Common DP keywords in problems**:
- "maximum/minimum sum/length/cost"
- "count number of ways"
- "is it possible to..."
- "longest/shortest path/sequence"
- "optimal strategy"

---

## Two Main Approaches

### 1. Memoization (Top-Down)

Start with original problem, recursively break down, cache results.

```python
def fib_memo(n, memo={}):
    """
    Fibonacci using memoization (top-down DP).

    Time: O(n) - each subproblem computed once
    Space: O(n) - recursion stack + cache
    """
    # Base cases
    if n <= 1:
        return n

    # Check cache
    if n in memo:
        return memo[n]

    # Compute and cache
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]
```

**Characteristics**:
- Natural recursive structure
- Only computes needed subproblems
- Easier to write initially
- Uses recursion stack (can overflow)

### 2. Tabulation (Bottom-Up)

Build solution from smallest subproblems up to original problem.

```python
def fib_tab(n):
    """
    Fibonacci using tabulation (bottom-up DP).

    Time: O(n) - single pass
    Space: O(n) - DP table
    """
    # Handle base cases
    if n <= 1:
        return n

    # Initialize DP table
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1

    # Fill table bottom-up
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]

    return dp[n]
```

**Characteristics**:
- Iterative (no stack overflow)
- Computes all subproblems
- Better space optimization possible
- Faster (no recursion overhead)

---

## DP Problem-Solving Framework

### Step 1: Identify DP Problem
Ask: Does it have optimal substructure and overlapping subproblems?

### Step 2: Define State
What variables uniquely describe a subproblem?
- 1D DP: Usually one variable (index i)
- 2D DP: Two variables (index i, j or i, k)
- 3D DP: Three variables (rare, complex problems)

### Step 3: Define Recurrence Relation
How does current state relate to previous states?
```
dp[i] = f(dp[i-1], dp[i-2], ...)
```

### Step 4: Identify Base Cases
What are the simplest subproblems with known answers?

### Step 5: Determine Computation Order
Ensure we compute dependencies before current state.

### Step 6: Optimize Space (Optional)
Can we reduce space from O(n) to O(1)?

---

## Pattern 1: 1D DP (Single Variable)

### Climbing Stairs (LC 70)

**Problem**: Count ways to climb n stairs (1 or 2 steps at a time).

```python
def climb_stairs(n):
    """
    1D DP - Classic Fibonacci variant.

    Time: O(n)
    Space: O(n) → Can optimize to O(1)

    State: dp[i] = number of ways to reach step i
    Recurrence: dp[i] = dp[i-1] + dp[i-2]
    Base cases: dp[0] = 1, dp[1] = 1
    """
    if n <= 1:
        return 1

    dp = [0] * (n + 1)
    dp[0], dp[1] = 1, 1

    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]

    return dp[n]
```

**Space-optimized version**:
```python
def climb_stairs_optimized(n):
    """
    Space: O(1) - only track last two values
    """
    if n <= 1:
        return 1

    prev2, prev1 = 1, 1

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1
```

### House Robber (LC 198)

**Problem**: Rob houses to maximize money without robbing adjacent houses.

```python
def rob(nums):
    """
    1D DP - Decision: rob or skip current house.

    Time: O(n)
    Space: O(n) → Can optimize to O(1)

    State: dp[i] = max money robbing houses 0..i
    Recurrence: dp[i] = max(
        dp[i-1],           # Skip house i
        dp[i-2] + nums[i]  # Rob house i
    )
    Base cases: dp[0] = nums[0], dp[1] = max(nums[0], nums[1])
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])

    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])

    return dp[-1]
```

---

## Pattern 2: 2D DP (Two Variables)

### Unique Paths (LC 62)

**Problem**: Count paths from top-left to bottom-right (only move right/down).

```python
def unique_paths(m, n):
    """
    2D DP - Grid path counting.

    Time: O(m × n)
    Space: O(m × n) → Can optimize to O(n)

    State: dp[i][j] = number of paths to cell (i, j)
    Recurrence: dp[i][j] = dp[i-1][j] + dp[i][j-1]
    Base cases: dp[0][j] = 1 (top row), dp[i][0] = 1 (left column)
    """
    # Initialize DP table
    dp = [[0] * n for _ in range(m)]

    # Base cases: first row and column
    for i in range(m):
        dp[i][0] = 1
    for j in range(n):
        dp[0][j] = 1

    # Fill table
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]

    return dp[m-1][n-1]
```

**Space-optimized version**:
```python
def unique_paths_optimized(m, n):
    """
    Space: O(n) - only keep current row
    """
    dp = [1] * n  # First row all 1s

    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]  # dp[j] already has value from above

    return dp[n-1]
```

### Longest Common Subsequence (LC 1143)

**Problem**: Find length of longest common subsequence of two strings.

```python
def longest_common_subsequence(text1, text2):
    """
    2D DP - String matching.

    Time: O(m × n)
    Space: O(m × n)

    State: dp[i][j] = LCS length of text1[0..i-1] and text2[0..j-1]
    Recurrence:
        if text1[i-1] == text2[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    Base cases: dp[0][j] = 0, dp[i][0] = 0
    """
    m, n = len(text1), len(text2)

    # Initialize DP table (m+1 x n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1  # Characters match
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])  # Take max

    return dp[m][n]
```

---

## Pattern 3: Knapsack Problems

### 0/1 Knapsack

**Problem**: Maximize value with weight constraint (each item 0 or 1 time).

```python
def knapsack_01(weights, values, capacity):
    """
    2D DP - Classic 0/1 knapsack.

    Time: O(n × capacity)
    Space: O(n × capacity) → Can optimize to O(capacity)

    State: dp[i][w] = max value using items 0..i-1 with capacity w
    Recurrence:
        dp[i][w] = max(
            dp[i-1][w],                      # Don't take item i
            dp[i-1][w-weights[i]] + values[i]  # Take item i (if fits)
        )
    """
    n = len(weights)

    # Initialize DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Fill table
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Option 1: Don't take item i-1
            dp[i][w] = dp[i-1][w]

            # Option 2: Take item i-1 (if it fits)
            if w >= weights[i-1]:
                dp[i][w] = max(
                    dp[i][w],
                    dp[i-1][w - weights[i-1]] + values[i-1]
                )

    return dp[n][capacity]
```

**Space-optimized version**:
```python
def knapsack_01_optimized(weights, values, capacity):
    """
    Space: O(capacity) - single array
    Must iterate backwards to avoid using updated values!
    """
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # Iterate backwards to avoid overwriting needed values
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]
```

### Unbounded Knapsack

**Problem**: Maximize value with weight constraint (unlimited of each item).

```python
def knapsack_unbounded(weights, values, capacity):
    """
    1D DP - Can use items unlimited times.

    Time: O(n × capacity)
    Space: O(capacity)

    Recurrence:
        dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
        for all items i
    """
    dp = [0] * (capacity + 1)

    for w in range(capacity + 1):
        for i in range(len(weights)):
            if w >= weights[i]:
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]
```

**Key difference from 0/1 knapsack**:
- 0/1: Iterate weights backwards (each item once)
- Unbounded: Iterate weights forwards (items unlimited)

---

## Pattern 4: Subsequence/Substring Problems

### Longest Increasing Subsequence (LC 300)

```python
def length_of_LIS(nums):
    """
    1D DP - LIS at each position.

    Time: O(n²) - can optimize to O(n log n) with binary search
    Space: O(n)

    State: dp[i] = length of LIS ending at index i
    Recurrence: dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]
    Base case: dp[i] = 1 (each element is LIS of length 1)
    """
    if not nums:
        return 0

    n = len(nums)
    dp = [1] * n  # Each element is LIS of length 1

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
```

### Edit Distance (LC 72)

```python
def min_distance(word1, word2):
    """
    2D DP - Minimum edit operations (insert, delete, replace).

    Time: O(m × n)
    Space: O(m × n)

    State: dp[i][j] = min operations to convert word1[0..i-1] to word2[0..j-1]
    Recurrence:
        if word1[i-1] == word2[j-1]:
            dp[i][j] = dp[i-1][j-1]  # No operation needed
        else:
            dp[i][j] = 1 + min(
                dp[i-1][j],      # Delete from word1
                dp[i][j-1],      # Insert into word1
                dp[i-1][j-1]     # Replace in word1
            )
    """
    m, n = len(word1), len(word2)

    # Initialize DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Base cases: converting to/from empty string
    for i in range(m + 1):
        dp[i][0] = i  # Delete all characters
    for j in range(n + 1):
        dp[0][j] = j  # Insert all characters

    # Fill table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],      # Delete
                    dp[i][j-1],      # Insert
                    dp[i-1][j-1]     # Replace
                )

    return dp[m][n]
```

---

## Pattern 5: State Machine DP

### Best Time to Buy and Sell Stock (LC 121, 122, 123, 188)

**LC 121: One transaction**:
```python
def max_profit_one_transaction(prices):
    """
    State machine: track min price, max profit.

    Time: O(n)
    Space: O(1)
    """
    if not prices:
        return 0

    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)

    return max_profit
```

**LC 122: Unlimited transactions**:
```python
def max_profit_unlimited(prices):
    """
    Greedy: Add all upward moves.

    Time: O(n)
    Space: O(1)
    """
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i] - prices[i-1]
    return profit
```

**LC 123: At most 2 transactions**:
```python
def max_profit_two_transactions(prices):
    """
    State machine with 4 states.

    Time: O(n)
    Space: O(1)

    States:
    - buy1: max profit after 1st buy
    - sell1: max profit after 1st sell
    - buy2: max profit after 2nd buy
    - sell2: max profit after 2nd sell
    """
    if not prices:
        return 0

    buy1 = buy2 = float('-inf')
    sell1 = sell2 = 0

    for price in prices:
        buy1 = max(buy1, -price)              # Buy stock 1
        sell1 = max(sell1, buy1 + price)      # Sell stock 1
        buy2 = max(buy2, sell1 - price)       # Buy stock 2
        sell2 = max(sell2, buy2 + price)      # Sell stock 2

    return sell2
```

---

## Common DP Patterns Summary

| Pattern | Characteristics | Examples |
|---------|----------------|----------|
| **1D DP** | Single variable state | Climbing Stairs, House Robber, Coin Change |
| **2D DP** | Two variable state | Unique Paths, LCS, Edit Distance |
| **Knapsack** | Weight/capacity constraint | 0/1 Knapsack, Unbounded Knapsack, Partition |
| **Subsequence** | String/array matching | LIS, LCS, Palindrome |
| **State Machine** | Multiple states transition | Stock problems, Paint House |
| **Interval DP** | Merge/split intervals | Burst Balloons, Matrix Chain |
| **Bitmask DP** | Use bitmask for state | Traveling Salesman, Job Assignment |

---

## Time & Space Complexity

**General patterns**:
- 1D DP: O(n) time, O(n) space → Often O(1) space
- 2D DP: O(n × m) time, O(n × m) space → Often O(n) or O(m) space
- 3D DP: O(n × m × k) time, O(n × m × k) space

**Space optimization techniques**:
1. **Rolling array**: Keep only last k rows/columns
2. **In-place**: Update original array (if allowed)
3. **Two variables**: For Fibonacci-like patterns
4. **State compression**: Use bitmask or hash map

**Example: 2D DP → 1D DP**:
```python
# Original: O(m × n) space
dp = [[0] * n for _ in range(m)]

# Optimized: O(n) space (keep only current row)
dp = [0] * n
```

---

## Common Mistakes

1. **Forgetting base cases**:
```python
# ❌ Wrong: no base case
def fib(n):
    return fib(n-1) + fib(n-2)  # Infinite recursion!

# ✓ Correct
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
```

2. **Wrong state definition**:
```python
# ❌ Wrong: state doesn't capture all info
# For knapsack, need both item index AND remaining capacity
dp[i] = ...  # Missing capacity dimension!

# ✓ Correct
dp[i][w] = ...  # Item i, capacity w
```

3. **Wrong iteration order**:
```python
# ❌ Wrong: 0/1 knapsack iterating forwards
for w in range(capacity + 1):  # Overwrites values!

# ✓ Correct: iterate backwards
for w in range(capacity, weights[i] - 1, -1):
```

4. **Not handling edge cases**:
```python
# ❌ Wrong: doesn't handle empty input
dp = [0] * len(nums)
# If nums is empty, dp is empty → error!

# ✓ Correct
if not nums:
    return 0
dp = [0] * len(nums)
```

5. **Off-by-one errors in indexing**:
```python
# ❌ Wrong: dp[i] represents nums[i], confusing
dp[i] = dp[i-1] + nums[i]

# ✓ Correct: dp[i] represents first i elements
dp[i] = dp[i-1] + nums[i-1]
```

---

## Interview Tips

**How to recognize DP**:
1. Problem asks for optimal value (max/min)
2. Problem asks for number of ways
3. Brute force has overlapping subproblems
4. Problem has constraints (weight, capacity, length)

**How to approach DP problems**:
1. **Start with brute force recursion**
2. **Identify overlapping subproblems**
3. **Add memoization** (top-down DP)
4. **Convert to tabulation** (bottom-up DP)
5. **Optimize space** if possible

**What to say in interview**:
> "This looks like a DP problem because..."
> "Let me define the state as..."
> "The recurrence relation is..."
> "Base cases are..."
> "Time complexity is O(...) because..."
> "Space can be optimized from O(n²) to O(n) by..."

**Pro tips**:
- Draw the DP table for 2D problems
- Trace through small examples
- Verify base cases carefully
- Check if space can be optimized
- Mention time-space tradeoff

---

## LeetCode Problems by Pattern

### 1D DP (Easy to Medium)
| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 70 | Climbing Stairs | Easy | Fibonacci variant |
| 746 | Min Cost Climbing Stairs | Easy | Fibonacci with cost |
| 198 | House Robber | Medium | Rob or skip |
| 213 | House Robber II | Medium | Circular array |
| 152 | Maximum Product Subarray | Medium | Track min and max |
| 91 | Decode Ways | Medium | String DP |
| 139 | Word Break | Medium | String matching |

### 2D DP (Medium to Hard)
| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 62 | Unique Paths | Medium | Grid path count |
| 63 | Unique Paths II | Medium | With obstacles |
| 64 | Minimum Path Sum | Medium | Grid with costs |
| 1143 | Longest Common Subsequence | Medium | String matching |
| 72 | Edit Distance | Medium | String operations |
| 10 | Regular Expression Matching | Hard | Pattern matching |
| 97 | Interleaving String | Medium | Two strings merge |

### Knapsack (Medium to Hard)
| # | Problem | Difficulty | Type |
|---|---------|------------|------|
| 416 | Partition Equal Subset Sum | Medium | 0/1 knapsack |
| 494 | Target Sum | Medium | Count ways |
| 322 | Coin Change | Medium | Unbounded |
| 518 | Coin Change II | Medium | Count ways |
| 474 | Ones and Zeros | Medium | 2D knapsack |

### Subsequence (Medium to Hard)
| # | Problem | Difficulty | Key Pattern |
|---|---------|------------|-------------|
| 300 | Longest Increasing Subsequence | Medium | LIS |
| 1143 | Longest Common Subsequence | Medium | LCS |
| 516 | Longest Palindromic Subsequence | Medium | Reverse LCS |
| 5 | Longest Palindromic Substring | Medium | Expand around center |
| 647 | Palindromic Substrings | Medium | Count palindromes |

### State Machine (Medium to Hard)
| # | Problem | Difficulty | States |
|---|---------|------------|--------|
| 121 | Best Time to Buy/Sell Stock | Easy | 1 transaction |
| 122 | Best Time to Buy/Sell Stock II | Medium | Unlimited |
| 123 | Best Time to Buy/Sell Stock III | Hard | 2 transactions |
| 188 | Best Time to Buy/Sell Stock IV | Hard | k transactions |
| 309 | Best Time with Cooldown | Medium | With cooldown |
| 714 | Best Time with Fee | Medium | With fee |

---

## DP vs Other Techniques

**When to use what?**:

| Scenario | Technique | Example |
|----------|-----------|---------|
| Find optimal value | DP | Knapsack, LIS |
| Count all solutions | Backtracking or DP | N-Queens vs Coin Change |
| Make locally optimal choice | Greedy | Activity Selection |
| No overlapping subproblems | Divide & Conquer | Merge Sort |
| Explore all paths | DFS/BFS | Graph traversal |

**DP vs Greedy**:
```
Greedy works: Activity Selection, Huffman Coding
DP needed: Knapsack, Longest Path
```

---

## Advanced DP Topics

### Bitmask DP
Use bitmask to represent state (traveling salesman, job assignment).

### Digit DP
Count numbers with certain properties (count numbers with digit sum = k).

### Probability DP
Calculate probabilities (expected value, game theory).

### Tree DP
DP on tree structures (subtree DP, re-rooting).

---

*Common interview follow-up*: "Can you optimize the space complexity?"
→ Show rolling array or state compression technique.

*Another follow-up*: "Can you print the actual solution, not just the optimal value?"
→ Store parent pointers or reconstruct from DP table.
