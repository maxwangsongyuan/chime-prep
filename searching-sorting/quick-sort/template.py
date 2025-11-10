"""
Quick Sort Template - Practice File

TODO: Implement quick sort algorithms
- Standard quick sort (Lomuto partition)
- Hoare partition scheme
- Randomized quick sort
- Quick Select (kth element)
- 3-way partition (Dutch National Flag)
- Top K elements
"""


def quick_sort(arr, low=0, high=None):
    """
    Standard quick sort using Lomuto partition scheme.

    Args:
        arr: list of integers to sort
        low: starting index (default 0)
        high: ending index (default len(arr) - 1)

    Returns:
        None (sorts in-place)
    """
    # TODO: Handle high parameter
    #     if high is None:
    #         high = len(arr) - 1

    # TODO: Base case - if low >= high, subarray has 0 or 1 element
    #     if low < high:
    #         # Partition array and get pivot index
    #         pivot_idx = partition(arr, low, high)
    #
    #         # Recursively sort left and right partitions
    #         quick_sort(arr, low, pivot_idx - 1)
    #         quick_sort(arr, pivot_idx + 1, high)

    pass


def partition(arr, low, high):
    """
    Lomuto partition: pivot is arr[high].

    Args:
        arr: array to partition
        low: start index
        high: end index (pivot element)

    Returns:
        final position of pivot
    """
    # TODO: Choose pivot (last element)
    #     pivot = arr[high]

    # TODO: Initialize i (index of smaller element)
    #     i = low - 1

    # TODO: Traverse array and move smaller elements to left
    #     for j in range(low, high):
    #         if arr[j] <= pivot:
    #             i += 1
    #             arr[i], arr[j] = arr[j], arr[i]

    # TODO: Place pivot in correct position
    #     arr[i + 1], arr[high] = arr[high], arr[i + 1]

    # TODO: Return pivot's final position
    #     return i + 1

    pass


def partition_hoare(arr, low, high):
    """
    Hoare partition: pivot is arr[low].
    More efficient - fewer swaps than Lomuto.

    Args:
        arr: array to partition
        low: start index (pivot element)
        high: end index

    Returns:
        partition index (not final pivot position)
    """
    # TODO: Choose pivot (first element)
    #     pivot = arr[low]

    # TODO: Initialize two pointers
    #     i = low - 1
    #     j = high + 1

    # TODO: Loop until pointers cross
    #     while True:
    #         # Move i right until element >= pivot
    #         i += 1
    #         while arr[i] < pivot:
    #             i += 1
    #
    #         # Move j left until element <= pivot
    #         j -= 1
    #         while arr[j] > pivot:
    #             j -= 1
    #
    #         # If pointers crossed, return partition point
    #         if i >= j:
    #             return j
    #
    #         # Swap elements at i and j
    #         arr[i], arr[j] = arr[j], arr[i]

    pass


def quick_sort_hoare(arr, low=0, high=None):
    """
    Quick sort using Hoare partition scheme.

    Args:
        arr: list to sort
        low: start index
        high: end index
    """
    # TODO: Handle high parameter
    #     if high is None:
    #         high = len(arr) - 1

    # TODO: Base case
    #     if low < high:
    #         # Partition array
    #         p = partition_hoare(arr, low, high)
    #
    #         # Recursively sort both partitions
    #         # Note: Hoare partition doesn't guarantee pivot is at p
    #         quick_sort_hoare(arr, low, p)
    #         quick_sort_hoare(arr, p + 1, high)

    pass


def quick_sort_randomized(arr, low=0, high=None):
    """
    Randomized quick sort to avoid worst-case O(n²).

    Args:
        arr: list to sort
        low: start index
        high: end index
    """
    # TODO: Import random module
    #     import random

    # TODO: Handle high parameter
    #     if high is None:
    #         high = len(arr) - 1

    # TODO: Base case
    #     if low < high:
    #         # Choose random pivot and swap with last element
    #         pivot_idx = random.randint(low, high)
    #         arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    #
    #         # Partition using standard Lomuto partition
    #         pivot_idx = partition(arr, low, high)
    #
    #         # Recursively sort partitions
    #         quick_sort_randomized(arr, low, pivot_idx - 1)
    #         quick_sort_randomized(arr, pivot_idx + 1, high)

    pass


