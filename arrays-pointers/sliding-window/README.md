# Sliding Window Technique

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Sliding Window?

Sliding window is a **technique** where you maintain a window (subarray/substring) that "slides" through the array/string to solve problems efficiently. Instead of recalculating from scratch for each position, you incrementally update by adding new elements and removing old ones.

**Key characteristics**:
- **Reduces time complexity**: Often from O(n²) or O(n·k) to O(n)
- **Two main types**: Fixed-size window and variable-size window
- **Common use cases**: Subarray/substring problems with constraints
- **Space efficiency**: Usually O(1) or O(k) where k is window size or character set

## When to Use Sliding Window

✅ **Use Sliding Window when**:
- Finding max/min/average of subarrays of size k
- Longest/shortest substring with condition
- Finding substring/subarray that satisfies constraints
- Continuous sequence problems
- Problems asking for "contiguous" elements

❌ **Don't use Sliding Window when**:
- Need non-contiguous elements (use dynamic programming)
- Finding all permutations/combinations
- Problem requires sorting or specific order
- Need to track elements across entire array

## Two Main Patterns

### Pattern 1: Fixed Window Size
Window size remains constant throughout traversal.

```
[1, 2, 3, 4, 5, 6]
[---]              Window size = 3, sum = 6
   [---]           Slide right: remove 1, add 4, sum = 9
      [---]        Slide right: remove 2, add 5, sum = 12
         [---]     Slide right: remove 3, add 6, sum = 15
```

**Use cases**:
- Maximum sum of subarray of size k
- Average of subarrays of size k
- First negative in every window of size k

### Pattern 2: Variable Window Size
Window expands and contracts based on constraints.

```
[1, 2, 3, 1, 4, 5]
[1]                Window = {1}, size = 1
[1, 2]             Expand: add 2, size = 2
[1, 2, 3]          Expand: add 3, size = 3
   [2, 3, 1]       Contract: remove 1, add 1, size = 3
   [2, 3, 1, 4]    Expand: add 4, size = 4
```

**Use cases**:
- Longest substring without repeating characters
- Minimum window substring
- Longest substring with at most k distinct characters
- Smallest subarray with sum ≥ target

---

## Pattern 1: Fixed Window Template

### Template: Maximum Sum Subarray of Size K

```python
def max_sum_subarray_k(arr, k):
    """
    Find maximum sum of any contiguous subarray of size k.

    Time: O(n) - single pass through array
    Space: O(1) - only tracking sum

    Key insight:
    - Calculate sum of first k elements
    - For each position, slide window: subtract arr[i-k], add arr[i]
    - Track maximum sum seen
    """
    if len(arr) < k:
        return None

    # Calculate sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide window from position k to end
    for i in range(k, len(arr)):
        # Remove leftmost element of previous window
        # Add rightmost element of new window
        window_sum = window_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, window_sum)

    return max_sum
```

**Visual example**:
```
arr = [2, 1, 5, 1, 3, 2], k = 3

Initial window: [2, 1, 5] → sum = 8
Slide: [1, 5, 1] → sum = 8 - 2 + 1 = 7
Slide: [5, 1, 3] → sum = 7 - 1 + 3 = 9 ✓ max
Slide: [1, 3, 2] → sum = 9 - 5 + 2 = 6

Result: 9
```

### Template: Average of Subarrays of Size K

```python
def avg_of_subarrays_k(arr, k):
    """
    Find average of all contiguous subarrays of size k.

    Time: O(n)
    Space: O(n) for result array
    """
    if len(arr) < k:
        return []

    result = []
    window_sum = sum(arr[:k])
    result.append(window_sum / k)

    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        result.append(window_sum / k)

    return result
```

---

## Pattern 2: Variable Window Template

### Template: Longest Substring Without Repeating Characters

```python
def length_of_longest_substring(s):
    """
    Find length of longest substring without repeating characters.

    Time: O(n) - each character visited at most twice (by right and left)
    Space: O(k) where k is size of character set (at most 256 for ASCII)

    Approach:
    1. Use hash set to track characters in current window
    2. Expand window by moving right pointer
    3. Contract window by moving left pointer when duplicate found
    4. Track maximum window size
    """
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Contract window while duplicate exists
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # Add current character to window
        char_set.add(s[right])

        # Update maximum length
        max_length = max(max_length, right - left + 1)

    return max_length
```

