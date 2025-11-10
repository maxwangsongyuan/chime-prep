# Heap (Priority Queue)

**Difficulty**: Medium to Hard
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is a Heap?

A **heap** is a **complete binary tree** that satisfies the **heap property**:
- **Min Heap**: Parent node ≤ all children (smallest element at root)
- **Max Heap**: Parent node ≥ all children (largest element at root)

**Key characteristics**:
- **Complete binary tree**: All levels filled except possibly the last, which fills left to right
- **Array representation**: Efficient storage without pointers
- **Fast access to min/max**: O(1) to peek at root
- **Efficient insertion/deletion**: O(log n) operations
- **Not fully sorted**: Only partial ordering (heap property)

## Visual Example

### Min Heap
```
        1
       / \
      3   2
     / \ / \
    5  4 6  7

Array: [1, 3, 2, 5, 4, 6, 7]
```

### Max Heap
```
        10
       /  \
      9    8
     / \  / \
    5  7 6   4

Array: [10, 9, 8, 5, 7, 6, 4]
```

## Array-Based Representation

For node at index `i`:
- **Parent**: `(i - 1) // 2`
- **Left child**: `2 * i + 1`
- **Right child**: `2 * i + 2`

**Example** (0-indexed):
```
Index:  0  1  2  3  4  5  6
Array: [1, 3, 2, 5, 4, 6, 7]

Node at index 1 (value 3):
- Parent: (1-1)//2 = 0 → array[0] = 1
- Left:   2*1+1 = 3   → array[3] = 5
- Right:  2*1+2 = 4   → array[4] = 4
```

## When to Use Heap

✅ **Use Heap when**:
- Need to repeatedly find/remove min or max element
- Finding top K elements (K largest/smallest)
- Merging K sorted arrays/lists
- Scheduling tasks by priority
- Running median or streaming data problems
- Dijkstra's shortest path algorithm
- Task scheduling with priorities

❌ **Don't use Heap when**:
- Need to search for arbitrary elements (O(n) in heap)
- Need all elements in sorted order (use sort instead)
- Need to find kth element only once (use Quick Select)
- Need to support fast lookup by key (use hash map)

## Core Heap Operations

| Operation | Time | Description |
|-----------|------|-------------|
| `peek()` | O(1) | Get min/max (root) without removing |
| `push(x)` / `insert(x)` | O(log n) | Add element and maintain heap property |
| `pop()` / `extract()` | O(log n) | Remove and return root |
| `heapify()` | O(n) | Build heap from array |
| `replace(x)` | O(log n) | Pop root and push new element |

## Building a Heap

### Approach 1: Insert One-by-One
```python
# Start with empty heap, insert each element
heap = []
for x in array:
    heappush(heap, x)  # O(log n) per insert
# Total: O(n log n)
```

### Approach 2: Heapify (FASTER!)
```python
# Build heap from array in-place
heap = array.copy()
heapify(heap)  # O(n) - more efficient!
```

**Key insight**: Heapify is O(n), not O(n log n)! This is because most nodes are near the bottom and need fewer bubble-down operations.

## Python's heapq Module

Python provides a **min heap** implementation:

```python
import heapq

# Create heap (min heap only!)
heap = []

# Insert element - O(log n)
heapq.heappush(heap, 5)

# Get minimum without removing - O(1)
min_val = heap[0]

# Remove and return minimum - O(log n)
min_val = heapq.heappop(heap)

# Build heap from list - O(n)
arr = [3, 1, 4, 1, 5, 9, 2, 6]
heapq.heapify(arr)  # Converts arr to heap in-place

# Get n smallest elements - O(n log k) where k is result size
smallest = heapq.nsmallest(3, arr)  # [1, 1, 2]

# Get n largest elements - O(n log k)
largest = heapq.nlargest(3, arr)  # [9, 6, 5]

# Push then pop (atomic operation)
result = heapq.heappushpop(heap, 10)

# Pop then push (atomic operation)
result = heapq.heapreplace(heap, 10)
```

### Creating a Max Heap in Python

Python only has min heap, so for max heap:

**Option 1: Negate values**
```python
# Max heap by negating values
max_heap = []
heapq.heappush(max_heap, -5)  # Store negative
heapq.heappush(max_heap, -10)
heapq.heappush(max_heap, -3)

max_val = -heapq.heappop(max_heap)  # Negate when retrieving
# max_val = 10 (largest)
```

