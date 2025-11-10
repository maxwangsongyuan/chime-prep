# Quick Sort

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Quick Sort?

Quick sort is a **divide-and-conquer** sorting algorithm that picks a pivot element, partitions the array around the pivot (smaller elements to left, larger to right), then recursively sorts the partitions.

**Key characteristics**:
- **In-place sort**: O(log n) space (recursion stack only)
- **Unstable sort**: doesn't preserve relative order of equal elements
- **Average O(n log n)**, worst O(n²) time complexity
- **Fast in practice**: excellent cache locality, low constant factors
- **Randomization helps**: random pivot selection avoids worst case

## When to Use Quick Sort

✅ **Use Quick Sort when**:
- Need fast average-case performance (fastest sorting algorithm in practice)
- Memory is limited (in-place, O(log n) stack space)
- Want to implement yourself (simpler than merge sort)
- Finding kth smallest/largest element (Quick Select)
- Don't need stability (relative order preservation)
- Working with arrays (random access needed)

❌ **Don't use Quick Sort when**:
- Need guaranteed O(n log n) (worst case can be O(n²))
- Stability is required (use merge sort)
- Working with linked lists (use merge sort)
- Can't tolerate worst case (use heap sort or merge sort)
- Data has many duplicates (unless using 3-way partitioning)

## Time & Space Complexity

- **Time**:
  - Best: O(n log n) - balanced partitions
  - Average: O(n log n) - random pivots
  - Worst: O(n²) - already sorted with poor pivot choice
- **Space**: O(log n) - recursion stack for balanced partitions
  - Worst case stack: O(n) - completely unbalanced

**Why O(n log n) average?**
- Partition: O(n) - scan entire array once
- Recursion depth: O(log n) average - balanced partitions
- Total: O(n) × O(log n) = O(n log n)

**Why O(n²) worst case?**
- Partition: O(n) per level
- Recursion depth: O(n) - completely unbalanced (e.g., always picking min/max)
- Total: O(n) × O(n) = O(n²)

## Quick Sort Template (Lomuto Partition)

```python
def quick_sort(arr, low=0, high=None):
    """
    Quick sort using Lomuto partition scheme.

    Time: O(n log n) average, O(n²) worst
    Space: O(log n) recursion stack

    Returns: None (sorts in-place)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # Partition array and get pivot index
        pivot_idx = partition(arr, low, high)

        # Recursively sort left and right partitions
        quick_sort(arr, low, pivot_idx - 1)
        quick_sort(arr, pivot_idx + 1, high)


def partition(arr, low, high):
    """
    Lomuto partition: pivot is arr[high].

    Time: O(n) where n = high - low + 1
    Space: O(1)

    Returns: final position of pivot
    """
    pivot = arr[high]  # Choose last element as pivot
    i = low - 1  # Index of smaller element

    # Move elements smaller than pivot to left
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1
```

**Key points**:
- Lomuto partition: simple, pivot is last element
- `i` tracks boundary between smaller and larger elements
- Use `<=` to handle duplicates correctly
- Swap pivot to its final position

---

## Hoare Partition Scheme (More Efficient)

```python
def quick_sort_hoare(arr, low=0, high=None):
    """
    Quick sort using Hoare partition (more efficient).

    Time: O(n log n) average
    Space: O(log n)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_idx = partition_hoare(arr, low, high)
        quick_sort_hoare(arr, low, pivot_idx)  # Note: includes pivot_idx
        quick_sort_hoare(arr, pivot_idx + 1, high)


def partition_hoare(arr, low, high):
    """
    Hoare partition: pivot is arr[low].
    More efficient - fewer swaps than Lomuto.

    Returns: partition index (not final pivot position)
    """
    pivot = arr[low]  # Choose first element as pivot
    i = low - 1
    j = high + 1

    while True:
        # Move i right until element >= pivot
        i += 1
        while arr[i] < pivot:
            i += 1

        # Move j left until element <= pivot
        j -= 1
        while arr[j] > pivot:
            j -= 1

        # If pointers crossed, return partition point
        if i >= j:
            return j

        # Swap elements at i and j
        arr[i], arr[j] = arr[j], arr[i]
```