**Visual example**:
```
s = "abcabcbb"

Window = "", chars = {}
  right=0: a → chars = {a}, len = 1 ✓

Window = "a", chars = {a}
  right=1: b → chars = {a,b}, len = 2 ✓

Window = "ab", chars = {a,b}
  right=2: c → chars = {a,b,c}, len = 3 ✓ max

Window = "abc", chars = {a,b,c}
  right=3: a (duplicate!) → contract
    left=0: remove 'a' → chars = {b,c}
    left=1: now can add 'a' → chars = {b,c,a}, len = 3

Window = "bca", chars = {b,c,a}
  right=4: b (duplicate!) → contract
    left=1: remove 'b' → chars = {c,a}
    left=2: now can add 'b' → chars = {c,a,b}, len = 3

Result: 3 (substring "abc")
```

### Template: Minimum Window Substring

```python
def min_window(s, t):
    """
    Find minimum window in s that contains all characters of t.

    Time: O(|s| + |t|)
    Space: O(|t|) for character frequency maps

    Approach:
    1. Create frequency map of target string t
    2. Expand window until all characters found
    3. Contract window while maintaining validity
    4. Track minimum window seen
    """
    from collections import Counter

    if not s or not t:
        return ""

    # Frequency map of characters in t
    t_count = Counter(t)
    required = len(t_count)  # Number of unique characters in t

    # Sliding window
    left = 0
    formed = 0  # Number of unique chars with desired frequency
    window_counts = {}

    # Result: (window length, left, right)
    ans = float('inf'), None, None

    for right in range(len(s)):
        # Add character from right to window
        char = s[right]
        window_counts[char] = window_counts.get(char, 0) + 1

        # Check if frequency matches desired frequency
        if char in t_count and window_counts[char] == t_count[char]:
            formed += 1

        # Contract window while valid
        while left <= right and formed == required:
            char = s[left]

            # Update result if this window is smaller
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)

            # Remove leftmost character
            window_counts[char] -= 1
            if char in t_count and window_counts[char] < t_count[char]:
                formed -= 1

            left += 1

    return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]
```

### Template: Longest Substring with At Most K Distinct Characters

```python
def longest_substring_k_distinct(s, k):
    """
    Find length of longest substring with at most k distinct characters.

    Time: O(n)
    Space: O(k) for character frequency map

    Approach:
    1. Expand window by adding characters
    2. Track character frequencies
    3. Contract window when distinct characters > k
    4. Track maximum length
    """
    from collections import defaultdict

    char_count = defaultdict(int)
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Expand window
        char_count[s[right]] += 1

        # Contract window if too many distinct characters
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1

        # Update maximum length
        max_length = max(max_length, right - left + 1)

    return max_length
```

---

## Common Patterns Summary

| Pattern | Window Type | Use Case | Example Problem |
|---------|-------------|----------|-----------------|
| Fixed Window | Constant size k | Max/min/avg of size k | LC 643: Max Average Subarray |
| Longest Valid | Variable, expand | Longest substring with condition | LC 3: Longest Substring Without Repeating |
| Shortest Valid | Variable, contract | Minimum window satisfying condition | LC 76: Minimum Window Substring |
| Exact Match | Variable | Find subarray with exact sum/product | LC 209: Minimum Size Subarray Sum |
| At Most K | Variable | At most k distinct/different elements | LC 340: Longest Substring K Distinct |

---

## Fixed Window Problems

### Problem: Maximum Average Subarray I (LC 643)
```python
def findMaxAverage(nums, k):
    """
    Find contiguous subarray of size k with maximum average.

    Time: O(n)
    Space: O(1)
    """
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)

    return max_sum / k
```

### Problem: Number of Sub-arrays of Size K and Average >= Threshold (LC 1343)
```python
def numOfSubarrays(arr, k, threshold):
    """
    Count subarrays of size k with average >= threshold.

    Time: O(n)
    Space: O(1)
    """
    target_sum = k * threshold
    window_sum = sum(arr[:k])
    count = 1 if window_sum >= target_sum else 0

    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        if window_sum >= target_sum:
            count += 1

    return count
```

---

## Variable Window Problems