**Option 2: Custom class with reversed comparison**
```python
class MaxHeapObj:
    def __init__(self, val):
        self.val = val
    def __lt__(self, other):
        return self.val > other.val  # Reversed!
    def __eq__(self, other):
        return self.val == other.val

# Usage
max_heap = []
heapq.heappush(max_heap, MaxHeapObj(5))
heapq.heappush(max_heap, MaxHeapObj(10))
heapq.heappush(max_heap, MaxHeapObj(3))

max_val = heapq.heappop(max_heap).val  # 10
```

## Common Heap Patterns

### Pattern 1: Top K Elements

**Problem**: Find K largest/smallest elements

**Approach**:
- For K largest: Use min heap of size K
- For K smallest: Use max heap of size K

```python
def findKthLargest(nums, k):
    """Find kth largest using min heap."""
    # Maintain min heap of size k
    heap = []

    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)  # Remove smallest

    return heap[0]  # Kth largest
```

**Why it works**: Min heap of size K keeps K largest elements. The root is the Kth largest.

### Pattern 2: K-Way Merge

**Problem**: Merge K sorted arrays

**Approach**: Use min heap to track smallest element from each array

```python
def mergeKSortedArrays(arrays):
    """Merge k sorted arrays using min heap."""
    heap = []
    result = []

    # Initialize heap with first element from each array
    for i, arr in enumerate(arrays):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))

    # Extract min and add next element from same array
    while heap:
        val, array_idx, elem_idx = heapq.heappop(heap)
        result.append(val)

        # Add next element from same array
        if elem_idx + 1 < len(arrays[array_idx]):
            next_val = arrays[array_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, array_idx, elem_idx + 1))

    return result
```

### Pattern 3: Running Median

**Problem**: Find median in a stream of numbers

**Approach**: Use two heaps:
- Max heap for smaller half
- Min heap for larger half

```python
class MedianFinder:
    def __init__(self):
        self.small = []  # Max heap (negate values)
        self.large = []  # Min heap

    def addNum(self, num):
        # Add to max heap (small)
        heapq.heappush(self.small, -num)

        # Balance: ensure max(small) <= min(large)
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Balance sizes: |small| - |large| <= 1
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        if len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2.0
```

### Pattern 4: Task Scheduling

**Problem**: Schedule tasks with priorities/cooldowns

**Approach**: Use heap to track next available task time

```python
def leastInterval(tasks, n):
    """Schedule tasks with cooldown period n."""
    from collections import Counter

    # Count task frequencies
    counts = Counter(tasks)

    # Max heap of frequencies (negate for max heap)
    heap = [-count for count in counts.values()]
    heapq.heapify(heap)

    time = 0

    while heap:
        temp = []

        # Execute up to n+1 tasks (or until heap empty)
        for _ in range(n + 1):
            if heap:
                count = heapq.heappop(heap)
                if count < -1:  # Still has instances left
                    temp.append(count + 1)

        # Put remaining tasks back in heap
        for count in temp:
            heapq.heappush(heap, count)

        # Add time (n+1 if heap not empty, else len(temp))
        time += (n + 1) if heap else len(temp)

    return time
```

## Heap vs Other Data Structures

| Feature | Heap | BST | Hash Map | Sorted Array |
|---------|------|-----|----------|--------------|
| Find min/max | O(1) | O(log n) or O(1)* | N/A | O(1) |
| Insert | O(log n) | O(log n) | O(1) avg | O(n) |
| Delete | O(log n) | O(log n) | O(1) avg | O(n) |
| Search arbitrary | O(n) | O(log n) | O(1) avg | O(log n) |
| Space | O(n) | O(n) | O(n) | O(n) |
| Ordered | Partial | Yes | No | Yes |

*BST can maintain pointer to min/max for O(1) access

**When to choose Heap over BST**:
- Only need min/max (not arbitrary search)
- Simpler implementation
- Better cache locality (array-based)
- Slightly faster operations in practice

**When to choose BST over Heap**:
- Need to search for arbitrary elements
- Need all elements in sorted order
- Need to find kth smallest/largest repeatedly

## Time & Space Complexity

**Operations**:
- `peek()`: O(1) - access root
- `push()`: O(log n) - bubble up
- `pop()`: O(log n) - bubble down
- `heapify()`: O(n) - build from array
- `replace()`: O(log n) - pop + push
- `search()`: O(n) - not optimized

**Space**: O(n) for storing n elements

**Why O(log n) for insert/delete?**
- Heap is complete binary tree → height = log n
- Bubble up/down at most log n levels

**Why O(n) for heapify?**
- Appears to be O(n log n) (n nodes × log n height)
- Actually O(n) due to mathematical analysis:
  - Most nodes are near bottom (need few bubble-downs)
  - Σ (nodes at level h) × h = O(n)

## LeetCode Problems by Pattern

