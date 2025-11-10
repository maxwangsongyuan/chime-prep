# Kadane's Algorithm

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Kadane's Algorithm?

Kadane's Algorithm is a **dynamic programming technique** that finds the maximum sum of a contiguous subarray in **O(n) time** with **O(1) space**. It's one of the most elegant and frequently asked algorithms in coding interviews.

**Key characteristics**:
- **Optimal time complexity**: O(n) - single pass through array
- **Minimal space**: O(1) - only two variables needed
- **Simple and elegant**: Easy to understand once you grasp the core insight
- **Foundation for DP**: Great introduction to dynamic programming thinking
- **Wide applications**: Stock trading, signal processing, game theory

## Core Algorithm

```python
def max_subarray_sum(nums):
    """
    Find maximum sum of contiguous subarray.

    Time: O(n) - single pass
    Space: O(1) - two variables
    """
    max_sum = nums[0]        # Global maximum
    current_sum = nums[0]    # Maximum ending at current position

    for i in range(1, len(nums)):
        # Key decision: extend current subarray or start new one
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum
```

**The Core Insight**:
```
At each position, we have TWO choices:
1. Extend the current subarray: current_sum + nums[i]
2. Start a fresh subarray: nums[i]

We choose whichever gives us a larger sum!

If current_sum becomes negative, starting fresh is always better.
```

## Visual Example

```
Array: [-2, 1, -3, 4, -1, 2, 1, -5, 4]

Position 0: nums[0] = -2
  current_sum = -2, max_sum = -2

Position 1: nums[1] = 1
  Choices: extend (-2 + 1 = -1) OR start fresh (1)
  current_sum = max(-1, 1) = 1 ✓ start fresh
  max_sum = max(-2, 1) = 1

Position 2: nums[2] = -3
  Choices: extend (1 + -3 = -2) OR start fresh (-3)
  current_sum = max(-2, -3) = -2 ✓ extend (less bad)
  max_sum = max(1, -2) = 1

Position 3: nums[3] = 4
  Choices: extend (-2 + 4 = 2) OR start fresh (4)
  current_sum = max(2, 4) = 4 ✓ start fresh
  max_sum = max(1, 4) = 4

Position 4: nums[4] = -1
  Choices: extend (4 + -1 = 3) OR start fresh (-1)
  current_sum = max(3, -1) = 3 ✓ extend
  max_sum = max(4, 3) = 4

Position 5: nums[5] = 2
  Choices: extend (3 + 2 = 5) OR start fresh (2)
  current_sum = max(5, 2) = 5 ✓ extend
  max_sum = max(4, 5) = 5

Position 6: nums[6] = 1
  Choices: extend (5 + 1 = 6) OR start fresh (1)
  current_sum = max(6, 1) = 6 ✓ extend
  max_sum = max(5, 6) = 6

Position 7: nums[7] = -5
  Choices: extend (6 + -5 = 1) OR start fresh (-5)
  current_sum = max(1, -5) = 1 ✓ extend
  max_sum = max(6, 1) = 6

Position 8: nums[8] = 4
  Choices: extend (1 + 4 = 5) OR start fresh (4)
  current_sum = max(5, 4) = 5 ✓ extend
  max_sum = max(6, 5) = 6

Final Answer: 6 (subarray [4, -1, 2, 1])
```

## When to Use Kadane's Algorithm

✅ **Use Kadane's Algorithm when**:
- Finding maximum sum of contiguous subarray
- Finding minimum sum of contiguous subarray (negate all elements)
- Maximum product subarray (with modification)
- Best time to buy and sell stock problems
- Finding maximum average subarray
- Any problem asking for "maximum/minimum contiguous sequence"

❌ **Don't use Kadane's Algorithm when**:
- Need to find **non-contiguous** maximum sum (use DP or greedy)
- Need to find **all** subarrays meeting a condition (use sliding window or brute force)
- Array has specific constraints (e.g., must include specific elements)
- Need to track multiple subarrays simultaneously

## Evolution: Brute Force to Kadane's

