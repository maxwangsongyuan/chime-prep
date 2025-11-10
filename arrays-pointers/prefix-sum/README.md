# Prefix Sum Technique

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐ Very High

## What is Prefix Sum?

Prefix sum (also called cumulative sum) is a **preprocessing technique** that allows you to answer **range sum queries** in **O(1) time** after **O(n) preprocessing**.

**Key characteristics**:
- **Reduces time complexity**: From O(n) per query to O(1) per query
- **Space-time tradeoff**: Uses O(n) extra space to save time
- **Preprocessing pattern**: Build once, query many times
- **Foundation for advanced techniques**: Difference arrays, 2D prefix sums, hash map optimizations

## Core Concept

```
Original array:  [3, 1, 4, 1, 5, 9, 2, 6]
Index:            0  1  2  3  4  5  6  7

Prefix sum:      [3, 4, 8, 9, 14, 23, 25, 31]
                  ↑  ↑  ↑  ↑   ↑   ↑   ↑   ↑
                  3  3+1 4+4 8+1 9+5 ...

prefix[i] = sum of all elements from index 0 to i
prefix[i] = arr[0] + arr[1] + ... + arr[i]
```

**Key insight**:
```
Sum of arr[left..right] = prefix[right] - prefix[left - 1]

Example: Sum of arr[2..5] = sum(4, 1, 5, 9) = 19
Using prefix sum: prefix[5] - prefix[1] = 23 - 4 = 19 ✓
```

## When to Use Prefix Sum

✅ **Use Prefix Sum when**:
- Multiple range sum queries on **static array** (no updates)
- Find subarrays with specific sum properties
- Count subarrays satisfying a condition
- 2D matrix range sum queries
- Need O(1) query time after preprocessing

❌ **Don't use Prefix Sum when**:
- Array is frequently updated (use Fenwick Tree or Segment Tree instead)
- Only one or two queries (preprocessing overhead not worth it)
- Need other range operations (min, max, product) - use different techniques
- Memory is extremely constrained and many queries not expected

## Three Main Patterns

### Pattern 1: Basic Range Sum Query
Preprocess array, answer multiple range sum queries in O(1).

```
Query: "What is sum from index 2 to 5?"
Answer: prefix[5] - prefix[1] in O(1) time
```

### Pattern 2: Prefix Sum + Hash Map
Find subarrays with target sum using cumulative sum and hash map.

```
Key insight: If prefix[j] - prefix[i] = target
             Then subarray from i+1 to j has sum = target
Use hash map to find previous prefix sums in O(1)
```

### Pattern 3: 2D Prefix Sum
Answer range sum queries on 2D matrices in O(1).

```
Inclusion-Exclusion principle:
sum(rect) = prefix[r2][c2] - prefix[r1-1][c2] - prefix[r2][c1-1] + prefix[r1-1][c1-1]
```

---

## Pattern 1: Basic Prefix Sum

### Building Prefix Sum Array

```python
def build_prefix_sum(arr):
    """
    Build prefix sum array.

    Time: O(n) - single pass through array
    Space: O(n) - store prefix sum array

    Returns array where prefix[i] = sum(arr[0..i])
    """
    n = len(arr)
    prefix = [0] * n

    prefix[0] = arr[0]
    for i in range(1, n):
        prefix[i] = prefix[i - 1] + arr[i]

    return prefix
```

**Visual example**:
```
arr:    [3,  1,  4,  1,  5,  9,  2,  6]
         ↓   ↓   ↓   ↓   ↓   ↓   ↓   ↓
prefix: [3,  4,  8,  9, 14, 23, 25, 31]

Calculation:
prefix[0] = arr[0] = 3
prefix[1] = prefix[0] + arr[1] = 3 + 1 = 4
prefix[2] = prefix[1] + arr[2] = 4 + 4 = 8
prefix[3] = prefix[2] + arr[3] = 8 + 1 = 9
...
```

### Querying Range Sum

```python
def range_sum(prefix, left, right):
    """
    Get sum of arr[left..right] using prefix sum.

    Time: O(1) - constant time calculation
    Space: O(1)

    Formula:
    - If left == 0: return prefix[right]
    - Otherwise: return prefix[right] - prefix[left - 1]
    """
    if left == 0:
        return prefix[right]
    return prefix[right] - prefix[left - 1]
```