### Problem: Minimum Size Subarray Sum (LC 209)
```python
def minSubArrayLen(target, nums):
    """
    Find minimal length subarray with sum >= target.

    Time: O(n) - each element visited at most twice
    Space: O(1)

    Approach:
    - Expand window until sum >= target
    - Contract window while maintaining sum >= target
    - Track minimum length
    """
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        current_sum += nums[right]

        # Contract window while valid
        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return 0 if min_length == float('inf') else min_length
```

### Problem: Longest Repeating Character Replacement (LC 424)
```python
def characterReplacement(s, k):
    """
    Longest substring with same char after k replacements.

    Time: O(n)
    Space: O(26) = O(1) for character counts

    Key insight:
    - Window is valid if: window_size - max_freq <= k
    - max_freq is count of most frequent character in window
    """
    from collections import defaultdict

    char_count = defaultdict(int)
    left = 0
    max_freq = 0  # Most frequent character in current window
    max_length = 0

    for right in range(len(s)):
        char_count[s[right]] += 1
        max_freq = max(max_freq, char_count[s[right]])

        # If window invalid (need > k replacements), contract
        window_size = right - left + 1
        if window_size - max_freq > k:
            char_count[s[left]] -= 1
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length
```

---

## LeetCode Problems by Difficulty

### Easy
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 643 | Maximum Average Subarray I | Fixed Window | Classic fixed window intro |
| 1004 | Max Consecutive Ones III | Variable Window | At most k zeros to flip |
| 1100 | Find K-Length Substrings With No Repeated Characters | Fixed Window | Use hash set |

### Medium
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 3 | Longest Substring Without Repeating Characters | Variable Window | Most common interview problem |
| 159 | Longest Substring with At Most Two Distinct Characters | Variable Window | Premium, but very common |
| 209 | Minimum Size Subarray Sum | Variable Window | Shrinking window |
| 340 | Longest Substring with At Most K Distinct Characters | Variable Window | Premium |
| 424 | Longest Repeating Character Replacement | Variable Window | Tricky max_freq optimization |
| 438 | Find All Anagrams in a String | Fixed Window | Frequency map comparison |
| 567 | Permutation in String | Fixed Window | Similar to anagrams |
| 713 | Subarray Product Less Than K | Variable Window | Product constraint |
| 904 | Fruit Into Baskets | Variable Window | At most 2 distinct |
| 930 | Binary Subarrays With Sum | Variable Window | Prefix sum alternative |
| 992 | Subarrays with K Different Integers | Variable Window | Hard variation |
| 1052 | Grumpy Bookstore Owner | Fixed Window | Maximize satisfied customers |
| 1208 | Get Equal Substrings Within Budget | Variable Window | Cost constraint |
| 1423 | Maximum Points You Can Obtain from Cards | Fixed Window | Reverse thinking: min middle |
| 1438 | Longest Continuous Subarray With Absolute Diff <= Limit | Variable Window | Use deque for min/max |

### Hard
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 76 | Minimum Window Substring | Variable Window | Classic hard problem |
| 239 | Sliding Window Maximum | Fixed Window | Use monotonic deque |
| 480 | Sliding Window Median | Fixed Window | Use two heaps |
| 995 | Minimum Number of K Consecutive Bit Flips | Fixed Window | Complex state tracking |

---

## Time & Space Complexity

**Fixed Window**:
- Time: O(n) - one pass through array
- Space: O(1) - only tracking window sum/state

**Variable Window**:
- Time: O(n) - each element visited at most twice (right and left pointers)
- Space: O(k) where k is window content size (character set, distinct elements)

**Why O(n) for variable window?**
```
Even though we have nested loops:
  for right in range(n):
      while condition:
          left += 1

Each element is:
- Added once (by right pointer)
- Removed at most once (by left pointer)
Total operations: 2n = O(n)
```

---

## Common Mistakes

1. **Forgetting to update window state when contracting**:
```python
# ❌ Wrong: forgot to remove from set
while len(char_set) > k:
    left += 1  # BUG: didn't remove s[left-1] from set

# ✓ Correct: remove before moving left
while len(char_set) > k:
    char_set.remove(s[left])
    left += 1
```