### Approach 1: Brute Force - O(n³)
```python
def max_subarray_brute(nums):
    """Check every possible subarray."""
    n = len(nums)
    max_sum = float('-inf')

    for i in range(n):           # O(n)
        for j in range(i, n):     # O(n)
            # Calculate sum of nums[i:j+1]
            current_sum = 0
            for k in range(i, j + 1):  # O(n)
                current_sum += nums[k]
            max_sum = max(max_sum, current_sum)

    return max_sum
```
**Time**: O(n³) - three nested loops
**Space**: O(1)

### Approach 2: Optimized Brute Force - O(n²)
```python
def max_subarray_optimized(nums):
    """Calculate sum incrementally."""
    n = len(nums)
    max_sum = float('-inf')

    for i in range(n):           # O(n)
        current_sum = 0
        for j in range(i, n):     # O(n)
            current_sum += nums[j]  # Incremental sum!
            max_sum = max(max_sum, current_sum)

    return max_sum
```
**Time**: O(n²) - eliminated innermost loop
**Space**: O(1)

### Approach 3: Kadane's Algorithm - O(n)
```python
def max_subarray_kadane(nums):
    """Dynamic programming - optimal solution."""
    max_sum = nums[0]
    current_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum
```
**Time**: O(n) - single pass!
**Space**: O(1)

**Why is this O(n)?**
- We visit each element exactly once
- At each step, we do O(1) work (two comparisons, two assignments)
- No nested loops, no recursion
- This is the optimal solution!

---

## Pattern 1: Basic Maximum Subarray Sum

### Template: Maximum Sum

```python
def max_subarray(nums):
    """
    LC 53 - Maximum Subarray

    Time: O(n)
    Space: O(1)
    """
    if not nums:
        return 0

    max_sum = nums[0]      # Best answer so far
    current_sum = nums[0]  # Best ending at current position

    for i in range(1, len(nums)):
        # Extend or start fresh
        current_sum = max(nums[i], current_sum + nums[i])
        # Update global maximum
        max_sum = max(max_sum, current_sum)

    return max_sum
```

**Key points**:
- Initialize with `nums[0]`, not 0 (handles all-negative arrays)
- `current_sum` tracks maximum sum ending at current position
- `max_sum` tracks global maximum across all positions

### Template: Minimum Sum

```python
def min_subarray(nums):
    """
    Find minimum sum of contiguous subarray.

    Approach: Same as maximum, but flip the logic!
    """
    if not nums:
        return 0

    min_sum = nums[0]
    current_sum = nums[0]

    for i in range(1, len(nums)):
        # Choose minimum instead of maximum
        current_sum = min(nums[i], current_sum + nums[i])
        min_sum = min(min_sum, current_sum)

    return min_sum
```

---

## Pattern 2: Track Subarray Indices

### Template: Return Start and End Positions

```python
def max_subarray_with_indices(nums):
    """
    Return (max_sum, start_index, end_index).

    Time: O(n)
    Space: O(1)
    """
    max_sum = nums[0]
    current_sum = nums[0]

    # Track current subarray bounds
    start = 0
    end = 0
    temp_start = 0  # Temporary start when we begin new subarray

    for i in range(1, len(nums)):
        # If starting fresh, update temp_start
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum = current_sum + nums[i]

        # If we found new maximum, update indices
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, start, end
```

**Example**:
```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
max_sum, start, end = max_subarray_with_indices(nums)
# Returns: (6, 3, 6)
# Subarray: nums[3:7] = [4, -1, 2, 1]
```

---

## Pattern 3: Maximum Product Subarray

### Template: Maximum Product (Handle Negatives!)

