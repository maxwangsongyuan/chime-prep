"""
Binary Search Template - Practice File

TODO: Implement binary search algorithms
- Standard binary search
- First/last occurrence
- Insertion position
- Search in rotated array
- Binary search on answer space
"""

def binary_search(arr, target):
    """
    Standard binary search to find target in sorted array.

    Args:
        arr: sorted list of integers
        target: value to find

    Returns:
        index of target, or -1 if not found
    """
    # TODO: Initialize left and right pointers

    # TODO: Implement binary search loop
    #     while left <= right:
    #         calculate mid (avoid overflow!)
    #         if arr[mid] == target: return mid
    #         elif arr[mid] < target: search right half
    #         else: search left half

    # TODO: Return -1 if not found

    pass


def binary_search_first(arr, target):
    """
    Find first (leftmost) occurrence of target in sorted array.

    Args:
        arr: sorted list (may have duplicates)
        target: value to find

    Returns:
        index of first occurrence, or -1 if not found
    """
    # TODO: Initialize left, right, and result

    # TODO: Implement search
    #     while left <= right:
    #         calculate mid
    #         if arr[mid] == target:
    #             store result
    #             continue searching left (right = mid - 1)
    #         elif arr[mid] < target: search right
    #         else: search left

    # TODO: Return result

    pass


def binary_search_last(arr, target):
    """
    Find last (rightmost) occurrence of target in sorted array.

    Args:
        arr: sorted list (may have duplicates)
        target: value to find

    Returns:
        index of last occurrence, or -1 if not found
    """
    # TODO: Initialize left, right, and result

    # TODO: Implement search
    #     while left <= right:
    #         calculate mid
    #         if arr[mid] == target:
    #             store result
    #             continue searching right (left = mid + 1)
    #         elif arr[mid] < target: search right
    #         else: search left

    # TODO: Return result

    pass


def search_insert_position(arr, target):
    """
    Find position to insert target to maintain sorted order.

    Args:
        arr: sorted list
        target: value to insert

    Returns:
        index where target should be inserted
    """
    # TODO: Initialize left and right
    #     left = 0
    #     right = len(arr)  # Note: not len(arr) - 1

    # TODO: Implement insertion position search
    #     while left < right:  # Note: < not <=
    #         calculate mid
    #         if arr[mid] < target:
    #             left = mid + 1
    #         else:
    #             right = mid  # Don't exclude mid

    # TODO: Return left

    pass


def search_rotated_array(arr, target):
    """
    Search for target in rotated sorted array.
    Example: [4,5,6,7,0,1,2] is rotated from [0,1,2,4,5,6,7]

    Args:
        arr: rotated sorted array (no duplicates)
        target: value to find

    Returns:
        index of target, or -1 if not found
    """
    # TODO: Initialize left and right

    # TODO: Implement rotated array search
    #     while left <= right:
    #         calculate mid
    #         if arr[mid] == target: return mid
    #
    #         # Determine which half is sorted
    #         if arr[left] <= arr[mid]:  # Left half is sorted
    #             if arr[left] <= target < arr[mid]:
    #                 search left half
    #             else:
    #                 search right half
    #         else:  # Right half is sorted
    #             if arr[mid] < target <= arr[right]:
    #                 search right half
    #             else:
    #                 search left half

    # TODO: Return -1 if not found

    pass


def find_min_rotated(arr):
    """
    Find minimum element in rotated sorted array.

    Args:
        arr: rotated sorted array

    Returns:
        minimum element
    """
    # TODO: Initialize left and right

    # TODO: Implement min finding
    #     while left < right:
    #         calculate mid
    #         if arr[mid] > arr[right]:
    #             # Min is in right half
    #             left = mid + 1
    #         else:
    #             # Min is in left half (including mid)
    #             right = mid

    # TODO: Return arr[left]

    pass