def quick_select(arr, k, low=0, high=None):
    """
    Find kth smallest element (0-indexed) using Quick Select.

    Args:
        arr: list of integers
        k: index of element to find (0-indexed)
        low: start index
        high: end index

    Returns:
        kth smallest element
    """
    # TODO: Handle high parameter
    #     if high is None:
    #         high = len(arr) - 1

    # TODO: Base case - single element
    #     if low == high:
    #         return arr[low]

    # TODO: Partition array
    #     pivot_idx = partition(arr, low, high)

    # TODO: Determine which partition k is in
    #     if k == pivot_idx:
    #         return arr[k]
    #     elif k < pivot_idx:
    #         # k is in left partition
    #         return quick_select(arr, k, low, pivot_idx - 1)
    #     else:
    #         # k is in right partition
    #         return quick_select(arr, k, pivot_idx + 1, high)

    pass


def find_kth_largest(arr, k):
    """
    Find kth largest element (1-indexed) using Quick Select.

    Args:
        arr: list of integers
        k: kth largest (1-indexed, 1 = largest)

    Returns:
        kth largest element
    """
    # TODO: Convert to 0-indexed and find kth smallest
    #     # kth largest = (n - k)th smallest (0-indexed)
    #     return quick_select(arr, len(arr) - k)

    pass


def partition_3way(arr, low, high):
    """
    3-way partition (Dutch National Flag algorithm).
    Handles duplicates efficiently.

    Args:
        arr: array to partition
        low: start index
        high: end index

    Returns:
        (lt, gt) where:
            arr[low:lt] < pivot
            arr[lt:gt+1] == pivot
            arr[gt+1:high+1] > pivot
    """
    # TODO: Choose pivot
    #     pivot = arr[low]

    # TODO: Initialize three pointers
    #     lt = low       # arr[low:lt] < pivot
    #     i = low + 1    # current element to process
    #     gt = high      # arr[gt+1:high+1] > pivot

    # TODO: Process elements
    #     while i <= gt:
    #         if arr[i] < pivot:
    #             arr[lt], arr[i] = arr[i], arr[lt]
    #             lt += 1
    #             i += 1
    #         elif arr[i] > pivot:
    #             arr[i], arr[gt] = arr[gt], arr[i]
    #             gt -= 1
    #         else:  # arr[i] == pivot
    #             i += 1

    # TODO: Return partition boundaries
    #     return lt, gt

    pass


def quick_sort_3way(arr, low=0, high=None):
    """
    Quick sort with 3-way partitioning.
    Better for arrays with many duplicates.

    Args:
        arr: list to sort
        low: start index
        high: end index
    """
    # TODO: Handle high parameter
    #     if high is None:
    #         high = len(arr) - 1

    # TODO: Base case
    #     if low < high:
    #         # Partition into 3 parts
    #         lt, gt = partition_3way(arr, low, high)
    #
    #         # Recursively sort < and > partitions
    #         # Middle partition (equal to pivot) is already sorted
    #         quick_sort_3way(arr, low, lt - 1)
    #         quick_sort_3way(arr, gt + 1, high)

    pass


def top_k_elements(arr, k):
    """
    Find top k largest elements using Quick Select.

    Args:
        arr: list of integers
        k: number of elements to find

    Returns:
        list of top k largest elements (unsorted)
    """
    # TODO: Use Quick Select to partition array
    #     # After this, k largest elements are in arr[n-k:]
    #     kth = quick_select(arr.copy(), len(arr) - k)
    #
    #     # Return all elements >= kth largest
    #     return [x for x in arr if x >= kth]

    pass


def top_k_elements_sorted(arr, k):
    """
    Find top k largest elements in sorted order.

    Args:
        arr: list of integers
        k: number of elements to find

    Returns:
        list of top k largest elements (sorted descending)
    """
    # TODO: Use Quick Select then sort
    #     # Get top k elements
    #     result = top_k_elements(arr, k)
    #
    #     # Sort in descending order
    #     result.sort(reverse=True)
    #
    #     return result

    pass


def partition_iterative(arr, low, high):
    """
    Iterative version of quick sort partition.
    Same as recursive but returns stack for manual recursion.
    """
    # Same as partition() - reuse that function
    pass