**Hoare vs Lomuto**:
- Hoare: 3x fewer swaps on average, more efficient
- Hoare: more complex logic, easier to get wrong
- Lomuto: simpler to understand, easier to implement
- Interview: Lomuto is safer unless asked for optimization

---

## Randomized Quick Sort (Avoid Worst Case)

```python
import random

def quick_sort_randomized(arr, low=0, high=None):
    """
    Randomized quick sort - avoids O(n²) worst case.

    Time: O(n log n) expected (high probability)
    Space: O(log n)
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_idx = partition_randomized(arr, low, high)
        quick_sort_randomized(arr, low, pivot_idx - 1)
        quick_sort_randomized(arr, pivot_idx + 1, high)


def partition_randomized(arr, low, high):
    """
    Partition with random pivot selection.
    """
    # Pick random pivot and swap with last element
    random_idx = random.randint(low, high)
    arr[random_idx], arr[high] = arr[high], arr[random_idx]

    # Use standard Lomuto partition
    return partition(arr, low, high)
```

**Why randomization?**
- Eliminates worst-case patterns (sorted, reverse sorted)
- Expected O(n log n) with high probability
- Standard in production implementations (Python's `sort()` uses Timsort, but C's `qsort` uses randomized quick sort)

---

## Quick Select (Find Kth Element)

```python
def quick_select(arr, k, low=0, high=None):
    """
    Find kth smallest element (0-indexed) using Quick Select.

    Time: O(n) average, O(n²) worst
    Space: O(1) for iterative version

    Returns: kth smallest element
    """
    if high is None:
        high = len(arr) - 1

    if low == high:
        return arr[low]

    # Partition array
    pivot_idx = partition(arr, low, high)

    # Determine which partition k is in
    if k == pivot_idx:
        return arr[k]
    elif k < pivot_idx:
        return quick_select(arr, k, low, pivot_idx - 1)
    else:
        return quick_select(arr, k, pivot_idx + 1, high)
```

**Quick Select insights**:
- Average O(n): only recurse on one partition
- Common interview pattern: "Find kth largest/smallest"
- Can also use min heap (O(n log k)) but less efficient
- Modifies array in-place (use copy if needed)

---

## 3-Way Partitioning (Handle Duplicates)

```python
def quick_sort_3way(arr, low=0, high=None):
    """
    3-way quick sort for arrays with many duplicates.
    Partitions into: < pivot, == pivot, > pivot

    Time: O(n log n) average, better with duplicates
    """
    if high is None:
        high = len(arr) - 1

    if low >= high:
        return

    # 3-way partition
    lt, gt = partition_3way(arr, low, high)

    # Sort elements < pivot and > pivot
    quick_sort_3way(arr, low, lt - 1)
    quick_sort_3way(arr, gt + 1, high)


def partition_3way(arr, low, high):
    """
    3-way partition (Dutch National Flag).

    Returns: (lt, gt) where:
        arr[low:lt] < pivot
        arr[lt:gt+1] == pivot
        arr[gt+1:high+1] > pivot
    """
    pivot = arr[low]
    lt = low       # arr[low:lt] < pivot
    i = low + 1    # current element to process
    gt = high      # arr[gt+1:high+1] > pivot

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:  # arr[i] == pivot
            i += 1

    return lt, gt
```

---

## Common Patterns

### Pattern 1: Kth Largest Element

```python
def find_kth_largest(arr, k):
    """
    Find kth largest element (1-indexed).

    Example: arr = [3,2,1,5,6,4], k = 2 → 5
    """
    # Convert to 0-indexed kth smallest
    return quick_select(arr, len(arr) - k)
```

### Pattern 2: Top K Elements

