"""
Prefix Sum Template - Practice File

TODO: Implement prefix sum algorithms
- Basic prefix sum construction and range queries
- Subarray sum problems (count, find, divisible by k)
- 2D prefix sum and range queries
- Difference array for range updates
"""


def build_prefix_sum(arr):
    """
    Build basic prefix sum array.

    Args:
        arr: list of integers

    Returns:
        prefix sum array where prefix[i] = sum(arr[0..i])
    """
    # TODO: Handle empty array
    #     if not arr:
    #         return []

    # TODO: Initialize prefix array
    #     n = len(arr)
    #     prefix = [0] * n

    # TODO: Build prefix sum
    #     prefix[0] = arr[0]
    #     for i in range(1, n):
    #         prefix[i] = prefix[i - 1] + arr[i]

    # TODO: Return prefix array
    #     return prefix

    pass


def build_prefix_sum_padded(arr):
    """
    Build prefix sum with padding (extra 0 at start).
    Simplifies range sum calculation.

    Args:
        arr: list of integers

    Returns:
        padded prefix array where prefix[i] = sum(arr[0..i-1])
    """
    # TODO: Handle empty array
    #     if not arr:
    #         return [0]

    # TODO: Initialize with padding
    #     n = len(arr)
    #     prefix = [0] * (n + 1)

    # TODO: Build prefix sum
    #     for i in range(n):
    #         prefix[i + 1] = prefix[i] + arr[i]

    # TODO: Return padded prefix array
    #     return prefix

    pass


def range_sum(prefix, left, right):
    """
    Get sum of arr[left..right] using basic prefix sum.

    Args:
        prefix: prefix sum array (no padding)
        left: left index (inclusive)
        right: right index (inclusive)

    Returns:
        sum of elements from left to right
    """
    # TODO: Handle left = 0 case
    #     if left == 0:
    #         return prefix[right]

    # TODO: General case
    #     return prefix[right] - prefix[left - 1]

    pass


def range_sum_padded(prefix, left, right):
    """
    Get sum using padded prefix array (no special case needed).

    Args:
        prefix: padded prefix sum array
        left: left index
        right: right index

    Returns:
        sum of elements from left to right
    """
    # TODO: Simple formula (no edge case)
    #     return prefix[right + 1] - prefix[left]

    pass


def count_subarrays_sum_k(arr, k):
    """
    Count subarrays with sum equal to k.

    Args:
        arr: list of integers
        k: target sum

    Returns:
        count of subarrays with sum = k
    """
    # TODO: Import defaultdict
    #     from collections import defaultdict

    # TODO: Initialize hash map and variables
    #     prefix_count = defaultdict(int)
    #     prefix_count[0] = 1  # Empty prefix
    #     current_sum = 0
    #     count = 0

    # TODO: Scan through array
    #     for num in arr:
    #         # Update current sum
    #         current_sum += num
    #
    #         # Check if (current_sum - k) exists
    #         if current_sum - k in prefix_count:
    #             count += prefix_count[current_sum - k]
    #
    #         # Store current prefix sum
    #         prefix_count[current_sum] += 1

    # TODO: Return count
    #     return count

    pass


def subarray_sum_divisible_k(arr, k):
    """
    Count subarrays whose sum is divisible by k.

    Args:
        arr: list of integers
        k: divisor

    Returns:
        count of subarrays with sum divisible by k
    """
    # TODO: Import defaultdict
    #     from collections import defaultdict

    # TODO: Initialize hash map for remainders
    #     remainder_count = defaultdict(int)
    #     remainder_count[0] = 1  # Empty prefix
    #     current_sum = 0
    #     count = 0

    # TODO: Scan through array
    #     for num in arr:
    #         # Update current sum
    #         current_sum += num
    #
    #         # Calculate remainder (handle negatives)
    #         remainder = current_sum % k
    #         if remainder < 0:
    #             remainder += k
    #
    #         # If same remainder seen before, subarrays divisible by k
    #         if remainder in remainder_count:
    #             count += remainder_count[remainder]
    #
    #         # Store remainder
    #         remainder_count[remainder] += 1

    # TODO: Return count
    #     return count

    pass


def find_max_len_subarray_sum_k(arr, k):
    """
    Find maximum length of subarray with sum equal to k.

    Args:
        arr: list of integers
        k: target sum

    Returns:
        maximum length of subarray with sum = k
    """
    # TODO: Initialize hash map (prefix_sum -> first index)
    #     prefix_map = {0: -1}  # Empty prefix at index -1
    #     current_sum = 0
    #     max_len = 0

    # TODO: Scan through array
    #     for i, num in enumerate(arr):
    #         # Update current sum
    #         current_sum += num
    #
    #         # Check if (current_sum - k) exists
    #         if current_sum - k in prefix_map:
    #             # Calculate subarray length
    #             length = i - prefix_map[current_sum - k]
    #             max_len = max(max_len, length)
    #
    #         # Store first occurrence of prefix sum
    #         if current_sum not in prefix_map:
    #             prefix_map[current_sum] = i

    # TODO: Return max length
    #     return max_len

    pass


