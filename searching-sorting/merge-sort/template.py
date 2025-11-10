"""
Merge Sort Template - Practice File

TODO: Implement merge sort algorithms
- Standard merge sort
- In-place merge sort
- Merge sort for linked lists
- Counting inversions
- Merge k sorted arrays
"""


def merge_sort(arr):
    """
    Standard merge sort implementation.

    Args:
        arr: list of integers to sort

    Returns:
        sorted list
    """
    # TODO: Base case - array with 0 or 1 element is already sorted
    #     if len(arr) <= 1:
    #         return arr

    # TODO: Divide - split array in half
    #     mid = len(arr) // 2
    #     left = arr[:mid]
    #     right = arr[mid:]

    # TODO: Conquer - recursively sort each half
    #     left = merge_sort(left)
    #     right = merge_sort(right)

    # TODO: Combine - merge the sorted halves
    #     return merge(left, right)

    pass


def merge(left, right):
    """
    Merge two sorted arrays into one sorted array.

    Args:
        left: sorted list
        right: sorted list

    Returns:
        merged sorted list
    """
    # TODO: Initialize result array and pointers
    #     result = []
    #     i = j = 0

    # TODO: Compare elements from both arrays
    #     while i < len(left) and j < len(right):
    #         if left[i] <= right[j]:  # Use <= for stability
    #             result.append(left[i])
    #             i += 1
    #         else:
    #             result.append(right[j])
    #             j += 1

    # TODO: Add remaining elements
    #     result.extend(left[i:])
    #     result.extend(right[j:])

    # TODO: Return merged result

    pass


def merge_sort_inplace(arr, left, right):
    """
    In-place merge sort (modifies array in-place).

    Args:
        arr: list to sort
        left: start index
        right: end index (inclusive)
    """
    # TODO: Base case
    #     if left >= right:
    #         return

    # TODO: Find middle point
    #     mid = left + (right - left) // 2

    # TODO: Sort left and right halves
    #     merge_sort_inplace(arr, left, mid)
    #     merge_sort_inplace(arr, mid + 1, right)

    # TODO: Merge the sorted halves
    #     merge_inplace(arr, left, mid, right)

    pass


def merge_inplace(arr, left, mid, right):
    """
    Merge two sorted subarrays in-place.

    Args:
        arr: array containing both subarrays
        left: start of left subarray
        mid: end of left subarray
        right: end of right subarray
    """
    # TODO: Create temporary arrays
    #     left_arr = arr[left:mid + 1]
    #     right_arr = arr[mid + 1:right + 1]

    # TODO: Merge back into original array
    #     i = j = 0
    #     k = left
    #
    #     while i < len(left_arr) and j < len(right_arr):
    #         if left_arr[i] <= right_arr[j]:
    #             arr[k] = left_arr[i]
    #             i += 1
    #         else:
    #             arr[k] = right_arr[j]
    #             j += 1
    #         k += 1

    # TODO: Copy remaining elements
    #     while i < len(left_arr):
    #         arr[k] = left_arr[i]
    #         i += 1
    #         k += 1
    #
    #     while j < len(right_arr):
    #         arr[k] = right_arr[j]
    #         j += 1
    #         k += 1

    pass


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_sort_linked_list(head):
    """
    Merge sort for linked list (O(1) extra space!).

    Args:
        head: head of linked list

    Returns:
        head of sorted linked list
    """
    # TODO: Base case - empty or single node
    #     if not head or not head.next:
    #         return head

    # TODO: Find middle using slow/fast pointers
    #     slow, fast = head, head.next
    #     while fast and fast.next:
    #         slow = slow.next
    #         fast = fast.next.next

    # TODO: Split list into two halves
    #     mid = slow.next
    #     slow.next = None

    # TODO: Recursively sort each half
    #     left = merge_sort_linked_list(head)
    #     right = merge_sort_linked_list(mid)

    # TODO: Merge sorted halves
    #     return merge_linked_lists(left, right)

    pass


def merge_linked_lists(l1, l2):
    """
    Merge two sorted linked lists.

    Args:
        l1: head of first sorted list
        l2: head of second sorted list

    Returns:
        head of merged sorted list
    """
    # TODO: Create dummy head
    #     dummy = ListNode(0)
    #     current = dummy

    # TODO: Merge lists
    #     while l1 and l2:
    #         if l1.val <= l2.val:
    #             current.next = l1
    #             l1 = l1.next
    #         else:
    #             current.next = l2
    #             l2 = l2.next
    #         current = current.next

    # TODO: Attach remaining nodes
    #     current.next = l1 if l1 else l2

    # TODO: Return merged list
    #     return dummy.next

    pass