2. **Off-by-one errors in fixed window**:
```python
# ❌ Wrong: accessing out of bounds
for i in range(len(arr)):
    window_sum = window_sum - arr[i - k] + arr[i]  # BUG: i-k < 0 initially

# ✓ Correct: start from index k
window_sum = sum(arr[:k])
for i in range(k, len(arr)):
    window_sum = window_sum - arr[i - k] + arr[i]
```

3. **Not handling edge cases**:
```python
# ❌ Wrong: crashes on empty array or k > len(arr)
window_sum = sum(arr[:k])  # BUG: what if len(arr) < k?

# ✓ Correct: check first
if len(arr) < k:
    return None
window_sum = sum(arr[:k])
```

4. **Incorrect window size calculation**:
```python
# ❌ Wrong: forgot +1
window_size = right - left  # BUG: size is actually right - left + 1

# ✓ Correct
window_size = right - left + 1
```

5. **Not tracking maximum inside valid window**:
```python
# ❌ Wrong: updates max_length even when window invalid
max_length = max(max_length, right - left + 1)
while not valid:
    left += 1

# ✓ Correct: update only when valid
while not valid:
    left += 1
max_length = max(max_length, right - left + 1)
```

---

## Interview Tips

**When asked about reducing time complexity**:
> "If we need to find contiguous subarrays/substrings with a condition, sliding window can reduce O(n²) or O(n·k) to O(n)."

**How to identify sliding window problem**:
1. Keywords: "contiguous", "subarray", "substring"
2. Asking for: max/min length, count, or find all
3. With constraints: sum, distinct characters, frequency

**Template to follow**:
1. Identify if fixed or variable window
2. Define what makes window valid/invalid
3. Expand window (always move right)
4. Contract window (move left when needed)
5. Update result at appropriate time

**Pro tips**:
- Use hash map/set for character/element tracking
- For fixed window, pre-calculate first window
- For variable window, while loop inside for loop is O(n) total
- Draw the window movement on paper during interview
- Test with: empty input, k=1, k=n, all same elements

---

## Why Sliding Window Works

**Efficiency principle**:
```
Brute force: For each position, recalculate entire window
  for i in range(n):
      sum = 0
      for j in range(i, i+k):  # Recalculate k elements
          sum += arr[j]
  Time: O(n·k)

Sliding window: Incrementally update
  sum = sum(arr[:k])
  for i in range(k, n):
      sum = sum - arr[i-k] + arr[i]  # Only 2 operations!
  Time: O(n)
```

**Key insight**:
- Windows overlap significantly
- Reuse computation from previous window
- Only update the difference (remove left, add right)

---

## Sliding Window vs Two Pointers

**Similarities**:
- Both use two pointers/indices
- Both achieve O(n) time complexity
- Both work on contiguous elements

**Differences**:
| Sliding Window | Two Pointers |
|----------------|--------------|
| Maintains window (subarray) | Pointers can be independent |
| Usually left ≤ right always | Can converge from both ends |
| Window slides continuously | Pointers move based on logic |
| For subarray/substring problems | For pair/comparison problems |

**Example**:
- Two Sum (sorted array) → Two Pointers (converge from ends)
- Longest Substring → Sliding Window (maintain valid substring)

---

## Template Checklist

Before solving a sliding window problem, ask:

1. ✓ Is this about contiguous elements?
2. ✓ Fixed window size or variable?
3. ✓ What makes the window valid/invalid?
4. ✓ When to expand window? (usually always with right pointer)
5. ✓ When to contract window? (when constraint violated)
6. ✓ What to track? (sum, frequency map, set, etc.)
7. ✓ When to update result? (after valid window or after contraction?)

---

## Related Techniques

**Sliding Window relates to**:
- **Two Pointers**: Sliding window is a special case with contiguous elements
- **Prefix Sum**: Can combine for range sum queries
- **Monotonic Queue/Deque**: For sliding window maximum/minimum
- **Hash Map**: Track frequency/state in variable windows

**Common combinations**:
- Sliding window + hash map → character/element frequency problems
- Sliding window + deque → maintain min/max in window
- Sliding window + prefix sum → optimize window sum calculation

---

*Common interview follow-up*: "Can you solve this without extra space?"
→ Depends on problem. Fixed window usually O(1), variable window may need O(k) for tracking.