def continuous_subarray_sum(arr, k):
    """
    Check if array has continuous subarray of size >= 2 with sum multiple of k.

    Args:
        arr: list of integers
        k: divisor

    Returns:
        True if such subarray exists, False otherwise
    """
    # TODO: Handle edge cases
    #     if len(arr) < 2:
    #         return False

    # TODO: Initialize hash map (remainder -> index)
    #     remainder_map = {0: -1}  # Empty prefix
    #     current_sum = 0

    # TODO: Scan through array
    #     for i, num in enumerate(arr):
    #         # Update current sum
    #         current_sum += num
    #
    #         # Calculate remainder
    #         remainder = current_sum % k if k != 0 else current_sum
    #
    #         # Check if remainder seen before
    #         if remainder in remainder_map:
    #             # Check if subarray length >= 2
    #             if i - remainder_map[remainder] >= 2:
    #                 return True
    #         else:
    #             # Store first occurrence
    #             remainder_map[remainder] = i

    # TODO: Return False if not found
    #     return False

    pass


def build_2d_prefix_sum(matrix):
    """
    Build 2D prefix sum matrix with padding.

    Args:
        matrix: 2D list of integers (m x n)

    Returns:
        2D prefix sum array (m+1 x n+1) with padding
    """
    # TODO: Handle empty matrix
    #     if not matrix or not matrix[0]:
    #         return [[]]

    # TODO: Initialize dimensions
    #     m, n = len(matrix), len(matrix[0])

    # TODO: Create padded prefix matrix
    #     prefix = [[0] * (n + 1) for _ in range(m + 1)]

    # TODO: Build 2D prefix sum
    #     for i in range(1, m + 1):
    #         for j in range(1, n + 1):
    #             prefix[i][j] = (matrix[i-1][j-1] +
    #                            prefix[i-1][j] +
    #                            prefix[i][j-1] -
    #                            prefix[i-1][j-1])

    # TODO: Return prefix matrix
    #     return prefix

    pass


def range_sum_2d(prefix, r1, c1, r2, c2):
    """
    Get sum of rectangle from (r1, c1) to (r2, c2) using 2D prefix sum.

    Args:
        prefix: 2D prefix sum array (with padding)
        r1, c1: top-left corner (inclusive)
        r2, c2: bottom-right corner (inclusive)

    Returns:
        sum of rectangle
    """
    # TODO: Apply inclusion-exclusion principle
    #     return (prefix[r2 + 1][c2 + 1] -
    #             prefix[r1][c2 + 1] -
    #             prefix[r2 + 1][c1] +
    #             prefix[r1][c1])

    pass


def build_difference_array(arr):
    """
    Build difference array from original array.

    Args:
        arr: list of integers

    Returns:
        difference array where diff[i] = arr[i] - arr[i-1]
    """
    # TODO: Handle empty array
    #     if not arr:
    #         return []

    # TODO: Initialize difference array
    #     n = len(arr)
    #     diff = [0] * n

    # TODO: Build difference array
    #     diff[0] = arr[0]
    #     for i in range(1, n):
    #         diff[i] = arr[i] - arr[i - 1]

    # TODO: Return difference array
    #     return diff

    pass


def range_update(diff, left, right, val):
    """
    Add val to all elements in range [left, right] using difference array.

    Args:
        diff: difference array (modified in-place)
        left: left index
        right: right index
        val: value to add

    Returns:
        None (modifies diff in-place)
    """
    # TODO: Update difference array
    #     diff[left] += val
    #     if right + 1 < len(diff):
    #         diff[right + 1] -= val

    pass


def reconstruct_from_diff(diff):
    """
    Reconstruct array from difference array using prefix sum.

    Args:
        diff: difference array

    Returns:
        reconstructed original array
    """
    # TODO: Handle empty array
    #     if not diff:
    #         return []

    # TODO: Initialize result array
    #     n = len(diff)
    #     arr = [0] * n

    # TODO: Reconstruct using prefix sum
    #     arr[0] = diff[0]
    #     for i in range(1, n):
    #         arr[i] = arr[i - 1] + diff[i]

    # TODO: Return reconstructed array
    #     return arr

    pass