```python
def max_product_subarray(nums):
    """
    LC 152 - Maximum Product Subarray

    Time: O(n)
    Space: O(1)

    Key insight: Track both max AND min!
    - Negative × negative = positive
    - Min can become max when multiplied by negative
    """
    if not nums:
        return 0

    max_product = nums[0]
    current_max = nums[0]  # Max product ending here
    current_min = nums[0]  # Min product ending here

    for i in range(1, len(nums)):
        num = nums[i]

        # If num is negative, swap max and min
        if num < 0:
            current_max, current_min = current_min, current_max

        # Update max and min
        current_max = max(num, current_max * num)
        current_min = min(num, current_min * num)

        # Update global maximum
        max_product = max(max_product, current_max)

    return max_product
```

**Why track minimum?**
```
Array: [2, 3, -2, 4]

Position 0: num = 2
  current_max = 2, current_min = 2, max_product = 2

Position 1: num = 3
  current_max = max(3, 2*3) = 6
  current_min = min(3, 2*3) = 3
  max_product = 6

Position 2: num = -2 (negative!)
  Swap max and min first: current_max = 3, current_min = 6
  current_max = max(-2, 3*-2) = -2
  current_min = min(-2, 6*-2) = -12
  max_product = 6

Position 3: num = 4
  current_max = max(4, -2*4) = 4
  current_min = min(4, -12*4) = -48
  max_product = 6

Without tracking min, we'd miss that -12 × -2 = 24!
```

**Cleaner version without swap**:
```python
def max_product_subarray_v2(nums):
    """More explicit version."""
    max_product = nums[0]
    current_max = nums[0]
    current_min = nums[0]

    for i in range(1, len(nums)):
        num = nums[i]

        # Calculate all three possibilities
        temp_max = max(num, current_max * num, current_min * num)
        temp_min = min(num, current_max * num, current_min * num)

        current_max = temp_max
        current_min = temp_min
        max_product = max(max_product, current_max)

    return max_product
```

---

## Pattern 4: Circular Array Maximum Sum

### Template: Handle Wrap-Around

```python
def max_circular_subarray(nums):
    """
    LC 918 - Maximum Sum Circular Subarray

    Time: O(n)
    Space: O(1)

    Key insight: Maximum circular sum is either:
    1. Normal Kadane's (no wrap-around)
    2. Total sum - minimum subarray sum (wrap-around)

    Choose the maximum of these two!
    """
    def kadane_max(arr):
        """Standard Kadane's for maximum."""
        max_sum = arr[0]
        current_sum = arr[0]
        for i in range(1, len(arr)):
            current_sum = max(arr[i], current_sum + arr[i])
            max_sum = max(max_sum, current_sum)
        return max_sum

    def kadane_min(arr):
        """Kadane's for minimum."""
        min_sum = arr[0]
        current_sum = arr[0]
        for i in range(1, len(arr)):
            current_sum = min(arr[i], current_sum + arr[i])
            min_sum = min(min_sum, current_sum)
        return min_sum

    # Case 1: Normal maximum (no wrap-around)
    max_normal = kadane_max(nums)

    # Case 2: Circular maximum (with wrap-around)
    # = total_sum - minimum_subarray
    total_sum = sum(nums)
    min_subarray = kadane_min(nums)
    max_circular = total_sum - min_subarray

    # Edge case: all numbers are negative
    # In this case, max_circular = 0 (empty subarray)
    # We should return max_normal instead
    if max_circular == 0:
        return max_normal

    return max(max_normal, max_circular)
```

**Visual explanation**:
```
Array: [5, -3, 5]

Normal Kadane's:
  [5, -3, 5] → max sum = 7 (take all)

Circular case (wrap-around):
  Total sum = 5 + (-3) + 5 = 7
  Minimum subarray = -3
  Circular max = 7 - (-3) = 10

  This represents: [5] + [5] (wrap around, skip -3)

Answer: max(7, 10) = 10 ✓
```

---

## Pattern 5: Best Time to Buy and Sell Stock

### Template: Stock Trading as Kadane's