def binary_search_answer(low, high, condition):
    """
    Binary search on answer space.
    Find minimum value in [low, high] where condition(value) is True.

    Args:
        low: minimum possible answer
        high: maximum possible answer
        condition: function that returns True if value is valid

    Returns:
        minimum valid answer, or -1 if none exists
    """
    # TODO: Initialize result

    # TODO: Binary search on answer
    #     while low <= high:
    #         calculate mid
    #         if condition(mid):
    #             store result
    #             try smaller value (high = mid - 1)
    #         else:
    #             try larger value (low = mid + 1)

    # TODO: Return result

    pass


def find_peak_element(arr):
    """
    Find a peak element in array.
    A peak element is greater than its neighbors.

    Args:
        arr: list of integers

    Returns:
        index of a peak element
    """
    # TODO: Initialize left and right

    # TODO: Implement peak finding
    #     while left < right:
    #         calculate mid
    #         if arr[mid] < arr[mid + 1]:
    #             # Peak is in right half
    #             left = mid + 1
    #         else:
    #             # Peak is in left half (including mid)
    #             right = mid

    # TODO: Return left

    pass


def search_2d_matrix(matrix, target):
    """
    Search for target in 2D matrix where:
    - Each row is sorted left to right
    - First integer of each row > last integer of previous row

    Args:
        matrix: 2D list (m x n)
        target: value to find

    Returns:
        True if target exists, False otherwise
    """
    # TODO: Edge case - empty matrix

    # TODO: Get dimensions

    # TODO: Treat 2D matrix as 1D sorted array
    #     left = 0
    #     right = m * n - 1
    #
    #     while left <= right:
    #         calculate mid
    #         # Convert 1D index to 2D coordinates
    #         row = mid // n
    #         col = mid % n
    #         value = matrix[row][col]
    #
    #         if value == target: return True
    #         elif value < target: search right
    #         else: search left

    # TODO: Return False if not found

    pass


# Test your implementation
if __name__ == "__main__":
    # Test standard binary search
    arr1 = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(arr1, 7) == 3
    assert binary_search(arr1, 2) == -1
    print("✓ Test 1: Standard binary search")

    # Test first occurrence
    arr2 = [1, 2, 2, 2, 3, 4, 5]
    assert binary_search_first(arr2, 2) == 1
    assert binary_search_first(arr2, 6) == -1
    print("✓ Test 2: First occurrence")

    # Test last occurrence
    assert binary_search_last(arr2, 2) == 3
    assert binary_search_last(arr2, 5) == 6
    print("✓ Test 3: Last occurrence")

    # Test insert position
    arr3 = [1, 3, 5, 6]
    assert search_insert_position(arr3, 5) == 2
    assert search_insert_position(arr3, 2) == 1
    assert search_insert_position(arr3, 7) == 4
    assert search_insert_position(arr3, 0) == 0
    print("✓ Test 4: Insert position")

    # Test rotated array
    arr4 = [4, 5, 6, 7, 0, 1, 2]
    assert search_rotated_array(arr4, 0) == 4
    assert search_rotated_array(arr4, 3) == -1
    print("✓ Test 5: Rotated array search")

    # Test find min in rotated array
    arr5 = [4, 5, 6, 7, 0, 1, 2]
    assert find_min_rotated(arr5) == 0
    arr6 = [3, 4, 5, 1, 2]
    assert find_min_rotated(arr6) == 1
    arr7 = [1]
    assert find_min_rotated(arr7) == 1
    print("✓ Test 6: Find min in rotated array")

    # Test binary search on answer space
    # Example: Find minimum value where value^2 >= 50
    def condition(x):
        return x * x >= 50

    result = binary_search_answer(1, 100, condition)
    assert result == 8  # 8^2 = 64 >= 50, 7^2 = 49 < 50
    print("✓ Test 7: Binary search on answer space")

    # Test peak element
    arr8 = [1, 2, 3, 1]
    peak_idx = find_peak_element(arr8)
    assert arr8[peak_idx] == 3
    print("✓ Test 8: Find peak element")

    # Test 2D matrix search
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60]
    ]
    assert search_2d_matrix(matrix, 3) == True
    assert search_2d_matrix(matrix, 13) == False
    print("✓ Test 9: 2D matrix search")

    print("\nAll tests passed! 🎉")