**Visual example**:
```
arr:    [3,  1,  4,  1,  5,  9,  2,  6]
Index:   0   1   2   3   4   5   6   7
prefix: [3,  4,  8,  9, 14, 23, 25, 31]

Query: Sum from index 2 to 5 (arr[2..5] = [4, 1, 5, 9])

Answer: prefix[5] - prefix[1] = 23 - 4 = 19 ✓

Why this works:
prefix[5] = sum(arr[0..5]) = 3+1+4+1+5+9 = 23
prefix[1] = sum(arr[0..1]) = 3+1 = 4
prefix[5] - prefix[1] = sum(arr[2..5]) = 19
```

### Alternative: Prefix Sum with Padding

```python
def build_prefix_sum_padded(arr):
    """
    Build prefix sum with extra 0 at start.
    Simplifies range sum calculation (no special case for left=0).

    Time: O(n)
    Space: O(n+1)

    prefix[i] now represents sum(arr[0..i-1])
    """
    n = len(arr)
    prefix = [0] * (n + 1)  # Extra element at start

    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]

    return prefix

def range_sum_padded(prefix, left, right):
    """
    Get sum using padded prefix array.

    Time: O(1)

    No special case needed! Always:
    sum(arr[left..right]) = prefix[right + 1] - prefix[left]
    """
    return prefix[right + 1] - prefix[left]
```

**Visual example with padding**:
```
arr:    [3,  1,  4,  1,  5,  9,  2,  6]
Index:   0   1   2   3   4   5   6   7

prefix: [0,  3,  4,  8,  9, 14, 23, 25, 31]
Index:   0   1   2   3   4   5   6   7   8

Query: Sum from index 2 to 5
Answer: prefix[6] - prefix[2] = 23 - 4 = 19 ✓

Simpler formula (no edge case for left=0):
sum(arr[left..right]) = prefix[right + 1] - prefix[left]
```

---

## Pattern 2: Prefix Sum + Hash Map

This powerful pattern finds **subarrays with target sum** in O(n) time.

### Key Insight

```
If we want subarrays with sum = k:
  prefix[j] - prefix[i] = k
  ⟹ prefix[i] = prefix[j] - k

So at each position j:
- Calculate current prefix sum
- Check if (prefix - k) exists in hash map
- If yes, we found subarray(s) with sum k
- Store current prefix sum in hash map
```

### Template: Count Subarrays with Sum K

```python
def count_subarrays_sum_k(arr, k):
    """
    Count subarrays with sum equal to k.

    Time: O(n) - single pass
    Space: O(n) - hash map for prefix sums

    Approach:
    1. Use hash map: prefix_sum -> count of times seen
    2. For each position, check if (current_sum - k) exists
    3. If yes, those are starting points for subarrays ending here

    Key insight:
    If prefix[j] - prefix[i] = k, then arr[i+1..j] sums to k
    """
    from collections import defaultdict

    prefix_count = defaultdict(int)
    prefix_count[0] = 1  # Empty prefix (handles subarrays starting at index 0)

    current_sum = 0
    count = 0

    for num in arr:
        current_sum += num

        # Check if there's a prefix with sum = current_sum - k
        # If yes, subarray from that point to here has sum = k
        if current_sum - k in prefix_count:
            count += prefix_count[current_sum - k]

        # Store current prefix sum
        prefix_count[current_sum] += 1

    return count
```

**Detailed example**:
```
arr = [1, 2, 3, 4, 5], k = 5

Step-by-step:
prefix_count = {0: 1}  # Initialize with 0
count = 0

i=0, num=1: current_sum=1
  Check: (1 - 5 = -4) in map? No
  Store: prefix_count = {0:1, 1:1}

i=1, num=2: current_sum=3
  Check: (3 - 5 = -2) in map? No
  Store: prefix_count = {0:1, 1:1, 3:1}

i=2, num=3: current_sum=6
  Check: (6 - 5 = 1) in map? Yes! count += 1
  (Found subarray [2,3] with sum 5)
  Store: prefix_count = {0:1, 1:1, 3:1, 6:1}

i=3, num=4: current_sum=10
  Check: (10 - 5 = 5) in map? No
  Store: prefix_count = {0:1, 1:1, 3:1, 6:1, 10:1}

i=4, num=5: current_sum=15
  Check: (15 - 5 = 10) in map? Yes! count += 1
  (Found subarray [5] with sum 5)
  Store: prefix_count = {0:1, 1:1, 3:1, 6:1, 10:1, 15:1}

Final count = 2
Subarrays: [2,3] and [5]
```