```python
def max_profit(prices):
    """
    LC 121 - Best Time to Buy and Sell Stock

    Time: O(n)
    Space: O(1)

    Key insight: Transform into maximum subarray problem!
    - Convert prices to price differences
    - Find maximum sum of differences
    """
    if len(prices) < 2:
        return 0

    max_profit = 0
    current_profit = 0

    for i in range(1, len(prices)):
        # Price difference (profit if we sell today)
        price_diff = prices[i] - prices[i - 1]

        # Kadane's algorithm on differences
        current_profit = max(0, current_profit + price_diff)
        max_profit = max(max_profit, current_profit)

    return max_profit
```

**Why this works**:
```
Prices: [7, 1, 5, 3, 6, 4]

Price differences: [1-7, 5-1, 3-5, 6-3, 4-6]
                 = [-6, 4, -2, 3, -2]

Maximum subarray sum = 4 + (-2) + 3 = 5
This corresponds to: buy at 1, sell at 6 → profit = 5 ✓
```

**Simpler direct approach**:
```python
def max_profit_direct(prices):
    """
    More intuitive: track minimum price seen so far.
    """
    if not prices:
        return 0

    min_price = prices[0]
    max_profit = 0

    for price in prices[1:]:
        # Update profit if selling today
        profit = price - min_price
        max_profit = max(max_profit, profit)

        # Update minimum price
        min_price = min(min_price, price)

    return max_profit
```

---

## Pattern 6: Maximum Average Subarray

### Template: Fixed Length

```python
def find_max_average(nums, k):
    """
    LC 643 - Maximum Average Subarray I

    Time: O(n)
    Space: O(1)

    Note: This is sliding window, but related to Kadane's idea
    """
    # Calculate sum of first k elements
    window_sum = sum(nums[:k])
    max_sum = window_sum

    # Slide the window
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)

    return max_sum / k
```

### Template: Variable Length (At Least K)

```python
def find_max_average_atleast_k(nums, k):
    """
    Maximum average of subarray with length >= k.

    Approach: Use prefix sums + Kadane's thinking
    """
    n = len(nums)

    # Calculate prefix sums
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]

    max_avg = float('-inf')

    # For each ending position
    for j in range(k, n + 1):
        # Try all starting positions that give length >= k
        for i in range(j - k + 1):
            avg = (prefix[j] - prefix[i]) / (j - i)
            max_avg = max(max_avg, avg)

    return max_avg
```

---

## LeetCode Problems by Pattern

### Basic Maximum/Minimum Sum
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 53 | Maximum Subarray | Easy | Classic Kadane's - must know! |
| 1749 | Maximum Absolute Sum | Medium | max(Kadane's max, |Kadane's min|) |
| 1191 | K-Concatenation Maximum Sum | Medium | Circular + repeat k times |
| 2272 | Substring with Largest Variance | Medium | Kadane's on character differences |

### With Indices/Constraints
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 325 | Maximum Size Subarray Sum Equals k | Medium | Kadane's + hash map |
| 523 | Continuous Subarray Sum | Medium | Multiple of k constraint |
| 2379 | Minimum Recolors to Get K Consecutive Black | Easy | Kadane's variant |

### Maximum Product
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 152 | Maximum Product Subarray | Medium | Track both max and min |
| 1567 | Maximum Length of Subarray With Positive Product | Medium | Count negatives |

### Circular Array
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 918 | Maximum Sum Circular Subarray | Medium | Total - min subarray |
| 1186 | Maximum Subarray Sum with One Deletion | Medium | Track with/without deletion |

### Stock Trading
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 121 | Best Time to Buy and Sell Stock | Easy | Single transaction |
| 122 | Best Time to Buy and Sell Stock II | Medium | Multiple transactions |
| 123 | Best Time to Buy and Sell Stock III | Hard | At most 2 transactions |
| 188 | Best Time to Buy and Sell Stock IV | Hard | At most k transactions |
| 714 | Best Time to Buy and Sell Stock with Fee | Medium | Transaction fee |

### 2D Extensions
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 363 | Max Sum Rectangle No Larger Than K | Hard | Kadane's in 2D + BST |
| 1444 | Number of Ways to Cut a Pizza | Hard | DP with Kadane's |

---

## Time & Space Complexity

