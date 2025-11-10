# Two Pointers Technique

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Two Pointers?

Two pointers is a **technique** (not an algorithm) where you use two indices to traverse an array or linked list, either from opposite ends toward each other, or both moving in the same direction at different speeds.

**Key characteristics**:
- **Reduces time complexity**: Often from O(n²) to O(n)
- **In-place operations**: Usually O(1) extra space
- **Simple and elegant**: Easy to implement and understand
- **Versatile**: Works on arrays, strings, and linked lists

## When to Use Two Pointers

✅ **Use Two Pointers when**:
- Finding pairs or triplets that satisfy a condition
- Removing duplicates from sorted array
- Reversing an array or string
- Checking if array is a palindrome
- Partitioning array based on condition
- Finding subsequence or subarray

❌ **Don't use Two Pointers when**:
- Array is unsorted and can't be sorted
- Need to find all possible combinations (use backtracking)
- Need random access to middle elements
- Problem requires complex state tracking

## Three Main Patterns

### Pattern 1: Opposite Direction (Converging)
Pointers start at both ends and move toward each other.

```
[1, 2, 3, 4, 5, 6]
 ↑              ↑
left          right
```

**Use cases**:
- Finding pairs with target sum (in sorted array)
- Checking palindromes
- Reversing arrays
- Container with most water
- 3Sum, 4Sum problems

### Pattern 2: Same Direction (Fast & Slow)
Both pointers move in same direction at different speeds.

```
[1, 2, 3, 4, 5, 6]
 ↑  ↑
slow fast
```

**Use cases**:
- Removing duplicates
- Moving zeros to end
- Detecting cycles in linked lists
- Finding middle of linked list
- Partitioning arrays

### Pattern 3: Sliding Window (Fixed/Variable)
Two pointers define a window that slides through array.

```
[1, 2, 3, 4, 5, 6]
    [----]
   left right
```

**Use cases**:
- Maximum sum subarray of size k
- Longest substring without repeating characters
- Minimum window substring
- Find all anagrams

## Pattern 1: Opposite Direction

### Template: Two Sum (Sorted Array)

```python
def two_sum_sorted(arr, target):
    """
    Find pair that sums to target in sorted array.

    Time: O(n) - one pass through array
    Space: O(1) - only two pointers

    Key insight:
    - If sum < target, need bigger number → move left pointer right
    - If sum > target, need smaller number → move right pointer left
    """
    left, right = 0, len(arr) - 1

    while left < right:
        current_sum = arr[left] + arr[right]

        if current_sum == target:
            return [left, right]  # Found pair
        elif current_sum < target:
            left += 1  # Need larger sum
        else:
            right -= 1  # Need smaller sum

    return None  # No pair found
```

**Key points**:
- Array must be sorted
- Move pointers based on comparison with target
- Stop when pointers meet

### Template: Is Palindrome

```python
def is_palindrome(s):
    """
    Check if string is palindrome.

    Time: O(n) - single pass
    Space: O(1) - only two pointers
    """
    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True
```

**Variant: Skip non-alphanumeric**:
```python
def is_palindrome_clean(s):
    """Handle 'A man, a plan, a canal: Panama'"""
    left, right = 0, len(s) - 1

    while left < right:
        # Skip non-alphanumeric from left
        while left < right and not s[left].isalnum():
            left += 1

        # Skip non-alphanumeric from right
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True
```

### Template: Reverse Array

```python
def reverse_array(arr):
    """
    Reverse array in-place.

    Time: O(n) - swap each pair once
    Space: O(1) - in-place
    """
    left, right = 0, len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr
```

---

## Pattern 2: Same Direction (Fast & Slow)

### Template: Remove Duplicates

```python
def remove_duplicates(nums):
    """
    Remove duplicates from sorted array in-place.

    Time: O(n) - one pass
    Space: O(1) - in-place

    Returns: length of array with unique elements

    Key insight:
    - Slow pointer: position to place next unique element
    - Fast pointer: scans through array
    - Only move slow when we find new unique element
    """
    if not nums:
        return 0

    slow = 0  # Position for next unique element

    for fast in range(1, len(nums)):
        # Found new unique element
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1  # Length of unique elements
```

**Visual example**:
```
Input:  [1, 1, 2, 2, 3, 4, 4, 5]
         s  f
        [1, 1, 2, 2, 3, 4, 4, 5]  nums[f]=1 == nums[s]=1, skip
         s     f
        [1, 1, 2, 2, 3, 4, 4, 5]  nums[f]=2 != nums[s]=1, move s
            s  f
        [1, 2, 2, 2, 3, 4, 4, 5]  nums[1]=2
            s     f
        [1, 2, 2, 2, 3, 4, 4, 5]  nums[f]=2 == nums[s]=2, skip
            s        f
        [1, 2, 3, 2, 3, 4, 4, 5]  nums[f]=3 != nums[s]=2, move s
               s     f
Result: [1, 2, 3, 4, 5, ?, ?, ?]
               s (slow+1 = 5 unique elements)
```