```python
def top_k_elements(arr, k):
    """
    Find top k largest elements (not necessarily sorted).

    Time: O(n) average using Quick Select
    """
    # Partition to find kth largest
    pivot_idx = len(arr) - k
    quick_select(arr, pivot_idx)

    # Return elements after pivot
    return arr[pivot_idx:]
```

### Pattern 3: Sort Colors (3-Way Partition)

```python
def sort_colors(arr):
    """
    Sort array of 0s, 1s, 2s in-place.
    Dutch National Flag problem.

    Time: O(n) - single pass
    """
    low, mid, high = 0, 0, len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:  # arr[mid] == 2
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
```

---

## LeetCode Problems

| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 215 | Kth Largest Element in an Array | Medium | Quick Select |
| 75 | Sort Colors | Medium | 3-way partition |
| 912 | Sort an Array | Medium | Basic quick sort |
| 347 | Top K Frequent Elements | Medium | Quick Select variant |
| 973 | K Closest Points to Origin | Medium | Quick Select |
| 324 | Wiggle Sort II | Medium | Quick Select + arrangement |

---

## Key Differences: Quick Sort vs Merge Sort

| Aspect | Quick Sort | Merge Sort |
|--------|------------|------------|
| Time (worst) | O(n²) | O(n log n) |
| Time (average) | O(n log n) | O(n log n) |
| Space | O(log n) | O(n) |
| Stability | Unstable | Stable |
| In-place | Yes | No |
| Partition | Before recursion | After recursion (merge) |
| Best for | Arrays | Linked lists |
| Practical speed | Faster | Slower |

**When to choose**:
- **Quick sort**: Need speed, have memory constraints, arrays
- **Merge sort**: Need guaranteed O(n log n), stability, linked lists

---

## Pivot Selection Strategies

| Strategy | Pros | Cons |
|----------|------|------|
| **First element** | Simple | O(n²) on sorted data |
| **Last element** | Simple | O(n²) on sorted data |
| **Random element** | Avoids worst case | Small overhead |
| **Median-of-three** | Good balance | Slightly complex |
| **Median-of-medians** | Guaranteed O(n log n) | High constant factor |

**Median-of-three** (common in practice):
```python
def median_of_three(arr, low, high):
    """Pick median of first, middle, last elements."""
    mid = (low + high) // 2

    # Sort the three elements
    if arr[mid] < arr[low]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[high] < arr[low]:
        arr[low], arr[high] = arr[high], arr[low]
    if arr[high] < arr[mid]:
        arr[mid], arr[high] = arr[high], arr[mid]

    # Place median at high-1 position
    arr[mid], arr[high - 1] = arr[high - 1], arr[mid]
    return arr[high - 1]
```

---

## Interview Tips

**If asked**: "Why is quick sort faster than merge sort in practice?"
> "Quick sort has better cache locality (works in-place), fewer data movements (in-place swaps vs copying), and lower constant factors. However, merge sort guarantees O(n log n) worst case, while quick sort can degrade to O(n²)."

**Common mistakes**:
1. Using wrong loop condition (`low < high` vs `low <= high`)
2. Forgetting to exclude pivot in recursive calls
3. Not handling single element or empty array
4. Off-by-one errors in partition boundary
5. Using non-randomized pivot on sorted data (O(n²))

**Pro tips**:
- **Randomize pivot** in interviews to show understanding
- **Mention Quick Select** for kth element problems
- **3-way partition** for duplicate-heavy data
- **Tail recursion optimization** to reduce stack space
- **Hybrid approach**: use insertion sort for small subarrays (< 10)

---

## Complexity Analysis

**Average case** (balanced partitions):
```
Level 0:     n work (partition)
Level 1:     n work (2 partitions of n/2)
Level 2:     n work (4 partitions of n/4)
...
Level log n: n work

Total levels: log n
Work per level: n
Total: n × log n = O(n log n)
```

**Worst case** (always pick min/max as pivot):
```
Level 0: n work
Level 1: (n-1) work
Level 2: (n-2) work
...
Level n: 1 work

Total: n + (n-1) + ... + 1 = n(n+1)/2 = O(n²)
```