**Standard Kadane's Algorithm**:
- **Time**: O(n) - single pass through array
- **Space**: O(1) - only two variables (`max_sum`, `current_sum`)

**Why is this optimal?**
- We MUST look at every element at least once → Ω(n) lower bound
- Kadane's achieves this → O(n) is optimal!
- No extra space beyond input → O(1) is optimal!

**Comparison with other approaches**:
```
Approach              Time       Space
------------------------------------------
Brute Force          O(n³)      O(1)
Optimized Brute      O(n²)      O(1)
Divide & Conquer     O(n log n) O(log n)  recursion stack
Kadane's (DP)        O(n)       O(1)      ← OPTIMAL!
```

**Variants complexity**:
- **Maximum product**: O(n) time, O(1) space (track max and min)
- **Circular array**: O(n) time, O(1) space (run Kadane's twice)
- **With indices**: O(n) time, O(1) space (track start/end)
- **2D Kadane's**: O(n²m) time for n×m matrix

---

## Common Mistakes

1. **Wrong initialization**:
```python
# ❌ Wrong: initializing to 0 fails for all-negative arrays
max_sum = 0
current_sum = 0

# ✓ Correct: initialize with first element
max_sum = nums[0]
current_sum = nums[0]
```

**Example where 0 initialization fails**:
```python
nums = [-3, -2, -5, -1]
# Expected: -1 (best we can do)
# With 0 init: returns 0 (empty subarray - usually not allowed!)
```

2. **Forgetting to update max_sum**:
```python
# ❌ Wrong: only tracking current_sum
for i in range(1, len(nums)):
    current_sum = max(nums[i], current_sum + nums[i])
return current_sum  # Only returns last position's max!

# ✓ Correct: track global maximum
for i in range(1, len(nums)):
    current_sum = max(nums[i], current_sum + nums[i])
    max_sum = max(max_sum, current_sum)
return max_sum
```

3. **Not handling product correctly**:
```python
# ❌ Wrong: only tracking max (misses negative × negative)
current_max = max(nums[i], current_max * nums[i])

# ✓ Correct: track both max and min
temp_max = max(nums[i], current_max * nums[i], current_min * nums[i])
temp_min = min(nums[i], current_max * nums[i], current_min * nums[i])
```

4. **Circular array edge case**:
```python
# ❌ Wrong: not handling all-negative arrays
max_circular = total_sum - min_subarray
return max(max_normal, max_circular)

# ✓ Correct: check for empty subarray case
if max_circular == 0:  # All elements in min subarray
    return max_normal
return max(max_normal, max_circular)
```

5. **Off-by-one in loop**:
```python
# ❌ Wrong: starting from index 0
for i in range(len(nums)):
    current_sum = max(nums[i], current_sum + nums[i])

# ✓ Correct: initialize with nums[0], start loop from 1
max_sum = nums[0]
current_sum = nums[0]
for i in range(1, len(nums)):
    current_sum = max(nums[i], current_sum + nums[i])
```

---

## Interview Tips

**When explaining Kadane's Algorithm**:
> "At each position, I decide whether to extend the current subarray or start a new one. I choose whichever gives a larger sum. This works because if the current sum becomes negative, it can't help future elements, so we start fresh."

**How to derive the recurrence**:
1. Define `dp[i]` = maximum sum ending at position i
2. Recurrence: `dp[i] = max(nums[i], dp[i-1] + nums[i])`
3. Answer: `max(dp[0], dp[1], ..., dp[n-1])`
4. Optimize space: We only need `dp[i-1]` to compute `dp[i]`, so use one variable!

**Common follow-ups**:
- "What if array is empty?" → Return 0 or handle as edge case
- "What if all numbers are negative?" → Return the largest (least negative) number
- "Can you return the actual subarray?" → Track start/end indices
- "What about circular arrays?" → Use total_sum - min_subarray trick
- "What about 2D arrays?" → Apply Kadane's on compressed rows

**Optimization discussions**:
- "Can we do better than O(n)?" → No, we must see each element at least once
- "Can we use less than O(1) space?" → No, we need at least two variables
- "What if array doesn't fit in memory?" → Streaming algorithm: same approach works!

**Pro tips**:
- Draw a diagram showing current_sum and max_sum at each step
- Explain the "start fresh vs. extend" decision clearly
- Mention that this is dynamic programming (optimal substructure)
- Compare to brute force O(n²) or O(n³) to show improvement
- Test with edge cases: empty, single element, all negative, all positive

---

## Why Kadane's Algorithm Works

**The DP Principle**:

Define `dp[i]` = maximum sum of subarray ending at index i

**Recurrence relation**:
```
dp[i] = max(nums[i], dp[i-1] + nums[i])
```

**Why?**
- Either the maximum subarray ending at i includes previous elements: `dp[i-1] + nums[i]`
- Or it starts fresh at i: `nums[i]`
- We can't skip elements in the middle (must be contiguous)
- So these are the ONLY two choices!

**Example proof**:
```
Array: [-2, 1, -3, 4, -1, 2]

dp[0] = -2              (only choice: start at 0)
dp[1] = max(1, -2+1)    = 1      (start fresh at 1)
dp[2] = max(-3, 1-3)    = -2     (extend from 1)
dp[3] = max(4, -2+4)    = 4      (start fresh at 3)
dp[4] = max(-1, 4-1)    = 3      (extend from 3)
dp[5] = max(2, 3+2)     = 5      (extend from 3,4,5)

Answer = max(dp[0..5]) = 5
```

**Space optimization**:
- We only need `dp[i-1]` to compute `dp[i]`
- So we can use just one variable `current_sum` instead of array
- This reduces space from O(n) to O(1)!

---

## Kadane's Template Checklist

Before starting a Kadane's problem, ask:

1. ✓ Am I looking for maximum/minimum of a **contiguous** subarray?
2. ✓ Do I need to track indices, or just the sum?
3. ✓ Are there special conditions (product, circular, constraints)?
4. ✓ How do I handle all-negative arrays? (Initialize with nums[0])
5. ✓ Do I need to track both max and min? (For product problems)
6. ✓ Is there a wrap-around case? (Circular array)

**Standard template**:
```python
def kadane(nums):
    max_sum = nums[0]
    current_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum
```

---

## Related Techniques

**Kadane's Algorithm relates to**:
- **Dynamic Programming**: Kadane's is a 1D DP problem
- **Sliding Window**: Similar idea of maintaining a window, but Kadane's allows shrinking to size 0
- **Prefix Sums**: Can solve with prefix sums in O(n²), but Kadane's is O(n)
- **Divide and Conquer**: Can solve with D&C in O(n log n), but Kadane's is better

**Difference from sliding window**:
- **Sliding window**: Fixed or variable size, but always maintains at least one element
- **Kadane's**: Can "start fresh" effectively making window size 0 then growing again
- **Kadane's**: Doesn't track left/right pointers explicitly

**Comparison**:
```
Problem: Maximum sum subarray of size k (fixed)
→ Use sliding window: O(n) with explicit window boundaries

Problem: Maximum sum of any contiguous subarray
→ Use Kadane's: O(n) with implicit window via current_sum
```

---

## Advanced: 2D Kadane's Algorithm

For finding maximum sum rectangle in a 2D matrix:

```python
def max_sum_rectangle(matrix):
    """
    Find maximum sum rectangle in 2D matrix.

    Time: O(n² × m) for n×m matrix
    Space: O(m)

    Approach:
    1. Fix top and bottom rows
    2. Compress columns into 1D array
    3. Run Kadane's on compressed array
    """
    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])
    max_sum = float('-inf')

    # Try all pairs of rows (top, bottom)
    for top in range(rows):
        # Compressed column sums
        col_sums = [0] * cols

        for bottom in range(top, rows):
            # Add current row to compression
            for col in range(cols):
                col_sums[col] += matrix[bottom][col]

            # Run Kadane's on compressed array
            current_sum = col_sums[0]
            kadane_max = col_sums[0]

            for i in range(1, cols):
                current_sum = max(col_sums[i], current_sum + col_sums[i])
                kadane_max = max(kadane_max, current_sum)

            max_sum = max(max_sum, kadane_max)

    return max_sum
```

**Visual example**:
```
Matrix:
[ 1,  2, -1, -4]
[-8, -3,  4,  2]
[ 3,  8,  10, 1]

Fix top=0, bottom=2 (all rows):
Compress columns: [1-8+3, 2-3+8, -1+4+10, -4+2+1]
                = [-4, 7, 13, -1]
Run Kadane's: max sum = 7 + 13 = 20
This represents rectangle from (0,1) to (2,2)
```

---

## Real-World Applications

**Where Kadane's Algorithm is used**:

1. **Financial Analysis**:
   - Maximum profit from stock price differences
   - Best period for investment
   - Risk analysis (maximum drawdown)

2. **Signal Processing**:
   - Finding maximum energy subsequence
   - Noise reduction in signals
   - Pattern recognition

3. **Genomics**:
   - Finding GC-rich regions in DNA
   - Maximum likelihood sequence alignment
   - Gene expression analysis

4. **Image Processing**:
   - Maximum sum rectangle in images
   - Feature detection
   - Region of interest extraction

5. **Game Development**:
   - Maximum score sequence in games
   - Combo system optimization
   - Resource management

---

## Complexity Cheat Sheet

| Variant | Time | Space | Key Technique |
|---------|------|-------|---------------|
| Basic Max Sum | O(n) | O(1) | Standard Kadane's |
| With Indices | O(n) | O(1) | Track start/end |
| Min Sum | O(n) | O(1) | Flip logic (min instead of max) |
| Max Product | O(n) | O(1) | Track both max and min |
| Circular Array | O(n) | O(1) | Total - min subarray |
| Stock Trading | O(n) | O(1) | Transform to differences |
| 2D Matrix | O(n²m) | O(m) | Compress rows, run 1D Kadane's |
| Max Average (fixed k) | O(n) | O(1) | Sliding window |

---

## Common Interview Follow-ups

**Q: Can you modify to return the actual subarray, not just the sum?**
A: Track start and end indices:
```python
def max_subarray_with_array(nums):
    max_sum = nums[0]
    current_sum = nums[0]
    start = end = 0
    temp_start = 0

    for i in range(1, len(nums)):
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum += nums[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return nums[start:end+1]
```

**Q: What if we can remove at most one element?**
A: Track two states - with and without deletion:
```python
def max_subarray_one_deletion(nums):
    # no_delete[i] = max sum ending at i, no deletion
    # one_delete[i] = max sum ending at i, with one deletion
    no_delete = nums[0]
    one_delete = 0
    max_sum = nums[0]

    for i in range(1, len(nums)):
        one_delete = max(one_delete + nums[i], no_delete)
        no_delete = max(nums[i], no_delete + nums[i])
        max_sum = max(max_sum, no_delete, one_delete)

    return max_sum
```

**Q: What about finding subarrays with sum exactly equal to k?**
A: That's a different problem - use prefix sums + hash map:
```python
def subarray_sum_equals_k(nums, k):
    count = 0
    prefix_sum = 0
    sum_count = {0: 1}  # prefix_sum: frequency

    for num in nums:
        prefix_sum += num
        if prefix_sum - k in sum_count:
            count += sum_count[prefix_sum - k]
        sum_count[prefix_sum] = sum_count.get(prefix_sum, 0) + 1

    return count
```

**Q: How would you parallelize Kadane's algorithm?**
A: Use divide and conquer:
- Split array into chunks
- Run Kadane's on each chunk in parallel
- Combine results by considering cross-boundary subarrays
- Time: O(n/p + log p) with p processors

---

*Interview insight*: Kadane's algorithm is a perfect example of how dynamic programming can reduce O(n²) brute force to O(n) by avoiding redundant calculations. Always mention this optimization story in interviews!