### Template: Move Zeros to End

```python
def move_zeros(nums):
    """
    Move all zeros to end, maintain relative order.

    Time: O(n)
    Space: O(1)

    Key insight:
    - Slow: position to place next non-zero
    - Fast: scans for non-zero elements
    """
    slow = 0

    for fast in range(len(nums)):
        if nums[fast] != 0:
            # Swap non-zero to slow position
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

    return nums
```

### Template: Partition Array

```python
def partition(nums, pivot):
    """
    Partition array: elements < pivot on left, >= pivot on right.

    Time: O(n)
    Space: O(1)

    Similar to Dutch National Flag problem.
    """
    left = 0  # Position for next element < pivot

    for right in range(len(nums)):
        if nums[right] < pivot:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return left  # Index where >= pivot starts
```

---

## Pattern 3: Sliding Window

### Fixed Window Template

```python
def max_sum_subarray_k(arr, k):
    """
    Find maximum sum of subarray of size k.

    Time: O(n)
    Space: O(1)

    Key insight:
    - Maintain window of size k
    - Slide by adding new element and removing old element
    """
    if len(arr) < k:
        return None

    # Calculate sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum

    # Slide window
    for right in range(k, len(arr)):
        # Add new element, remove left element
        window_sum += arr[right] - arr[right - k]
        max_sum = max(max_sum, window_sum)

    return max_sum
```

### Variable Window Template

```python
def longest_substring_k_distinct(s, k):
    """
    Longest substring with at most k distinct characters.

    Time: O(n)
    Space: O(k) for character count

    Key insight:
    - Expand window by moving right
    - Contract window when constraint violated
    """
    from collections import defaultdict

    char_count = defaultdict(int)
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Expand window
        char_count[s[right]] += 1

        # Contract window if too many distinct chars
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1

        # Update max length
        max_length = max(max_length, right - left + 1)

    return max_length
```

---

## Advanced Pattern: 3Sum and 4Sum

### 3Sum Template

```python
def three_sum(nums):
    """
    Find all unique triplets that sum to zero.

    Time: O(n²) - O(n) for outer loop × O(n) for two pointers
    Space: O(1) excluding output

    Approach:
    1. Sort array O(n log n)
    2. Fix first element, use two pointers for remaining two
    3. Skip duplicates to avoid repeated triplets
    """
    nums.sort()
    result = []

    for i in range(len(nums) - 2):
        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # Two pointers for remaining elements
        left, right = i + 1, len(nums) - 1
        target = -nums[i]

        while left < right:
            current_sum = nums[left] + nums[right]

            if current_sum == target:
                result.append([nums[i], nums[left], nums[right]])

                # Skip duplicates
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1

                left += 1
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1

    return result
```

**Key points for 3Sum**:
1. Sort array first
2. Fix one element, find two sum for remaining
3. Skip duplicates at all levels
4. Time: O(n²) not O(n³)!

---

## Common Patterns Summary

| Pattern | Pointers | Use Case | Time | Space |
|---------|----------|----------|------|-------|
| Opposite Direction | Start at ends | Pair sum, palindrome | O(n) | O(1) |
| Same Direction | Both start at beginning | Remove duplicates, partition | O(n) | O(1) |
| Fast & Slow | Different speeds | Cycle detection, middle | O(n) | O(1) |
| Sliding Window | Define window | Subarray/substring | O(n) | O(1) or O(k) |
| 3Sum/4Sum | One fixed + two pointers | k-sum problems | O(n^(k-1)) | O(1) |

---

## LeetCode Problems by Pattern

### Opposite Direction
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 167 | Two Sum II | Easy | Classic sorted array pair |
| 15 | 3Sum | Medium | Most common interview problem |
| 16 | 3Sum Closest | Medium | Variant of 3Sum |
| 18 | 4Sum | Medium | Extend 3Sum pattern |
| 11 | Container With Most Water | Medium | Area maximization |
| 42 | Trapping Rain Water | Hard | Complex water volume |
| 125 | Valid Palindrome | Easy | Skip non-alphanumeric |

### Same Direction (Fast & Slow)
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 26 | Remove Duplicates from Sorted Array | Easy | In-place removal |
| 27 | Remove Element | Easy | Remove specific value |
| 283 | Move Zeros | Easy | Maintain order |
| 80 | Remove Duplicates II | Medium | Allow k duplicates |
| 75 | Sort Colors | Medium | Dutch National Flag |
| 86 | Partition List | Medium | Linked list partition |