def count_inversions(arr):
    """
    Count inversions in array using merge sort.
    Inversion: i < j but arr[i] > arr[j]

    Args:
        arr: list of integers

    Returns:
        number of inversions
    """
    # TODO: Create helper function for merge and count
    #     def merge_count(arr, temp, left, right):
    #         if left >= right:
    #             return 0
    #
    #         mid = (left + right) // 2
    #         inversions = 0
    #
    #         # Count inversions in left and right halves
    #         inversions += merge_count(arr, temp, left, mid)
    #         inversions += merge_count(arr, temp, mid + 1, right)
    #
    #         # Count inversions while merging
    #         inversions += merge_and_count(arr, temp, left, mid, right)
    #
    #         return inversions

    # TODO: Implement merge_and_count
    #     def merge_and_count(arr, temp, left, mid, right):
    #         i, j, k = left, mid + 1, left
    #         inversions = 0
    #
    #         while i <= mid and j <= right:
    #             if arr[i] <= arr[j]:
    #                 temp[k] = arr[i]
    #                 i += 1
    #             else:
    #                 temp[k] = arr[j]
    #                 inversions += (mid - i + 1)  # Count inversions!
    #                 j += 1
    #             k += 1
    #
    #         # Copy remaining elements
    #         while i <= mid:
    #             temp[k] = arr[i]
    #             i += 1
    #             k += 1
    #
    #         while j <= right:
    #             temp[k] = arr[j]
    #             j += 1
    #             k += 1
    #
    #         # Copy back to original array
    #         for i in range(left, right + 1):
    #             arr[i] = temp[i]
    #
    #         return inversions

    # TODO: Call merge_count
    #     temp = [0] * len(arr)
    #     return merge_count(arr, temp, 0, len(arr) - 1)

    pass


import heapq

def merge_k_sorted_arrays(arrays):
    """
    Merge k sorted arrays using min heap.

    Args:
        arrays: list of sorted arrays

    Returns:
        single sorted array containing all elements
    """
    # TODO: Initialize heap and result
    #     heap = []
    #     result = []

    # TODO: Add first element of each array to heap
    #     for i, arr in enumerate(arrays):
    #         if arr:
    #             heapq.heappush(heap, (arr[0], i, 0))

    # TODO: Extract min and add next element from same array
    #     while heap:
    #         val, array_idx, element_idx = heapq.heappop(heap)
    #         result.append(val)
    #
    #         # Add next element from same array
    #         if element_idx + 1 < len(arrays[array_idx]):
    #             next_val = arrays[array_idx][element_idx + 1]
    #             heapq.heappush(heap, (next_val, array_idx, element_idx + 1))

    # TODO: Return result

    pass


# Helper function to create linked list from array
def create_linked_list(arr):
    """Create linked list from array."""
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# Helper function to convert linked list to array
def linked_list_to_array(head):
    """Convert linked list to array."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# Test your implementation
if __name__ == "__main__":
    # Test 1: Standard merge sort
    arr1 = [38, 27, 43, 3, 9, 82, 10]
    sorted1 = merge_sort(arr1.copy())
    assert sorted1 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 1: Standard merge sort")

    # Test 2: In-place merge sort
    arr2 = [38, 27, 43, 3, 9, 82, 10]
    merge_sort_inplace(arr2, 0, len(arr2) - 1)
    assert arr2 == [3, 9, 10, 27, 38, 43, 82]
    print("✓ Test 2: In-place merge sort")

    # Test 3: Linked list merge sort
    arr3 = [4, 2, 1, 3]
    head3 = create_linked_list(arr3)
    sorted_head3 = merge_sort_linked_list(head3)
    assert linked_list_to_array(sorted_head3) == [1, 2, 3, 4]
    print("✓ Test 3: Linked list merge sort")

    # Test 4: Count inversions
    arr4 = [2, 4, 1, 3, 5]
    inversions = count_inversions(arr4.copy())
    assert inversions == 3  # (2,1), (4,1), (4,3)
    print("✓ Test 4: Count inversions → 3")

    # Test 5: Merge k sorted arrays
    arrays5 = [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]
    merged5 = merge_k_sorted_arrays(arrays5)
    assert merged5 == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("✓ Test 5: Merge k sorted arrays")

    # Test 6: Empty array
    assert merge_sort([]) == []
    print("✓ Test 6: Empty array")

    # Test 7: Single element
    assert merge_sort([5]) == [5]
    print("✓ Test 7: Single element")

    # Test 8: Already sorted
    arr8 = [1, 2, 3, 4, 5]
    assert merge_sort(arr8) == [1, 2, 3, 4, 5]
    print("✓ Test 8: Already sorted")

    # Test 9: Reverse sorted
    arr9 = [5, 4, 3, 2, 1]
    assert merge_sort(arr9) == [1, 2, 3, 4, 5]
    print("✓ Test 9: Reverse sorted")

    # Test 10: Duplicates
    arr10 = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    assert merge_sort(arr10) == [1, 1, 2, 3, 4, 5, 5, 6, 9]
    print("✓ Test 10: Array with duplicates")

    # Test 11: All same elements
    arr11 = [5, 5, 5, 5, 5]
    assert merge_sort(arr11) == [5, 5, 5, 5, 5]
    print("✓ Test 11: All same elements")

    # Test 12: Two elements
    assert merge_sort([3, 1]) == [1, 3]
    print("✓ Test 12: Two elements")

    print("\nAll tests passed! 🎉")