### Why Initialize with {0: 1}?

```
This handles subarrays that start from index 0.

Example: arr = [5, 2, 3], k = 5

At i=0, num=5: current_sum=5
  Check: (5 - 5 = 0) in map? Yes! (because of {0:1})
  This correctly identifies [5] as a valid subarray

Without {0:1}, we'd miss subarrays starting at index 0!
```

### Template: Find Subarray with Sum K

```python
def find_subarray_sum_k(arr, k):
    """
    Find first subarray with sum equal to k.

    Time: O(n)
    Space: O(n)

    Returns: [start_index, end_index] or None
    """
    prefix_sum_index = {0: -1}  # prefix_sum -> index where it occurred

    current_sum = 0

    for i, num in enumerate(arr):
        current_sum += num

        # Check if we can form sum k
        if current_sum - k in prefix_sum_index:
            start = prefix_sum_index[current_sum - k] + 1
            return [start, i]

        # Store current prefix sum and index
        if current_sum not in prefix_sum_index:
            prefix_sum_index[current_sum] = i

    return None
```

**Example**:
```
arr = [1, 4, 20, 3, 10, 5], k = 33

prefix_sum_index = {0: -1}

i=0, num=1: current_sum=1
  Check: (1 - 33 = -32) in map? No
  Store: {0:-1, 1:0}

i=1, num=4: current_sum=5
  Check: (5 - 33 = -28) in map? No
  Store: {0:-1, 1:0, 5:1}

i=2, num=20: current_sum=25
  Check: (25 - 33 = -8) in map? No
  Store: {0:-1, 1:0, 5:1, 25:2}

i=3, num=3: current_sum=28
  Check: (28 - 33 = -5) in map? No
  Store: {0:-1, 1:0, 5:1, 25:2, 28:3}

i=4, num=10: current_sum=38
  Check: (38 - 33 = 5) in map? Yes! at index 1
  start = 1 + 1 = 2
  return [2, 4]  → subarray [20, 3, 10] sums to 33 ✓
```

---

## Pattern 3: 2D Prefix Sum

For 2D matrices, we can answer range sum queries in O(1) after O(m×n) preprocessing.

### Building 2D Prefix Sum

```python
def build_2d_prefix_sum(matrix):
    """
    Build 2D prefix sum matrix.

    Time: O(m × n)
    Space: O(m × n)

    prefix[i][j] = sum of all elements in rectangle from (0,0) to (i,j)

    Formula:
    prefix[i][j] = matrix[i][j]
                   + prefix[i-1][j]      (top rectangle)
                   + prefix[i][j-1]      (left rectangle)
                   - prefix[i-1][j-1]    (counted twice, subtract once)
    """
    if not matrix or not matrix[0]:
        return []

    m, n = len(matrix), len(matrix[0])

    # Add padding row and column for easier calculation
    prefix = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            prefix[i][j] = (matrix[i-1][j-1] +
                           prefix[i-1][j] +
                           prefix[i][j-1] -
                           prefix[i-1][j-1])

    return prefix
```

**Visual example**:
```
Original matrix:
  1  2  3
  4  5  6
  7  8  9

Prefix sum matrix (with padding):
  0   0   0   0
  0   1   3   6    (1, 1+2, 1+2+3)
  0   5  12  21    (1+4, 1+2+4+5, 1+2+3+4+5+6)
  0  12  27  45    (sum of all elements up to that point)

Calculation of prefix[2][2] = 12:
= matrix[1][1] + prefix[1][2] + prefix[2][1] - prefix[1][1]
= 5 + 3 + 5 - 1 = 12 ✓

Visual:
      ┌───┬───┐
    1 │ 2 │ 3 │  prefix[1][2] = 3 (top rectangle)
  ┌───┼───┼───┤
  │ 4 │ 5 │   │  prefix[2][1] = 5 (left rectangle)
  └───┴───┴───┘  prefix[1][1] = 1 (overlap, subtract)
                 matrix[1][1] = 5 (current cell)
                 Total = 5 + 3 + 5 - 1 = 12
```

### Querying 2D Range Sum

