# Merge Sort

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐ High

## What is Merge Sort?

Merge sort is a **divide-and-conquer** sorting algorithm that divides the array into halves, recursively sorts each half, then merges them back together in sorted order.

**Key characteristics**:
- **Stable sort**: maintains relative order of equal elements
- **Guaranteed O(n log n)** time complexity (no worst case degradation)
- **Not in-place**: requires O(n) extra space
- **Divide and conquer**: classic recursive pattern

## When to Use Merge Sort

✅ **Use Merge Sort when**:
- Need guaranteed O(n log n) performance (no worst case)
- Stability is required (preserve order of equal elements)
- Sorting linked lists (O(1) extra space possible)
- External sorting (large datasets that don't fit in memory)
- Counting inversions in an array
- Need predictable performance

❌ **Don't use Merge Sort when**:
- Memory is constrained (O(n) space overhead)
- Small arrays (overhead not worth it, use insertion sort)
- In-place sorting required (use quick sort or heap sort)
- Need simplicity over performance (use built-in sort)

## Time & Space Complexity

- **Time**: O(n log n) - all cases (best, average, worst)
- **Space**: O(n) for temporary arrays + O(log n) for recursion stack

**Why O(n log n)?**
- Divide into halves: O(log n) levels
- Merge at each level: O(n) work
- Total: O(n) × O(log n) = O(n log n)

## Merge Sort Template

```python
def merge_sort(arr):
    """
    Standard merge sort implementation.

    Time: O(n log n) - all cases
    Space: O(n) - temporary arrays

    Returns: sorted array
    """
    # Base case: array with 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Divide: split array in half
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # Conquer: recursively sort each half
    left = merge_sort(left)
    right = merge_sort(right)

    # Combine: merge the sorted halves
    return merge(left, right)


def merge(left, right):
    """
    Merge two sorted arrays into one sorted array.

    Time: O(n) where n = len(left) + len(right)
    Space: O(n) for result array
    """
    result = []
    i = j = 0

    # Compare elements from left and right, add smaller to result
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= for stability
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements (if any)
    result.extend(left[i:])
    result.extend(right[j:])

    return result
```

**Key points**:
- Base case: `len(arr) <= 1` (already sorted)
- Divide: `mid = len(arr) // 2`
- Recursion: sort left and right halves
- Merge: combine sorted halves using two pointers
- Use `<=` in comparison for stability

---

## In-Place Merge Sort (Optimized Space)

```python
def merge_sort_inplace(arr, left, right):
    """
    In-place merge sort (still uses O(n) temp space for merge).

    Args:
        arr: array to sort
        left: start index
        right: end index (inclusive)
    """
    if left >= right:
        return

    mid = left + (right - left) // 2

    # Sort left and right halves
    merge_sort_inplace(arr, left, mid)
    merge_sort_inplace(arr, mid + 1, right)

    # Merge the sorted halves
    merge_inplace(arr, left, mid, right)


def merge_inplace(arr, left, mid, right):
    """
    Merge two sorted subarrays arr[left:mid+1] and arr[mid+1:right+1].
    """
    # Create temp arrays
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]

    i = j = 0
    k = left

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1

    # Copy remaining elements
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1

    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1
```

---

## Merge Sort for Linked Lists (O(1) Space)

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_sort_linked_list(head):
    """
    Merge sort for linked list.

    Time: O(n log n)
    Space: O(log n) - recursion stack only!

    No extra arrays needed for linked lists!
    """
    if not head or not head.next:
        return head

    # Find middle using slow/fast pointers
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Split into two halves
    mid = slow.next
    slow.next = None

    # Sort each half
    left = merge_sort_linked_list(head)
    right = merge_sort_linked_list(mid)

    # Merge sorted halves
    return merge_linked_lists(left, right)


def merge_linked_lists(l1, l2):
    """Merge two sorted linked lists."""
    dummy = ListNode(0)
    current = dummy

    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    current.next = l1 if l1 else l2

    return dummy.next
```

---

## Common Patterns

### Pattern 1: Counting Inversions

```python
def count_inversions(arr):
    """
    Count inversions using merge sort.
    Inversion: i < j but arr[i] > arr[j]

    Time: O(n log n)
    """
    def merge_count(arr, temp, left, right):
        if left >= right:
            return 0

        mid = (left + right) // 2
        inversions = 0

        inversions += merge_count(arr, temp, left, mid)
        inversions += merge_count(arr, temp, mid + 1, right)
        inversions += merge_and_count(arr, temp, left, mid, right)

        return inversions

    def merge_and_count(arr, temp, left, mid, right):
        i, j, k = left, mid + 1, left
        inversions = 0

        while i <= mid and j <= right:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                inversions += (mid - i + 1)  # Count inversions
                j += 1
            k += 1

        while i <= mid:
            temp[k] = arr[i]
            i += 1
            k += 1

        while j <= right:
            temp[k] = arr[j]
            j += 1
            k += 1

        for i in range(left, right + 1):
            arr[i] = temp[i]

        return inversions

    temp = [0] * len(arr)
    return merge_count(arr, temp, 0, len(arr) - 1)
```

### Pattern 2: Sort K Sorted Array

```python
def sort_k_sorted(arr, k):
    """
    Sort an array where each element is at most k positions away.
    Can use min heap (O(n log k)) or merge sort.
    """
    # Merge sort still O(n log n), but heap is better for this
    # Just showing merge sort works too
    return merge_sort(arr)
```

### Pattern 3: Merge K Sorted Arrays

```python
import heapq

def merge_k_sorted_arrays(arrays):
    """
    Merge k sorted arrays using merge sort approach.

    Time: O(n log k) where n = total elements, k = number of arrays
    """
    # Using heap (better than recursive merge)
    heap = []
    result = []

    # Add first element of each array to heap
    for i, arr in enumerate(arrays):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))

    while heap:
        val, array_idx, element_idx = heapq.heappop(heap)
        result.append(val)

        # Add next element from same array
        if element_idx + 1 < len(arrays[array_idx]):
            next_val = arrays[array_idx][element_idx + 1]
            heapq.heappush(heap, (next_val, array_idx, element_idx + 1))

    return result