**Why randomization helps**:
- Probability of worst case: (1/n) × (1/(n-1)) × ... = 1/n! ≈ 0
- Expected depth: O(log n) with high probability
- Makes worst case extremely unlikely

---

## Stability

**Quick sort is unstable**:
```python
# Input:  [(3, 'a'), (1, 'b'), (3, 'c'), (2, 'd')]
# Output: [(1, 'b'), (2, 'd'), (3, 'c'), (3, 'a')]  # 'c' before 'a' (order changed)
```

**Why unstable?**
- Partition operation can swap equal elements
- Long-range swaps break relative order

**Making it stable**:
- Use auxiliary array (defeats purpose of in-place)
- Track original indices (complex)
- Better: use merge sort if stability needed

---

## Edge Cases to Test

1. **Empty array**: `[]`
2. **Single element**: `[5]`
3. **Two elements**: `[3, 1]`
4. **Already sorted**: `[1, 2, 3, 4, 5]` (potential O(n²))
5. **Reverse sorted**: `[5, 4, 3, 2, 1]` (potential O(n²))
6. **All duplicates**: `[5, 5, 5, 5, 5]`
7. **Many duplicates**: `[1, 2, 2, 2, 3]` (test 3-way)
8. **Odd length**: `[3, 1, 4, 1, 5]`
9. **Even length**: `[3, 1, 4, 1]`
10. **Large array**: Test performance

---

## Quick Sort Decision Tree

```
Need to sort?
├─ Need guaranteed O(n log n)? → Merge Sort or Heap Sort
├─ Need stability? → Merge Sort
├─ Sorting linked list? → Merge Sort
├─ Finding kth element? → Quick Select
├─ Array with many duplicates? → 3-way Quick Sort
│
└─ Otherwise (arrays, speed, in-place)? → Quick Sort (randomized)
```

---

## Advanced: Tail Recursion Optimization

```python
def quick_sort_optimized(arr, low=0, high=None):
    """
    Tail-recursive quick sort to reduce stack space.

    Space: O(log n) guaranteed (not O(n) in worst case)
    """
    if high is None:
        high = len(arr) - 1

    while low < high:
        # Partition
        pivot_idx = partition(arr, low, high)

        # Recurse on smaller partition, iterate on larger
        if pivot_idx - low < high - pivot_idx:
            # Left partition smaller
            quick_sort_optimized(arr, low, pivot_idx - 1)
            low = pivot_idx + 1
        else:
            # Right partition smaller
            quick_sort_optimized(arr, pivot_idx + 1, high)
            high = pivot_idx - 1
```

**Why this helps**:
- Always recurse on smaller partition
- Guarantees O(log n) stack depth
- Eliminates worst-case O(n) stack overflow

---

## Common Follow-ups

**Q: Can you make quick sort stable?**
> Yes, but it defeats the purpose. Need to track original indices or use auxiliary array, losing the in-place advantage. Better to use merge sort if stability is required.

**Q: How does Python's sort() work?**
> Python uses Timsort (hybrid of merge sort and insertion sort), which is stable and guarantees O(n log n). It's optimized for real-world data with runs of sorted elements.

**Q: When would you use quick sort over merge sort?**
> Quick sort for arrays when speed matters and stability doesn't. Merge sort for linked lists, guaranteed performance, or when stability is needed.

**Q: What's the difference between quick sort and quick select?**
> Quick select finds the kth element in O(n) average time by only recursing on one partition. Quick sort recurses on both, making it O(n log n).

**Q: How do you handle arrays with many duplicates?**
> Use 3-way partitioning (Dutch National Flag) to partition into <pivot, ==pivot, >pivot. This reduces to O(n) for all-duplicate arrays.

---

*Common interview follow-up*: "Can you find the kth largest element?"
→ Use Quick Select - same partition logic, but only recurse on one side!