### Top K Elements
| # | Problem | Difficulty | Key Insight |
|---|---------|------------|-------------|
| 215 | Kth Largest Element in Array | Medium | Min heap of size K |
| 347 | Top K Frequent Elements | Medium | Heap + frequency map |
| 373 | Find K Pairs with Smallest Sums | Medium | K-way merge pattern |
| 378 | Kth Smallest in Sorted Matrix | Medium | Min heap traversal |
| 703 | Kth Largest Element in Stream | Easy | Maintain min heap of size K |
| 973 | K Closest Points to Origin | Medium | Max heap for K closest |

### K-Way Merge
| # | Problem | Difficulty | Key Insight |
|---|---------|------------|-------------|
| 23 | Merge k Sorted Lists | Hard | Min heap of list heads |
| 378 | Kth Smallest in Sorted Matrix | Medium | Treat as K sorted arrays |
| 632 | Smallest Range Covering K Lists | Hard | K-way merge with tracking |

### Two Heaps (Running Median)
| # | Problem | Difficulty | Key Insight |
|---|---------|------------|-------------|
| 295 | Find Median from Data Stream | Hard | Max heap + min heap |
| 480 | Sliding Window Median | Hard | Two heaps + window |

### Task Scheduling
| # | Problem | Difficulty | Key Insight |
|---|---------|------------|-------------|
| 621 | Task Scheduler | Medium | Frequency heap |
| 767 | Reorganize String | Medium | Greedy with heap |
| 358 | Rearrange String k Distance Apart | Hard | Cooldown tracking |

### Heap Fundamentals
| # | Problem | Difficulty | Key Insight |
|---|---------|------------|-------------|
| 239 | Sliding Window Maximum | Hard | Max heap or deque |
| 253 | Meeting Rooms II | Medium | Min heap for end times |
| 502 | IPO | Hard | Two heaps optimization |
| 1851 | Minimum Interval to Include Each Query | Hard | Heap + sorting |

## Common Mistakes

### 1. Forgetting Python heapq is min heap only

```python
# ❌ Wrong: thinking it's a max heap
heap = [1, 2, 3]
heapq.heapify(heap)
max_val = heapq.heappop(heap)  # Returns 1 (min!), not 3

# ✓ Correct: negate for max heap
heap = [-1, -2, -3]
heapq.heapify(heap)
max_val = -heapq.heappop(heap)  # Returns 3 (max)
```

### 2. Not maintaining heap size for Top K

```python
# ❌ Wrong: heap grows unbounded
def findKLargest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
    # Returns k smallest, not k largest!
    return [heapq.heappop(heap) for _ in range(k)]

# ✓ Correct: maintain heap size K
def findKLargest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)  # Remove smallest
    return heap  # K largest elements
```

### 3. Modifying heap elements directly

```python
# ❌ Wrong: violates heap property
heap[0] = new_value  # DON'T modify directly!

# ✓ Correct: pop then push
heapq.heappop(heap)
heapq.heappush(heap, new_value)

# Or use replace (atomic)
heapq.heapreplace(heap, new_value)
```

### 4. Confusing heappush vs heappushpop

```python
# heappush then heappop
heapq.heappush(heap, item)
result = heapq.heappop(heap)

# heappushpop (more efficient - single operation)
result = heapq.heappushpop(heap, item)
# Pushes item, then pops smallest
# If item is smallest, returns item without adding to heap

# heapreplace (different!)
result = heapq.heapreplace(heap, item)
# Pops smallest first, then pushes item
# Heap size stays constant
```

### 5. Not handling edge cases

```python
# ❌ Wrong: crashes on empty heap
max_val = heap[0]
result = heapq.heappop(heap)

# ✓ Correct: check if heap is empty
if heap:
    max_val = heap[0]
    result = heapq.heappop(heap)
else:
    # Handle empty case
    pass
```

## Heap Implementation from Scratch

While Python's `heapq` is preferred, understanding the implementation is crucial for interviews:

### Min Heap Class