```python
def range_sum_2d(prefix, r1, c1, r2, c2):
    """
    Get sum of rectangle from (r1,c1) to (r2,c2).

    Time: O(1)
    Space: O(1)

    Using inclusion-exclusion principle:
    sum = total rectangle - top - left + overlap

    Formula:
    sum = prefix[r2+1][c2+1]
        - prefix[r1][c2+1]      (subtract top rectangle)
        - prefix[r2+1][c1]      (subtract left rectangle)
        + prefix[r1][c1]        (add back overlap)
    """
    return (prefix[r2 + 1][c2 + 1] -
            prefix[r1][c2 + 1] -
            prefix[r2 + 1][c1] +
            prefix[r1][c1])
```

**Visual example**:
```
Matrix:
  1  2  3
  4  5  6
  7  8  9

Query: Sum of rectangle from (1,1) to (2,2)
This is the bottom-right 2×2 submatrix: [5,6,8,9]

Using prefix sum:
prefix[3][3] = 45  (entire matrix)
prefix[1][3] = 6   (rows 0-0, cols 0-2: [1,2,3])
prefix[3][1] = 12  (rows 0-2, cols 0-0: [1,4,7])
prefix[1][1] = 1   (top-left corner: [1])

sum = 45 - 6 - 12 + 1 = 28 ✓

Verify: 5 + 6 + 8 + 9 = 28 ✓

Visual:
  Total (45)        Subtract top (6)     Subtract left (12)   Add overlap (1)
  ╔═══╤═══╤═══╗     ╔═══╤═══╤═══╗       ╔═══╤═══╤═══╗       ╔═══╤═══╤═══╗
  ║ 1 │ 2 │ 3 ║     ║ 1 │ 2 │ 3 ║       ║ 1 │ 2 │ 3 ║       ║ 1 │   │   ║
  ╟───┼───┼───╢     ╚═══╧═══╧═══╝       ╟───┼───┼───╢       ╚═══╧═══╧═══╝
  ║ 4 │ 5 │ 6 ║                         ║ 4 │   │   ║
  ╟───┼───┼───╢                         ╟───┼───┼───╢
  ║ 7 │ 8 │ 9 ║                         ║ 7 │   │   ║
  ╚═══╧═══╧═══╝                         ╚═══╧═══╧═══╝
```

---

## Advanced Pattern: Difference Array

Difference array is the **inverse** of prefix sum. Used for **range update** operations.

```python
def build_difference_array(arr):
    """
    Build difference array for efficient range updates.

    diff[i] = arr[i] - arr[i-1]

    Time: O(n)
    Space: O(n)

    Use case: Update range [l, r] by adding x
    - diff[l] += x
    - diff[r+1] -= x
    Then reconstruct array with prefix sum of diff
    """
    n = len(arr)
    diff = [0] * n

    diff[0] = arr[0]
    for i in range(1, n):
        diff[i] = arr[i] - arr[i - 1]

    return diff

def range_update(diff, left, right, val):
    """
    Add val to all elements in range [left, right].

    Time: O(1) per update!
    Space: O(1)
    """
    diff[left] += val
    if right + 1 < len(diff):
        diff[right + 1] -= val

def reconstruct_from_diff(diff):
    """
    Reconstruct array from difference array using prefix sum.

    Time: O(n)
    Space: O(n)
    """
    n = len(diff)
    arr = [0] * n

    arr[0] = diff[0]
    for i in range(1, n):
        arr[i] = arr[i - 1] + diff[i]

    return arr
```

**Example**:
```
arr = [1, 3, 5, 7, 9]

diff = [1, 2, 2, 2, 2]
       (1, 3-1, 5-3, 7-5, 9-7)

Update range [1, 3] by +10:
  diff[1] += 10  → diff = [1, 12, 2, 2, 2]
  diff[4] -= 10  → diff = [1, 12, 2, 2, -8]

Reconstruct:
  arr[0] = 1
  arr[1] = 1 + 12 = 13
  arr[2] = 13 + 2 = 15
  arr[3] = 15 + 2 = 17
  arr[4] = 17 + (-8) = 9

Result: [1, 13, 15, 17, 9]
Verify: Original [1,3,5,7,9], add 10 to [1,3] → [1,13,15,17,9] ✓
```

---

## Common Patterns Summary