```

---

## LeetCode Problems

| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 148 | Sort List | Medium | Merge sort on linked list |
| 912 | Sort an Array | Medium | Basic merge sort |
| 493 | Reverse Pairs | Hard | Count inversions variant |
| 315 | Count of Smaller Numbers After Self | Hard | Merge sort + count |
| 23 | Merge k Sorted Lists | Hard | Merge k sorted (heap better) |

---

## Key Differences: Merge Sort vs Quick Sort

| Aspect | Merge Sort | Quick Sort |
|--------|------------|------------|
| Time (worst) | O(n log n) | O(n²) |
| Time (average) | O(n log n) | O(n log n) |
| Space | O(n) | O(log n) |
| Stability | Stable | Unstable |
| In-place | No | Yes |
| Use case | Guaranteed performance | Average-case speed |

---

## Interview Tips

**If asked**: "Why use merge sort over quick sort?"
> "Merge sort guarantees O(n log n) even in worst case, while quick sort can degrade to O(n²). Merge sort is also stable. However, quick sort is usually faster in practice and uses less space."

**Common mistakes**:
1. Forgetting base case (`len(arr) <= 1`)
2. Using `<` instead of `<=` in merge (breaks stability)
3. Not handling remaining elements after merge loop
4. Creating too many temporary arrays (space inefficient)
5. Off-by-one errors in index calculations

**Pro tips**:
- For arrays: quick sort usually better (in-place)
- For linked lists: merge sort is superior (O(1) space)
- For external sorting: merge sort is standard
- For stability: merge sort preserves order
- For guaranteed performance: merge sort never degrades

---

## Complexity Analysis

**Time breakdown**:
```
Level 0 (merge):     n elements × 1 merge     = n work
Level 1 (merge):     n elements × 2 merges    = n work
Level 2 (merge):     n elements × 4 merges    = n work
...
Level log n:         n elements × n merges    = n work

Total levels: log n
Work per level: n
Total: n × log n = O(n log n)
```

**Space breakdown**:
- Temporary arrays: O(n) - for merge operation
- Recursion stack: O(log n) - tree depth
- Total: O(n) dominant term

**Can we do better?**
- Time: No, O(n log n) is optimal for comparison-based sorting
- Space: Only for linked lists (O(log n) recursion only)

---

## Stability

**What is stability?**
Equal elements maintain their relative order from input to output.

```python
# Input:  [(1, 'a'), (3, 'b'), (1, 'c'), (2, 'd')]
# Stable: [(1, 'a'), (1, 'c'), (2, 'd'), (3, 'b')]  # 'a' before 'c'
# Unstable: could be [(1, 'c'), (1, 'a'), ...]      # order changed
```

**Why stability matters**:
- Sorting by multiple criteria (sort by name, then by age)
- Maintaining insertion order for ties
- Certain applications require preserving original order

**How merge sort maintains stability**:
- Use `<=` instead of `<` in merge
- When elements are equal, take from left array first

---

## Edge Cases to Test

1. **Empty array**: `[]`
2. **Single element**: `[5]`
3. **Already sorted**: `[1, 2, 3, 4, 5]`
4. **Reverse sorted**: `[5, 4, 3, 2, 1]`
5. **All duplicates**: `[5, 5, 5, 5, 5]`
6. **Two elements**: `[3, 1]`
7. **Odd length**: `[3, 1, 4, 1, 5]`
8. **Even length**: `[3, 1, 4, 1]`

---

## Merge Sort Decision Tree

```
Need to sort?
├─ Need guaranteed O(n log n)? → Merge Sort
├─ Need stability? → Merge Sort
├─ Sorting linked list? → Merge Sort (O(1) space!)
├─ External sorting (large data)? → Merge Sort
├─ Counting inversions? → Merge Sort
│
└─ Space constrained? → Quick Sort or Heap Sort
```

---

*Common interview follow-up*: "Can you sort without extra space?"
→ For arrays: use quick sort or heap sort. For linked lists: merge sort already O(1) space!
