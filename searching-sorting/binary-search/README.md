# Binary Search

**Difficulty**: Easy to Hard (depending on variant)
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Binary Search?

Binary search is an efficient algorithm for finding a target value in a **sorted** array by repeatedly dividing the search interval in half.

**Key requirements**:
- Array must be **sorted** (or rotated sorted)
- Random access to elements (arrays, not linked lists)

**Why so powerful?**
- Reduces search space by half each iteration
- O(log n) time complexity vs O(n) linear search

## When to Use Binary Search

✅ **Use Binary Search when**:
- Array is sorted (or can be sorted)
- Need to find a target value
- Need to find insertion position
- Need to find first/last occurrence
- Searching in a rotated sorted array
- Finding min/max in a condition-based search space
- Optimization problems (minimize/maximize something)

❌ **Don't use Binary Search when**:
- Array is unsorted and can't be sorted
- Need to find all occurrences (still helpful, but need extra work)
- Data structure doesn't support random access

## Time & Space Complexity

- **Time**: O(log n) where n = array length
- **Space**: O(1) iterative, O(log n) recursive (call stack)

## Binary Search Template (Basic)

```python
def binary_search(arr, target):
    """
    Classic binary search to find target in sorted array.

    Returns: index of target, or -1 if not found
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Search right half
        else:
            right = mid - 1  # Search left half

    return -1  # Not found
```

**Key points**:
- `mid = left + (right - left) // 2` avoids overflow
- `left <= right` includes single element case
- Return -1 if not found
- `left` moves to `mid + 1`, `right` moves to `mid - 1`

## Binary Search Variants

### 1. Find First Occurrence (Leftmost)

```python
def binary_search_first(arr, target):
    """Find first (leftmost) occurrence of target."""
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result
```

### 2. Find Last Occurrence (Rightmost)

```python
def binary_search_last(arr, target):
    """Find last (rightmost) occurrence of target."""
    left, right = 0, len(arr) - 1
    result = -1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            result = mid
            left = mid + 1  # Continue searching right
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result
```

### 3. Find Insertion Position (Lower Bound)

```python
def binary_search_insert_position(arr, target):
    """
    Find position to insert target to maintain sorted order.
    Returns leftmost position where target can be inserted.
    """
    left, right = 0, len(arr)

    while left < right:
        mid = left + (right - left) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid  # Don't exclude mid

    return left
```

### 4. Search in Rotated Sorted Array

```python
def search_rotated(arr, target):
    """Search in rotated sorted array."""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid

        # Determine which half is sorted
        if arr[left] <= arr[mid]:  # Left half is sorted
            if arr[left] <= target < arr[mid]:
                right = mid - 1  # Target in left half
            else:
                left = mid + 1
        else:  # Right half is sorted
            if arr[mid] < target <= arr[right]:
                left = mid + 1  # Target in right half
            else:
                right = mid - 1

    return -1
```

## Binary Search on Answer Space

Sometimes we binary search on the **answer** itself, not array indices!

```python
def binary_search_answer(low, high, is_valid):
    """
    Binary search on answer space.
    Find minimum value where is_valid(value) is True.
    """
    result = -1

    while low <= high:
        mid = low + (high - low) // 2

        if is_valid(mid):
            result = mid
            high = mid - 1  # Try smaller value
        else:
            low = mid + 1

    return result
```

**Examples**:
- Minimum capacity to ship packages within D days
- Koko eating bananas (minimum eating speed)
- Split array largest sum

## LeetCode 75 Problems

| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 704 | Binary Search | Easy | Basic template |
| 35 | Search Insert Position | Easy | Insertion point |
| 34 | Find First and Last Position | Medium | First + Last occurrence |
| 33 | Search in Rotated Sorted Array | Medium | Rotated array |
| 153 | Find Minimum in Rotated Sorted Array | Medium | Rotated array |
| 875 | Koko Eating Bananas | Medium | Binary search on answer |
| 410 | Split Array Largest Sum | Hard | Binary search on answer |

## Common Patterns

### Pattern 1: Exact Match
```python
# Classic: find target in sorted array
if arr[mid] == target:
    return mid
```

### Pattern 2: Boundary Search (First/Last)
```python
# Find first: continue left after finding
if arr[mid] == target:
    result = mid
    right = mid - 1  # Keep searching left

# Find last: continue right after finding
if arr[mid] == target:
    result = mid
    left = mid + 1  # Keep searching right
```

### Pattern 3: Insertion Position
```python
# Find where to insert target
while left < right:  # Note: < not <=
    mid = left + (right - left) // 2
    if arr[mid] < target:
        left = mid + 1
    else:
        right = mid  # Don't exclude mid
```

### Pattern 4: Minimize/Maximize with Condition
```python
# Find minimum value that satisfies condition
while left < right:
    mid = left + (right - left) // 2
    if condition(mid):
        right = mid  # Try smaller
    else:
        left = mid + 1
```

## Key Differences: Templates

| Aspect | Standard | First/Last | Insertion | Answer Space |
|--------|----------|------------|-----------|--------------|
| Loop condition | `left <= right` | `left <= right` | `left < right` | `left <= high` |
| Mid calculation | Same | Same | Same | Same |
| Update after match | Return | Store + continue | N/A | Store + continue |
| Right update | `mid - 1` | Varies | `mid` | Varies |

## Interview Tips

**If asked**: "Why use binary search over linear search?"
> "Binary search is O(log n) vs O(n) linear search. For 1 million elements, binary search needs ~20 comparisons vs 1 million. But only works on sorted data."

**Common mistakes**:
1. Using `(left + right) / 2` → can overflow! Use `left + (right - left) // 2`
2. Wrong loop condition (`<` vs `<=`)
3. Not handling duplicates correctly (first/last occurrence)
4. Off-by-one errors when updating `left` and `right`
5. Forgetting array must be sorted

**Pro tips**:
- Draw out array indices on paper
- Test with arrays of length 0, 1, 2, 3
- Test when target is first, last, middle, or not present
- For rotated arrays, identify which half is sorted first
- For answer space problems, define `is_valid()` function clearly

## Complexity Analysis

**Why O(log n)?**
- Each iteration cuts search space in half
- After k iterations, search space = n / 2^k
- When search space = 1: n / 2^k = 1 → k = log₂(n)
- Example: 1024 elements → 10 iterations max

**Space breakdown**:
- Iterative: O(1) - only use a few variables
- Recursive: O(log n) - call stack depth

**When is binary search NOT worth it?**
- Small arrays (n < 10): linear search is fine
- Unsorted data where sorting cost > search benefit
- Need all occurrences (but still helpful as starting point)

## Edge Cases to Test

1. **Empty array**: `[]`
2. **Single element**: `[5]`
3. **Two elements**: `[3, 7]`
4. **Target at boundaries**: first or last element
5. **Target not in array**: smaller than all, larger than all, or in middle
6. **All duplicates**: `[5, 5, 5, 5, 5]`
7. **Rotated array**: `[4, 5, 6, 7, 0, 1, 2]`

## Binary Search Decision Tree

```
Is the array sorted?
├─ Yes → Can use binary search
│   ├─ Find exact value? → Standard template
│   ├─ Find first/last? → Boundary search
│   ├─ Find insertion point? → Insertion template
│   └─ Rotated? → Rotated array template
│
└─ No → Is the search space numeric?
    ├─ Yes → Binary search on answer space
    │   └─ Define is_valid() function
    └─ No → Use linear search or other approach
```

---

*Common follow-up*: "What if the array can change (insertions/deletions)?"
→ Consider using a balanced BST (TreeSet/TreeMap) for O(log n) operations