def car_pooling(trips, capacity):
    """
    Check if car can complete all trips without exceeding capacity.
    Each trip is [numPassengers, from, to].

    Args:
        trips: list of [numPassengers, from, to]
        capacity: maximum capacity

    Returns:
        True if possible, False otherwise
    """
    # TODO: Find maximum location
    #     max_loc = max(trip[2] for trip in trips)

    # TODO: Initialize difference array
    #     diff = [0] * (max_loc + 1)

    # TODO: Apply all trips as range updates
    #     for num, start, end in trips:
    #         diff[start] += num
    #         if end < len(diff):
    #             diff[end] -= num

    # TODO: Reconstruct and check capacity
    #     current = 0
    #     for change in diff:
    #         current += change
    #         if current > capacity:
    #             return False

    # TODO: Return True if all valid
    #     return True

    pass


def corporate_flight_bookings(bookings, n):
    """
    Calculate total seats booked for each flight.
    Each booking is [first, last, seats].

    Args:
        bookings: list of [first, last, seats] (1-indexed)
        n: number of flights

    Returns:
        list of total seats for each flight (1-indexed)
    """
    # TODO: Initialize difference array
    #     diff = [0] * (n + 2)  # Extra padding for 1-indexed

    # TODO: Apply all bookings as range updates
    #     for first, last, seats in bookings:
    #         diff[first] += seats
    #         diff[last + 1] -= seats

    # TODO: Reconstruct to get totals
    #     result = [0] * n
    #     current = 0
    #     for i in range(1, n + 1):
    #         current += diff[i]
    #         result[i - 1] = current

    # TODO: Return result
    #     return result

    pass


def product_except_self(nums):
    """
    Calculate product of array except self (without division).
    Similar to prefix sum concept but with multiplication.

    Args:
        nums: list of integers

    Returns:
        list where result[i] = product of all elements except nums[i]
    """
    # TODO: Initialize result array
    #     n = len(nums)
    #     result = [1] * n

    # TODO: Left pass (prefix products)
    #     left_product = 1
    #     for i in range(n):
    #         result[i] = left_product
    #         left_product *= nums[i]

    # TODO: Right pass (suffix products)
    #     right_product = 1
    #     for i in range(n - 1, -1, -1):
    #         result[i] *= right_product
    #         right_product *= nums[i]

    # TODO: Return result
    #     return result

    pass


