"""
Heap Template - Practice File

TODO: Implement heap algorithms
- Top K elements problems
- K-way merge
- Running median (two heaps)
- Task scheduling
- Heap implementation from scratch
"""

import heapq
from typing import List, Optional


# ==============================================================================
# PATTERN 1: TOP K ELEMENTS
# ==============================================================================

def findKthLargest(nums: List[int], k: int) -> int:
    """
    Find kth largest element using min heap.

    Args:
        nums: list of integers
        k: kth largest (1-indexed)

    Returns:
        kth largest element
    """
    # TODO: Use min heap of size k
    #     heap = []
    #
    #     for num in nums:
    #         heapq.heappush(heap, num)
    #         if len(heap) > k:
    #             heapq.heappop(heap)  # Remove smallest
    #
    #     return heap[0]  # Kth largest

    pass


def topKFrequent(nums: List[int], k: int) -> List[int]:
    """
    Find k most frequent elements.

    Args:
        nums: list of integers
        k: number of most frequent elements

    Returns:
        list of k most frequent elements
    """
    # TODO: Count frequencies
    #     from collections import Counter
    #     count = Counter(nums)

    # TODO: Use min heap of size k with (frequency, number)
    #     heap = []
    #
    #     for num, freq in count.items():
    #         heapq.heappush(heap, (freq, num))
    #         if len(heap) > k:
    #             heapq.heappop(heap)
    #
    #     return [num for freq, num in heap]

    pass


def kClosest(points: List[List[int]], k: int) -> List[List[int]]:
    """
    Find k closest points to origin using max heap.

    Args:
        points: list of [x, y] coordinates
        k: number of closest points

    Returns:
        k closest points
    """
    # TODO: Use max heap of size k with (-distance, point)
    #     heap = []
    #
    #     for x, y in points:
    #         dist = x * x + y * y  # No need for sqrt
    #         heapq.heappush(heap, (-dist, [x, y]))
    #         if len(heap) > k:
    #             heapq.heappop(heap)
    #
    #     return [point for dist, point in heap]

    pass


def findKthSmallest(nums: List[int], k: int) -> int:
    """
    Find kth smallest element using max heap.

    Args:
        nums: list of integers
        k: kth smallest (1-indexed)

    Returns:
        kth smallest element
    """
    # TODO: Use max heap of size k (negate values)
    #     heap = []
    #
    #     for num in nums:
    #         heapq.heappush(heap, -num)  # Negate for max heap
    #         if len(heap) > k:
    #             heapq.heappop(heap)
    #
    #     return -heap[0]  # Negate back

    pass