### Sliding Window
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 209 | Minimum Size Subarray Sum | Medium | Variable window |
| 3 | Longest Substring Without Repeating | Medium | Very common |
| 76 | Minimum Window Substring | Hard | Classic hard problem |
| 438 | Find All Anagrams | Medium | Fixed character count |
| 567 | Permutation in String | Medium | Anagram variant |

---

## Time & Space Complexity

**General Patterns**:
- Opposite direction: O(n) time, O(1) space
- Same direction: O(n) time, O(1) space
- Sliding window: O(n) time, O(1) to O(k) space
- 3Sum: O(n²) time, O(1) space
- 4Sum: O(n³) time, O(1) space

**Why O(n) for two pointers?**
- Each pointer moves at most n times
- Total operations: at most 2n = O(n)
- Even though we have a loop inside a loop, pointers never backtrack

**Why better than brute force?**
```
Brute force pair search: O(n²) - check all pairs
Two pointers pair search: O(n) - smart elimination
```

---

## Common Mistakes

1. **Forgetting to skip duplicates in 3Sum**:
```python
# ❌ Wrong: will have duplicate triplets
if current_sum == target:
    result.append([nums[i], nums[left], nums[right]])
    left += 1
    right -= 1

# ✓ Correct: skip duplicates
if current_sum == target:
    result.append([nums[i], nums[left], nums[right]])
    while left < right and nums[left] == nums[left + 1]:
        left += 1
    while left < right and nums[right] == nums[right - 1]:
        right -= 1
    left += 1
    right -= 1
```

2. **Not handling empty arrays**:
```python
# ❌ Wrong: will crash on empty array
slow = 0
for fast in range(1, len(nums)):  # range(1, 0) is empty

# ✓ Correct: check first
if not nums:
    return 0
```

3. **Off-by-one errors**:
```python
# ❌ Wrong: misses last element
while left < right - 1:  # Stops too early

# ✓ Correct
while left < right:
```

4. **Modifying array during iteration**:
```python
# ❌ Wrong: don't modify right pointer's target
for fast in range(len(nums)):
    if condition:
        nums.pop(fast)  # Changes array size!

# ✓ Correct: use slow/fast to overwrite in-place
```

---

## Interview Tips

**When asked about reducing time complexity**:
> "If the array is sorted or can be sorted, two pointers can often reduce O(n²) brute force to O(n)."

**When to sort first**:
- If problem allows sorting (doesn't require preserving order)
- For pair/triplet sum problems
- Cost of sorting O(n log n) is acceptable

**How to choose pattern**:
1. Need pairs/triplets with condition? → Opposite direction (if sorted)
2. Need to remove/partition in-place? → Same direction (fast/slow)
3. Need subarray/substring? → Sliding window
4. Need k-sum? → Fix k-2 elements + two pointers

**Pro tips**:
- Draw the array and pointer movements
- Consider what pointer movement means (why left++? why right--?)
- Think about invariants (what's true before/after pointer moves?)
- Test with edge cases: empty, single element, all same

---

## Why Two Pointers Works

**Elimination principle**:
```
For sorted array [1, 2, 3, 4, 5, 6], target = 7:
left=0 (1), right=5 (6): sum=7 ✓ found!

If sum < target (e.g., sum=5):
  Moving right-- makes sum even smaller → useless
  Must move left++ to increase sum

If sum > target (e.g., sum=9):
  Moving left++ makes sum even larger → useless
  Must move right-- to decrease sum
```

**Each pointer movement eliminates possibilities**:
- Move left++: eliminates all pairs with current right
- Move right--: eliminates all pairs with current left
- That's why O(n) not O(n²)!

---

## Template Checklist

Before starting a two pointers problem, ask:

1. ✓ Can the array be sorted? (Or is it already sorted?)
2. ✓ What direction should pointers move?
3. ✓ What condition determines pointer movement?
4. ✓ What's the loop termination condition?
5. ✓ Do I need to skip duplicates?
6. ✓ Am I modifying in-place or creating new array?

---

## Related Techniques

**Two Pointers relates to**:
- **Sliding Window**: Special case of two pointers (window = [left, right])
- **Binary Search**: One pointer, but same idea of eliminating half
- **Fast & Slow (Floyd's)**: Cycle detection in linked lists
- **Dutch National Flag**: Three-way partitioning

**Difference from sliding window**:
- Two pointers: pointers can move independently
- Sliding window: maintain window invariant (size or content)

---

*Common interview follow-up*: "Can you solve this without sorting?"
→ May need hash map (O(n) space) or different algorithm. Sorting trades time for space.