```python
class MinHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def push(self, val):
        """Insert element - O(log n)"""
        self.heap.append(val)
        self._bubble_up(len(self.heap) - 1)

    def pop(self):
        """Remove and return minimum - O(log n)"""
        if not self.heap:
            return None

        # Swap root with last element
        self.swap(0, len(self.heap) - 1)
        min_val = self.heap.pop()

        # Bubble down new root
        if self.heap:
            self._bubble_down(0)

        return min_val

    def peek(self):
        """Get minimum without removing - O(1)"""
        return self.heap[0] if self.heap else None

    def _bubble_up(self, i):
        """Restore heap property by moving up."""
        parent = self.parent(i)

        # While not at root and parent is larger
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.swap(i, parent)
            self._bubble_up(parent)

    def _bubble_down(self, i):
        """Restore heap property by moving down."""
        min_idx = i
        left = self.left_child(i)
        right = self.right_child(i)

        # Find smallest among node, left, right
        if left < len(self.heap) and self.heap[left] < self.heap[min_idx]:
            min_idx = left

        if right < len(self.heap) and self.heap[right] < self.heap[min_idx]:
            min_idx = right

        # If smallest is not current node, swap and continue
        if min_idx != i:
            self.swap(i, min_idx)
            self._bubble_down(min_idx)
```

## Interview Tips

**When discussing heap solutions**:
1. Mention O(1) peek and O(log n) insert/delete
2. Explain why heap over sorting (repeated operations)
3. Clarify min heap vs max heap choice
4. Consider edge cases (empty heap, size 1)
5. Discuss space complexity (O(n) for heap)

**Common follow-ups**:
- "Can you do better than O(n log n)?" → Consider heap + heapify
- "What if we need to delete arbitrary elements?" → Heap not ideal, use BST
- "How would you implement this without Python's heapq?" → Implement from scratch
- "What if K is very large?" → Consider sorting or Quick Select
- "Can you stream the input?" → Heap is perfect for streaming!

**Pro tips**:
- For Top K problems: opposite heap (min heap for K largest)
- For K-way merge: heap size = K (one element per list)
- For running median: two heaps (max heap + min heap)
- For scheduling: heap with custom comparator (time/priority)
- Always consider heapify() for one-time heap building (O(n) vs O(n log n))

## Heap vs Quick Select for Top K

| Aspect | Heap | Quick Select |
|--------|------|--------------|
| Time (average) | O(n log k) | O(n) |
| Time (worst) | O(n log k) | O(n²) |
| Space | O(k) | O(1) |
| Online/streaming | Yes | No |
| Repeated queries | Efficient | Inefficient |
| Stable | Yes | No |

**When to use heap**:
- Streaming data (can't see all at once)
- Multiple queries for different K
- Need sorted output
- K is small relative to n

**When to use Quick Select**:
- One-time query
- All data available upfront
- Don't need sorted output
- K is large (close to n)

## Related Data Structures

**Heap relates to**:
- **Priority Queue**: Abstract data type implemented with heap
- **Binary Search Tree**: Both are trees, but different properties
- **Complete Binary Tree**: Heap structure requirement
- **Binary Heap**: Array-based implementation
- **Fibonacci Heap**: Advanced heap with better amortized bounds
- **Binomial Heap**: Mergeable heap with O(log n) merge

**Heap vs Priority Queue**:
- Priority Queue: ADT (abstract interface)
- Heap: Common implementation of priority queue
- Priority queue can also use: BST, unsorted array, sorted array

## Advanced Heap Topics

### Heapify Algorithm

```python
def heapify(arr):
    """Build heap from array - O(n)"""
    n = len(arr)

    # Start from last non-leaf node
    for i in range(n // 2 - 1, -1, -1):
        _bubble_down(arr, i, n)

    return arr
```

**Why start from n//2 - 1?**
- Nodes from n//2 to n-1 are leaves (no children)
- Only internal nodes need bubble down
- Last internal node is at index n//2 - 1

### Heap Sort

```python
def heap_sort(arr):
    """Sort using heap - O(n log n)"""
    n = len(arr)

    # Build max heap - O(n)
    heapify_max(arr)

    # Extract elements one by one - O(n log n)
    for i in range(n - 1, 0, -1):
        # Move current root to end
        arr[0], arr[i] = arr[i], arr[0]

        # Heapify reduced heap
        _bubble_down_max(arr, 0, i)

    return arr
```

**Heap sort properties**:
- Time: O(n log n) guaranteed (no worst case like Quick Sort)
- Space: O(1) in-place sorting
- Not stable (equal elements may be reordered)
- Poor cache locality (random access pattern)

---

## Summary: When to Use Heap

✅ **Perfect for**:
- Finding min/max repeatedly
- Top K elements (K largest/smallest)
- K-way merge
- Running median/streaming statistics
- Task scheduling by priority
- Dijkstra's algorithm
- Event-driven simulation

❌ **Not ideal for**:
- Need to search for arbitrary elements
- Need all elements in sorted order (use sort)
- Need O(1) lookup by key (use hash map)
- One-time Kth element query (use Quick Select)

**Key takeaway**: Heap excels at maintaining partial order with efficient access to min/max!

---

*Master these patterns and you'll handle 90% of heap interview questions!*