def quick_sort_iterative(arr):
    """
    Iterative quick sort using explicit stack.
    Avoids recursion stack overflow for large arrays.

    Args:
        arr: list to sort
    """
    # TODO: Initialize stack with full array bounds
    #     stack = [(0, len(arr) - 1)]

    # TODO: Process stack
    #     while stack:
    #         low, high = stack.pop()
    #
    #         if low < high:
    #             # Partition array
    #             pivot_idx = partition(arr, low, high)
    #
    #             # Push left partition
    #             stack.append((low, pivot_idx - 1))
    #
    #             # Push right partition
    #             stack.append((pivot_idx + 1, high))

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Standard quick sort
    arr1 = [38, 27, 43, 3, 9, 82, 10]
    quick_sort(arr1)
    assert arr1 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 1: Standard quick sort")

    # Test 2: Hoare partition
    arr2 = [38, 27, 43, 3, 9, 82, 10]
    quick_sort_hoare(arr2)
    assert arr2 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 2: Hoare partition")

    # Test 3: Randomized quick sort
    arr3 = [38, 27, 43, 3, 9, 82, 10]
    quick_sort_randomized(arr3)
    assert arr3 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 3: Randomized quick sort")

    # Test 4: Quick Select - find 3rd smallest (0-indexed)
    arr4 = [7, 10, 4, 3, 20, 15]
    result = quick_select(arr4.copy(), 2)  # 3rd smallest
    assert result == 7  # Sorted: [3, 4, 7, 10, 15, 20]
    print("✓ Test 4: Quick Select → 3rd smallest = 7")

    # Test 5: Find kth largest
    arr5 = [3, 2, 1, 5, 6, 4]
    assert find_kth_largest(arr5, 2) == 5  # 2nd largest
    print("✓ Test 5: Find 2nd largest → 5")

    # Test 6: 3-way partition with duplicates
    arr6 = [3, 5, 2, 5, 1, 5, 4, 5]
    quick_sort_3way(arr6)
    assert arr6 == [1, 2, 3, 4, 5, 5, 5, 5]
    print("✓ Test 6: 3-way partition → handles duplicates")

    # Test 7: Top k elements
    arr7 = [3, 2, 1, 5, 6, 4]
    top_k = top_k_elements_sorted(arr7, 2)
    assert top_k == [6, 5]
    print("✓ Test 7: Top 2 largest → [6, 5]")

    # Test 8: Iterative quick sort
    arr8 = [38, 27, 43, 3, 9, 82, 10]
    quick_sort_iterative(arr8)
    assert arr8 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 8: Iterative quick sort")

    # Test 9: Empty array
    arr9 = []
    quick_sort(arr9)
    assert arr9 == []
    print("✓ Test 9: Empty array")

    # Test 10: Single element
    arr10 = [5]
    quick_sort(arr10)
    assert arr10 == [5]
    print("✓ Test 10: Single element")

    # Test 11: Already sorted
    arr11 = [1, 2, 3, 4, 5]
    quick_sort(arr11)
    assert arr11 == [1, 2, 3, 4, 5]
    print("✓ Test 11: Already sorted")

    # Test 12: Reverse sorted
    arr12 = [5, 4, 3, 2, 1]
    quick_sort(arr12)
    assert arr12 == [1, 2, 3, 4, 5]
    print("✓ Test 12: Reverse sorted")

    # Test 13: All duplicates
    arr13 = [5, 5, 5, 5, 5]
    quick_sort(arr13)
    assert arr13 == [5, 5, 5, 5, 5]
    print("✓ Test 13: All duplicates")

    # Test 14: Two elements
    arr14 = [3, 1]
    quick_sort(arr14)
    assert arr14 == [1, 3]
    print("✓ Test 14: Two elements")

    # Test 15: Negative numbers
    arr15 = [-5, 2, -3, 0, 4, -1]
    quick_sort(arr15)
    assert arr15 == [-5, -3, -1, 0, 2, 4]
    print("✓ Test 15: Negative numbers")

    # Test 16: Large array
    import random
    arr16 = [random.randint(-100, 100) for _ in range(1000)]
    expected = sorted(arr16.copy())
    quick_sort(arr16)
    assert arr16 == expected
    print("✓ Test 16: Large array (1000 elements)")

    # Test 17: Quick Select edge cases
    arr17 = [1]
    assert quick_select(arr17, 0) == 1
    print("✓ Test 17: Quick Select single element")

    # Test 18: Top k larger than array
    arr18 = [1, 2, 3]
    top_k = top_k_elements(arr18, 5)
    assert len(top_k) == 3  # Returns all elements
    print("✓ Test 18: Top k with k > n")

    print("\nAll tests passed! 🎉")