# ==============================================================================
# PATTERN 2: K-WAY MERGE
# ==============================================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def mergeKLists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k sorted linked lists using min heap.

    Args:
        lists: list of sorted linked list heads

    Returns:
        head of merged sorted list
    """
    # TODO: Initialize heap with (value, list_index, node)
    #     heap = []
    #
    #     for i, node in enumerate(lists):
    #         if node:
    #             heapq.heappush(heap, (node.val, i, node))

    # TODO: Create dummy head
    #     dummy = ListNode(0)
    #     current = dummy

    # TODO: Extract min and add next node from same list
    #     while heap:
    #         val, i, node = heapq.heappop(heap)
    #         current.next = node
    #         current = current.next
    #
    #         if node.next:
    #             heapq.heappush(heap, (node.next.val, i, node.next))
    #
    #     return dummy.next

    pass


def mergeKSortedArrays(arrays: List[List[int]]) -> List[int]:
    """
    Merge k sorted arrays using min heap.

    Args:
        arrays: list of sorted arrays

    Returns:
        merged sorted array
    """
    # TODO: Initialize heap with (value, array_idx, element_idx)
    #     heap = []
    #     result = []
    #
    #     for i, arr in enumerate(arrays):
    #         if arr:
    #             heapq.heappush(heap, (arr[0], i, 0))

    # TODO: Extract min and add next element from same array
    #     while heap:
    #         val, arr_idx, elem_idx = heapq.heappop(heap)
    #         result.append(val)
    #
    #         if elem_idx + 1 < len(arrays[arr_idx]):
    #             next_val = arrays[arr_idx][elem_idx + 1]
    #             heapq.heappush(heap, (next_val, arr_idx, elem_idx + 1))
    #
    #     return result

    pass


def kthSmallestInMatrix(matrix: List[List[int]], k: int) -> int:
    """
    Find kth smallest element in row and column sorted matrix.

    Args:
        matrix: n x n matrix sorted in each row and column
        k: kth smallest (1-indexed)

    Returns:
        kth smallest element
    """
    # TODO: Treat each row as sorted array, use k-way merge
    #     n = len(matrix)
    #     heap = []
    #
    #     # Initialize with first element of each row
    #     for i in range(min(n, k)):
    #         heapq.heappush(heap, (matrix[i][0], i, 0))

    # TODO: Pop k-1 times, kth pop is the answer
    #     for _ in range(k - 1):
    #         val, row, col = heapq.heappop(heap)
    #         if col + 1 < n:
    #             heapq.heappush(heap, (matrix[row][col + 1], row, col + 1))
    #
    #     return heapq.heappop(heap)[0]

    pass


# ==============================================================================
# PATTERN 3: RUNNING MEDIAN (TWO HEAPS)
# ==============================================================================

class MedianFinder:
    """
    Find median from data stream using two heaps.
    """

    def __init__(self):
        # TODO: Initialize two heaps
        #     self.small = []  # Max heap (negate values) - lower half
        #     self.large = []  # Min heap - upper half
        pass

    def addNum(self, num: int) -> None:
        """
        Add number to data structure.
        """
        # TODO: Add to max heap (small)
        #     heapq.heappush(self.small, -num)

        # TODO: Balance - ensure max(small) <= min(large)
        #     if self.small and self.large and (-self.small[0] > self.large[0]):
        #         val = -heapq.heappop(self.small)
        #         heapq.heappush(self.large, val)

        # TODO: Balance sizes - |small| - |large| <= 1
        #     if len(self.small) > len(self.large) + 1:
        #         val = -heapq.heappop(self.small)
        #         heapq.heappush(self.large, val)
        #
        #     if len(self.large) > len(self.small):
        #         val = heapq.heappop(self.large)
        #         heapq.heappush(self.small, -val)

        pass

    def findMedian(self) -> float:
        """
        Return median of all elements.
        """
        # TODO: If odd count, return from larger heap
        #     if len(self.small) > len(self.large):
        #         return -self.small[0]

        # TODO: If even count, return average of two middles
        #     return (-self.small[0] + self.large[0]) / 2.0

        pass


# ==============================================================================
# PATTERN 4: TASK SCHEDULING
# ==============================================================================

def leastInterval(tasks: List[str], n: int) -> int:
    """
    Minimum intervals to execute all tasks with cooldown.

    Args:
        tasks: list of task types (e.g., ['A', 'A', 'B', 'B'])
        n: cooldown interval

    Returns:
        minimum number of intervals
    """
    # TODO: Count frequencies
    #     from collections import Counter
    #     count = Counter(tasks)

    # TODO: Use max heap for frequencies
    #     heap = [-freq for freq in count.values()]
    #     heapq.heapify(heap)

    # TODO: Simulate task execution with cooldown
    #     time = 0
    #
    #     while heap:
    #         temp = []
    #
    #         # Execute tasks in one cycle (n + 1 slots)
    #         for i in range(n + 1):
    #             if heap:
    #                 freq = -heapq.heappop(heap)
    #                 if freq > 1:
    #                     temp.append(-(freq - 1))
    #
    #         # Add remaining tasks back to heap
    #         for freq in temp:
    #             heapq.heappush(heap, freq)
    #
    #         # Add time for this cycle
    #         time += (n + 1) if heap else len(temp)
    #
    #     return time

    pass


def furthestBuilding(heights: List[int], bricks: int, ladders: int) -> int:
    """
    Furthest building you can reach with bricks and ladders.

    Args:
        heights: building heights
        bricks: number of bricks available
        ladders: number of ladders available

    Returns:
        index of furthest building reachable
    """
    # TODO: Use min heap to track largest climbs (use ladders for these)
    #     heap = []
    #
    #     for i in range(len(heights) - 1):
    #         climb = heights[i + 1] - heights[i]
    #
    #         if climb <= 0:
    #             continue  # Going down or same level
    #
    #         # Use ladder for this climb
    #         heapq.heappush(heap, climb)
    #
    #         # If used more ladders than available
    #         if len(heap) > ladders:
    #             # Use bricks for smallest climb instead
    #             bricks -= heapq.heappop(heap)
    #
    #         # If out of bricks, can't continue
    #         if bricks < 0:
    #             return i
    #
    #     return len(heights) - 1

    pass


# ==============================================================================
# PATTERN 5: HEAP IMPLEMENTATION FROM SCRATCH
# ==============================================================================

class MinHeap:
    """
    Min heap implementation from scratch.
    """

    def __init__(self):
        # TODO: Initialize empty list
        #     self.heap = []
        pass

    def parent(self, i: int) -> int:
        """Get parent index."""
        # TODO: Return parent index
        #     return (i - 1) // 2
        pass

    def left_child(self, i: int) -> int:
        """Get left child index."""
        # TODO: Return left child index
        #     return 2 * i + 1
        pass

    def right_child(self, i: int) -> int:
        """Get right child index."""
        # TODO: Return right child index
        #     return 2 * i + 2
        pass

    def swap(self, i: int, j: int) -> None:
        """Swap elements at indices i and j."""
        # TODO: Swap elements
        #     self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        pass

    def push(self, val: int) -> None:
        """
        Insert element - O(log n)
        """
        # TODO: Append to end
        #     self.heap.append(val)

        # TODO: Bubble up
        #     self._bubble_up(len(self.heap) - 1)

        pass

    def pop(self) -> Optional[int]:
        """
        Remove and return minimum - O(log n)
        """
        # TODO: Handle empty heap
        #     if not self.heap:
        #         return None

        # TODO: Swap root with last element
        #     self.swap(0, len(self.heap) - 1)
        #     min_val = self.heap.pop()

        # TODO: Bubble down new root
        #     if self.heap:
        #         self._bubble_down(0)
        #
        #     return min_val

        pass

    def peek(self) -> Optional[int]:
        """
        Get minimum without removing - O(1)
        """
        # TODO: Return root element
        #     return self.heap[0] if self.heap else None
        pass

    def _bubble_up(self, i: int) -> None:
        """
        Restore heap property by moving element up.
        """
        # TODO: Get parent index
        #     parent = self.parent(i)

        # TODO: While not at root and parent is larger
        #     if i > 0 and self.heap[i] < self.heap[parent]:
        #         self.swap(i, parent)
        #         self._bubble_up(parent)

        pass

    def _bubble_down(self, i: int) -> None:
        """
        Restore heap property by moving element down.
        """
        # TODO: Find smallest among node, left, right
        #     min_idx = i
        #     left = self.left_child(i)
        #     right = self.right_child(i)
        #
        #     if left < len(self.heap) and self.heap[left] < self.heap[min_idx]:
        #         min_idx = left
        #
        #     if right < len(self.heap) and self.heap[right] < self.heap[min_idx]:
        #         min_idx = right

        # TODO: If smallest is not current node, swap and continue
        #     if min_idx != i:
        #         self.swap(i, min_idx)
        #         self._bubble_down(min_idx)

        pass

    def heapify(self, arr: List[int]) -> None:
        """
        Build heap from array - O(n)
        """
        # TODO: Copy array
        #     self.heap = arr[:]

        # TODO: Start from last non-leaf node and bubble down
        #     n = len(self.heap)
        #     for i in range(n // 2 - 1, -1, -1):
        #         self._bubble_down(i)

        pass

    def size(self) -> int:
        """Return heap size."""
        # TODO: Return length
        #     return len(self.heap)
        pass

    def is_empty(self) -> bool:
        """Check if heap is empty."""
        # TODO: Return empty check
        #     return len(self.heap) == 0
        pass


class MaxHeap:
    """
    Max heap implementation from scratch.
    """

    def __init__(self):
        # TODO: Use MinHeap but negate values
        #     self.min_heap = MinHeap()
        pass

    def push(self, val: int) -> None:
        """Insert element."""
        # TODO: Negate and push to min heap
        #     self.min_heap.push(-val)
        pass

    def pop(self) -> Optional[int]:
        """Remove and return maximum."""
        # TODO: Pop from min heap and negate
        #     val = self.min_heap.pop()
        #     return -val if val is not None else None
        pass

    def peek(self) -> Optional[int]:
        """Get maximum without removing."""
        # TODO: Peek from min heap and negate
        #     val = self.min_heap.peek()
        #     return -val if val is not None else None
        pass


# ==============================================================================
# TEST CASES
# ==============================================================================

if __name__ == "__main__":
    print("Testing Heap Algorithms:")
    print("=" * 60)

    # Test 1: Kth Largest Element
    nums1 = [3, 2, 1, 5, 6, 4]
    assert findKthLargest(nums1, 2) == 5
    print("✓ Test 1: Kth largest (k=2) → 5")

    # Test 2: Top K Frequent
    nums2 = [1, 1, 1, 2, 2, 3]
    result2 = topKFrequent(nums2, 2)
    assert set(result2) == {1, 2}
    print("✓ Test 2: Top 2 frequent → [1, 2]")

    # Test 3: K Closest Points
    points3 = [[1, 3], [-2, 2], [5, 8], [0, 1]]
    result3 = kClosest(points3, 2)
    assert len(result3) == 2
    print("✓ Test 3: K closest points → 2 points")

    # Test 4: Kth Smallest
    nums4 = [7, 10, 4, 3, 20, 15]
    assert findKthSmallest(nums4, 3) == 7
    print("✓ Test 4: Kth smallest (k=3) → 7")

    # Test 5: Merge K Sorted Arrays
    arrays5 = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    result5 = mergeKSortedArrays(arrays5)
    assert result5 == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("✓ Test 5: Merge K arrays → [1,2,3,4,5,6,7,8,9]")

    # Test 6: Kth Smallest in Matrix
    matrix6 = [
        [1, 5, 9],
        [10, 11, 13],
        [12, 13, 15]
    ]
    assert kthSmallestInMatrix(matrix6, 8) == 13
    print("✓ Test 6: Kth smallest in matrix → 13")

    # Test 7: Median Finder
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0
    print("✓ Test 7: Running median → [1.5, 2.0]")

    # Test 8: Task Scheduler
    tasks8 = ["A", "A", "A", "B", "B", "B"]
    assert leastInterval(tasks8, 2) == 8
    print("✓ Test 8: Task scheduler → 8 intervals")

    # Test 9: Furthest Building
    heights9 = [4, 2, 7, 6, 9, 14, 12]
    assert furthestBuilding(heights9, 5, 1) == 4
    print("✓ Test 9: Furthest building → index 4")

    # Test 10: MinHeap Implementation
    min_heap = MinHeap()
    min_heap.push(5)
    min_heap.push(3)
    min_heap.push(7)
    min_heap.push(1)
    assert min_heap.peek() == 1
    assert min_heap.pop() == 1
    assert min_heap.pop() == 3
    assert min_heap.size() == 2
    print("✓ Test 10: MinHeap implementation")

    # Test 11: MaxHeap Implementation
    max_heap = MaxHeap()
    max_heap.push(5)
    max_heap.push(3)
    max_heap.push(7)
    max_heap.push(1)
    assert max_heap.peek() == 7
    assert max_heap.pop() == 7
    assert max_heap.pop() == 5
    print("✓ Test 11: MaxHeap implementation")

    # Test 12: Heapify
    min_heap12 = MinHeap()
    min_heap12.heapify([3, 1, 4, 1, 5, 9, 2, 6])
    assert min_heap12.peek() == 1
    print("✓ Test 12: Heapify → min is 1")

    # Test 13: Empty heap
    min_heap13 = MinHeap()
    assert min_heap13.pop() is None
    assert min_heap13.peek() is None
    assert min_heap13.is_empty() == True
    print("✓ Test 13: Empty heap edge cases")

    # Test 14: Single element
    assert findKthLargest([1], 1) == 1
    print("✓ Test 14: Single element")

    # Test 15: All same values
    nums15 = [5, 5, 5, 5, 5]
    assert findKthLargest(nums15, 3) == 5
    print("✓ Test 15: All same values → 5")

    print("\nAll tests passed! 🎉")