| Pattern | Use Case | Time | Space |
|---------|----------|------|-------|
| Basic Prefix Sum | Multiple range sum queries | O(1) query | O(n) |
| Prefix Sum + HashMap | Find subarrays with target sum | O(n) | O(n) |
| 2D Prefix Sum | 2D range sum queries | O(1) query | O(m×n) |
| Difference Array | Multiple range updates | O(1) update | O(n) |

---

## LeetCode Problems by Pattern

### Basic Prefix Sum
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 303 | Range Sum Query - Immutable | Easy | Classic basic prefix sum |
| 304 | Range Sum Query 2D - Immutable | Medium | 2D prefix sum template |
| 1480 | Running Sum of 1d Array | Easy | Introduction problem |
| 2090 | K Radius Subarray Averages | Medium | Sliding window + prefix |

### Prefix Sum + Hash Map
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 560 | Subarray Sum Equals K | Medium | Most important pattern |
| 523 | Continuous Subarray Sum | Medium | Modulo arithmetic |
| 525 | Contiguous Array | Medium | Transform 0→-1, find sum=0 |
| 974 | Subarray Sums Divisible by K | Medium | Modulo with hash map |
| 1590 | Make Sum Divisible by P | Medium | Hard variant |

### 2D Prefix Sum
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 304 | Range Sum Query 2D - Immutable | Medium | Template problem |
| 1277 | Count Square Submatrices with All Ones | Medium | DP + prefix sum |
| 1314 | Matrix Block Sum | Medium | 2D range sum |

### Difference Array
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 370 | Range Addition | Medium | Classic difference array |
| 1094 | Car Pooling | Medium | Timeline + difference |
| 1109 | Corporate Flight Bookings | Medium | Range updates |

---

## Time & Space Complexity

**Prefix Sum Construction**:
- Time: O(n) - single pass through array
- Space: O(n) - store prefix array

**Range Sum Query**:
- Time: O(1) - constant calculation
- Space: O(1)

**Prefix Sum + Hash Map (Subarray Sum)**:
- Time: O(n) - single pass with hash map lookups
- Space: O(n) - hash map stores up to n prefix sums

**2D Prefix Sum Construction**:
- Time: O(m × n) - visit each cell once
- Space: O(m × n) - store 2D prefix matrix

**2D Range Sum Query**:
- Time: O(1) - four lookups
- Space: O(1)

**Comparison with brute force**:
```
Range sum queries (k queries on array of size n):
Brute force: O(k × n) - recalculate sum for each query
Prefix sum: O(n + k) - O(n) preprocessing + O(1) per query
Speedup: Significant when k is large!
```

---

## Common Mistakes

1. **Off-by-one errors in range sum**:
```python
# ❌ Wrong: doesn't handle left=0 correctly
def range_sum(prefix, left, right):
    return prefix[right] - prefix[left - 1]  # Crashes when left=0!

# ✓ Correct: check for left=0
def range_sum(prefix, left, right):
    if left == 0:
        return prefix[right]
    return prefix[right] - prefix[left - 1]

# ✓ Better: use padding to avoid edge case
prefix = [0] + prefix  # Add 0 at start
def range_sum(prefix, left, right):
    return prefix[right + 1] - prefix[left]  # Always works!
```

2. **Forgetting {0: 1} initialization in hash map pattern**:
```python
# ❌ Wrong: misses subarrays starting at index 0
prefix_count = {}

# ✓ Correct: initialize with 0
prefix_count = {0: 1}
```

3. **Integer overflow** (in languages without arbitrary precision):
```python
# In Python, no issue (arbitrary precision integers)
# In C++/Java, use long long or long
# Watch out when sum can exceed int range
```

4. **Not using padding in 2D prefix sum**:
```python
# ❌ Wrong: complex edge case handling
prefix = [[0] * n for _ in range(m)]

# ✓ Correct: add padding row and column
prefix = [[0] * (n + 1) for _ in range(m + 1)]
```

5. **Confusing prefix sum with sliding window**:
```python
# Prefix sum: For static array, multiple queries
# Sliding window: For finding subarray with property, single pass

# Use prefix sum: "Answer Q queries asking sum of arr[l..r]"
# Use sliding window: "Find longest subarray with sum ≤ k"
```

---

## Interview Tips

**When asked about range queries**:
> "For static arrays with multiple range sum queries, prefix sum reduces query time from O(n) to O(1) with O(n) preprocessing."