def max_sum_two_no_overlap(arr, first_len, second_len):
    """
    Find maximum sum of two non-overlapping subarrays.

    Args:
        arr: list of integers
        first_len: length of first subarray
        second_len: length of second subarray

    Returns:
        maximum sum of two non-overlapping subarrays
    """
    # TODO: Build padded prefix sum
    #     prefix = build_prefix_sum_padded(arr)

    # TODO: Helper function to get range sum
    #     def get_sum(i, j):
    #         return prefix[j] - prefix[i]

    # TODO: Track max sum for first subarray before position i
    #     max_first = 0
    #     max_sum = 0

    # TODO: Try first subarray then second subarray
    #     for i in range(first_len, len(arr) - second_len + 1):
    #         # Update max first subarray ending before i
    #         max_first = max(max_first, get_sum(i - first_len, i))
    #
    #         # Current second subarray sum
    #         second_sum = get_sum(i, i + second_len)
    #
    #         # Update max sum
    #         max_sum = max(max_sum, max_first + second_sum)

    # TODO: Try second subarray then first subarray
    #     max_second = 0
    #     for i in range(second_len, len(arr) - first_len + 1):
    #         max_second = max(max_second, get_sum(i - second_len, i))
    #         first_sum = get_sum(i, i + first_len)
    #         max_sum = max(max_sum, max_second + first_sum)

    # TODO: Return max sum
    #     return max_sum

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Basic prefix sum
    arr1 = [1, 2, 3, 4, 5]
    prefix1 = build_prefix_sum(arr1)
    assert prefix1 == [1, 3, 6, 10, 15]
    print("✓ Test 1: Basic prefix sum → [1, 3, 6, 10, 15]")

    # Test 2: Padded prefix sum
    arr2 = [1, 2, 3, 4, 5]
    prefix2 = build_prefix_sum_padded(arr2)
    assert prefix2 == [0, 1, 3, 6, 10, 15]
    print("✓ Test 2: Padded prefix sum → [0, 1, 3, 6, 10, 15]")

    # Test 3: Range sum (basic)
    prefix3 = [1, 3, 6, 10, 15]
    assert range_sum(prefix3, 1, 3) == 9  # sum(2, 3, 4)
    assert range_sum(prefix3, 0, 2) == 6  # sum(1, 2, 3)
    print("✓ Test 3: Range sum → 9, 6")

    # Test 4: Range sum (padded)
    prefix4 = [0, 1, 3, 6, 10, 15]
    assert range_sum_padded(prefix4, 1, 3) == 9
    assert range_sum_padded(prefix4, 0, 2) == 6
    print("✓ Test 4: Range sum (padded) → 9, 6")

    # Test 5: Count subarrays with sum k
    arr5 = [1, 1, 1]
    assert count_subarrays_sum_k(arr5, 2) == 2  # [1,1] twice
    arr5b = [1, 2, 3]
    assert count_subarrays_sum_k(arr5b, 3) == 2  # [3] and [1,2]
    print("✓ Test 5: Count subarrays sum k → 2, 2")

    # Test 6: Subarray sum divisible by k
    arr6 = [4, 5, 0, -2, -3, 1]
    assert subarray_sum_divisible_k(arr6, 5) == 7
    print("✓ Test 6: Subarray divisible by k → 7")

    # Test 7: Max length subarray with sum k
    arr7 = [1, -1, 5, -2, 3]
    assert find_max_len_subarray_sum_k(arr7, 3) == 4  # [-1, 5, -2, 3]
    print("✓ Test 7: Max length subarray sum k → 4")

    # Test 8: Continuous subarray sum
    arr8 = [23, 2, 4, 6, 7]
    assert continuous_subarray_sum(arr8, 6) == True  # [2, 4]
    arr8b = [23, 2, 6, 4, 7]
    assert continuous_subarray_sum(arr8b, 6) == True  # [23, 2, 6, 4, 7]
    print("✓ Test 8: Continuous subarray sum → True")

    # Test 9: 2D prefix sum
    matrix9 = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5]
    ]
    prefix9 = build_2d_prefix_sum(matrix9)
    assert range_sum_2d(prefix9, 2, 1, 4, 3) == 8  # Sum of submatrix
    assert range_sum_2d(prefix9, 1, 1, 2, 2) == 11  # [6,3] + [2,0]
    print("✓ Test 9: 2D prefix sum → 8, 11")

    # Test 10: Difference array
    arr10 = [1, 3, 5, 7, 9]
    diff10 = build_difference_array(arr10)
    assert diff10 == [1, 2, 2, 2, 2]
    print("✓ Test 10: Difference array → [1, 2, 2, 2, 2]")

    # Test 11: Range update
    diff11 = [1, 2, 2, 2, 2]
    range_update(diff11, 1, 3, 3)  # Add 3 to indices 1-3
    arr11 = reconstruct_from_diff(diff11)
    assert arr11 == [1, 6, 8, 10, 9]  # [1, 3+3, 5+3, 7+3, 9]
    print("✓ Test 11: Range update → [1, 6, 8, 10, 9]")

    # Test 12: Car pooling
    trips12 = [[2, 1, 5], [3, 3, 7]]
    assert car_pooling(trips12, 4) == False  # Exceeds capacity
    trips12b = [[2, 1, 5], [3, 3, 7]]
    assert car_pooling(trips12b, 5) == True
    print("✓ Test 12: Car pooling → False, True")

    # Test 13: Corporate flight bookings
    bookings13 = [[1, 2, 10], [2, 3, 20], [2, 5, 25]]
    result13 = corporate_flight_bookings(bookings13, 5)
    assert result13 == [10, 55, 45, 25, 25]
    print("✓ Test 13: Flight bookings → [10, 55, 45, 25, 25]")

    # Test 14: Product except self
    arr14 = [1, 2, 3, 4]
    assert product_except_self(arr14) == [24, 12, 8, 6]
    print("✓ Test 14: Product except self → [24, 12, 8, 6]")

    # Test 15: Max sum two no overlap
    arr15 = [0, 6, 5, 2, 2, 5, 1, 9, 4]
    assert max_sum_two_no_overlap(arr15, 1, 2) == 20  # [9] + [6,5]
    print("✓ Test 15: Max sum two no overlap → 20")

    # Test 16: Empty array
    assert build_prefix_sum([]) == []
    assert build_prefix_sum_padded([]) == [0]
    print("✓ Test 16: Empty array")

    # Test 17: Single element
    assert build_prefix_sum([5]) == [5]
    assert range_sum([5], 0, 0) == 5
    print("✓ Test 17: Single element")

    # Test 18: Negative numbers
    arr18 = [-1, -2, -3, -4]
    prefix18 = build_prefix_sum(arr18)
    assert prefix18 == [-1, -3, -6, -10]
    print("✓ Test 18: Negative numbers → [-1, -3, -6, -10]")

    # Test 19: Count subarrays with negative sum
    arr19 = [1, -1, 0]
    assert count_subarrays_sum_k(arr19, 0) == 3  # [-1,1], [0], [1,-1,0]
    print("✓ Test 19: Count subarrays (negatives) → 3")

    # Test 20: 2D single cell
    matrix20 = [[5]]
    prefix20 = build_2d_prefix_sum(matrix20)
    assert range_sum_2d(prefix20, 0, 0, 0, 0) == 5
    print("✓ Test 20: 2D single cell → 5")

    print("\nAll tests passed! 🎉")