**When to combine with hash map**:
- Finding subarrays with **exact sum**
- Finding subarrays with sum **divisible by k**
- Finding subarrays with **equal 0s and 1s** (transform + sum=0)

**How to explain prefix sum + hash map**:
1. "We're looking for pairs (i, j) where prefix[j] - prefix[i] = k"
2. "Rearranging: prefix[i] = prefix[j] - k"
3. "So at each j, check if (prefix[j] - k) exists in hash map"
4. "This finds all valid starting points i for subarrays ending at j"

**Common follow-ups**:
- "What if array is updated?" → Use Fenwick Tree or Segment Tree
- "What about range product/max/min?" → Different techniques needed
- "Can you solve with O(1) space?" → Usually no, unless special properties
- "What about 3D arrays?" → Same concept, more complex formula

---

## Why Prefix Sum Works

**Mathematical foundation**:
```
Let S(i, j) = sum of arr[i..j]

By definition:
prefix[i] = S(0, i) = arr[0] + arr[1] + ... + arr[i]

Therefore:
S(i, j) = arr[i] + arr[i+1] + ... + arr[j]
        = (arr[0] + ... + arr[j]) - (arr[0] + ... + arr[i-1])
        = prefix[j] - prefix[i-1]

Proof of correctness:
All terms arr[0] through arr[i-1] cancel out,
leaving only arr[i] through arr[j] ✓
```

**Why O(1) query time?**:
```
Without prefix sum:
sum(arr[i..j]) requires adding j-i+1 elements → O(n) worst case

With prefix sum:
sum(arr[i..j]) = prefix[j] - prefix[i-1] → 1 subtraction → O(1) ✓

Tradeoff: Use O(n) extra space to save time
Worth it when: Many queries (amortized cost)
```

---

## Template Checklist

Before using prefix sum, ask:

1. ✓ Is the array static (no updates between queries)?
2. ✓ Are there multiple range sum queries?
3. ✓ Can I afford O(n) extra space?
4. ✓ For subarray sum problems, can I use hash map?
5. ✓ For 2D, can I afford O(m×n) preprocessing?
6. ✓ Did I handle edge cases (empty array, left=0)?

---

## Related Techniques

**Prefix Sum relates to**:
- **Sliding Window**: Both deal with subarrays, but different use cases
  - Prefix sum: Multiple queries, O(n) space
  - Sliding window: Single pass, O(1) space
- **Fenwick Tree**: Prefix sum + updates in O(log n)
- **Segment Tree**: Generalization for range min/max/sum with updates
- **Difference Array**: Inverse of prefix sum (for range updates)
- **Cumulative Frequency**: Same concept in statistics

**Difference from sliding window**:
```
Prefix Sum:
- Static array (no updates)
- Multiple queries
- O(n) space
- O(1) query time
- Example: "Answer Q queries for sum(arr[l..r])"

Sliding Window:
- May have updates/single pass
- Find specific subarray
- O(1) space (usually)
- O(n) total time
- Example: "Find longest subarray with sum ≤ k"
```

---

## Advanced: Prefix Sum Optimizations

### Space Optimization for Range Queries

If you only need to answer queries and don't need to store prefix array:
```python
# Space: O(1) instead of O(n)
# But only works for sequential processing
cumsum = 0
for num in arr:
    cumsum += num
    # Process cumsum here
```

### Combining with Binary Search

Find first subarray with sum ≥ k (for positive arrays):
```python
def shortest_subarray_sum_k(arr, k):
    """
    Find shortest subarray with sum ≥ k.
    Only works if all elements are positive!

    Time: O(n log n) - binary search for each position
    Space: O(n)
    """
    prefix = [0]
    for num in arr:
        prefix.append(prefix[-1] + num)

    min_length = float('inf')

    for i in range(len(prefix)):
        # Binary search for smallest j where prefix[j] - prefix[i] ≥ k
        target = prefix[i] + k
        # Use bisect_left to find position
        import bisect
        j = bisect.bisect_left(prefix, target, i + 1)
        if j < len(prefix):
            min_length = min(min_length, j - i)

    return min_length if min_length != float('inf') else 0
```

---

*Common interview follow-up*: "What if we need to handle updates too?"
→ Fenwick Tree (O(log n) update + query) or Segment Tree (O(log n) for both, more versatile).
