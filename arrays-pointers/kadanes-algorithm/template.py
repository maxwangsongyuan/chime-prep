"""
Kadane's Algorithm Template - Practice File

TODO: Implement Kadane's algorithm variants
- Basic maximum subarray sum
- Maximum subarray with indices
- Minimum subarray sum
- Maximum product subarray
- Maximum circular subarray sum
- Best time to buy/sell stock
- Maximum sum rectangle (2D Kadane's)
- Maximum average subarray
"""


def max_subarray(nums):
    """
    Find maximum sum of contiguous subarray.

    Args:
        nums: list of integers

    Returns:
        maximum sum of any contiguous subarray
    """
    # TODO: Handle edge case - empty array
    #     if not nums:
    #         return 0

    # TODO: Initialize variables
    #     max_sum = nums[0]      # Global maximum
    #     current_sum = nums[0]  # Maximum ending at current position

    # TODO: Iterate through array starting from index 1
    #     for i in range(1, len(nums)):
    #         # Key decision: extend current subarray or start new one
    #         current_sum = max(nums[i], current_sum + nums[i])
    #         max_sum = max(max_sum, current_sum)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def max_subarray_with_indices(nums):
    """
    Find maximum sum subarray and return sum with start/end indices.

    Args:
        nums: list of integers

    Returns:
        tuple: (max_sum, start_index, end_index)
    """
    # TODO: Handle edge case
    #     if not nums:
    #         return 0, 0, 0

    # TODO: Initialize tracking variables
    #     max_sum = nums[0]
    #     current_sum = nums[0]
    #     start = 0      # Start of maximum subarray
    #     end = 0        # End of maximum subarray
    #     temp_start = 0 # Temporary start for current subarray

    # TODO: Iterate and track indices
    #     for i in range(1, len(nums)):
    #         # If we start new subarray, update temp_start
    #         if nums[i] > current_sum + nums[i]:
    #             current_sum = nums[i]
    #             temp_start = i
    #         else:
    #             current_sum = current_sum + nums[i]
    #
    #         # Update maximum and actual start/end
    #         if current_sum > max_sum:
    #             max_sum = current_sum
    #             start = temp_start
    #             end = i

    # TODO: Return result
    #     return max_sum, start, end

    pass


def min_subarray(nums):
    """
    Find minimum sum of contiguous subarray.
    Used for circular array maximum sum.

    Args:
        nums: list of integers

    Returns:
        minimum sum of any contiguous subarray
    """
    # TODO: Handle edge case
    #     if not nums:
    #         return 0

    # TODO: Initialize variables (similar to max, but track minimum)
    #     min_sum = nums[0]
    #     current_sum = nums[0]

    # TODO: Iterate through array
    #     for i in range(1, len(nums)):
    #         # Key decision: extend current or start new (choose smaller)
    #         current_sum = min(nums[i], current_sum + nums[i])
    #         min_sum = min(min_sum, current_sum)

    # TODO: Return minimum sum
    #     return min_sum

    pass


def max_product_subarray(nums):
    """
    Find maximum product of contiguous subarray.
    Must track both max AND min (negative × negative = positive).

    Args:
        nums: list of integers

    Returns:
        maximum product of any contiguous subarray
    """
    # TODO: Handle edge case
    #     if not nums:
    #         return 0

    # TODO: Initialize max, min, and result
    #     max_product = nums[0]
    #     current_max = nums[0]
    #     current_min = nums[0]  # Track min because negative × negative = positive!

    # TODO: Iterate through array
    #     for i in range(1, len(nums)):
    #         num = nums[i]
    #
    #         # Calculate all three possibilities
    #         # (num alone, num × current_max, num × current_min)
    #         temp_max = max(num, current_max * num, current_min * num)
    #         temp_min = min(num, current_max * num, current_min * num)
    #
    #         # Update current max and min
    #         current_max = temp_max
    #         current_min = temp_min
    #
    #         # Update global maximum
    #         max_product = max(max_product, current_max)

    # TODO: Return maximum product
    #     return max_product

    pass


def max_circular_subarray(nums):
    """
    Find maximum sum of circular subarray.
    Array is circular (last element connects to first).

    Args:
        nums: list of integers

    Returns:
        maximum sum of circular subarray
    """
    # TODO: Calculate normal maximum (no wrap-around)
    #     max_normal = max_subarray(nums)

    # TODO: Calculate total sum
    #     total_sum = sum(nums)

    # TODO: Calculate minimum subarray sum
    #     min_sum = min_subarray(nums)

    # TODO: Calculate circular maximum (total - minimum)
    #     max_circular = total_sum - min_sum

    # TODO: Handle edge case - all numbers are negative
    #     # If max_circular == 0, all numbers are negative
    #     # In this case, we just return max_normal
    #     if max_circular == 0:
    #         return max_normal

    # TODO: Return maximum of normal and circular
    #     return max(max_normal, max_circular)

    pass


def max_profit(prices):
    """
    Best time to buy and sell stock (LC 121).
    Apply Kadane's to price differences.

    Args:
        prices: list of stock prices

    Returns:
        maximum profit (0 if no profit possible)
    """
    # TODO: Handle edge case
    #     if not prices or len(prices) < 2:
    #         return 0

    # TODO: Initialize tracking variables
    #     max_profit = 0
    #     min_price = prices[0]

    # TODO: Iterate through prices
    #     for price in prices[1:]:
    #         # Calculate profit if we sell at current price
    #         profit = price - min_price
    #         max_profit = max(max_profit, profit)
    #
    #         # Update minimum price seen so far
    #         min_price = min(min_price, price)

    # TODO: Return maximum profit
    #     return max_profit

    pass


def max_profit_kadanes(prices):
    """
    Alternative approach: Transform to differences and apply Kadane's.

    Args:
        prices: list of stock prices

    Returns:
        maximum profit
    """
    # TODO: Handle edge case
    #     if not prices or len(prices) < 2:
    #         return 0

    # TODO: Transform to price differences
    #     # differences[i] = prices[i+1] - prices[i]
    #     differences = [prices[i+1] - prices[i] for i in range(len(prices) - 1)]

    # TODO: Apply Kadane's to differences
    #     max_profit = 0
    #     current_sum = 0
    #
    #     for diff in differences:
    #         current_sum = max(0, current_sum + diff)  # Can't go negative
    #         max_profit = max(max_profit, current_sum)

    # TODO: Return maximum profit
    #     return max_profit

    pass


def max_sum_rectangle(matrix):
    """
    Maximum sum rectangle in 2D matrix (2D Kadane's).

    Args:
        matrix: 2D list of integers

    Returns:
        maximum sum of any rectangle
    """
    # TODO: Handle edge case
    #     if not matrix or not matrix[0]:
    #         return 0

    # TODO: Get dimensions
    #     rows = len(matrix)
    #     cols = len(matrix[0])
    #     max_sum = float('-inf')

    # TODO: Try all pairs of columns (left, right)
    #     for left in range(cols):
    #         # Temp array stores row sums between left and right columns
    #         temp = [0] * rows
    #
    #         for right in range(left, cols):
    #             # Add current column to temp
    #             for i in range(rows):
    #                 temp[i] += matrix[i][right]
    #
    #             # Apply 1D Kadane's to temp array
    #             current_sum = temp[0]
    #             current_max = temp[0]
    #
    #             for i in range(1, rows):
    #                 current_sum = max(temp[i], current_sum + temp[i])
    #                 current_max = max(current_max, current_sum)
    #
    #             # Update global maximum
    #             max_sum = max(max_sum, current_max)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def max_average_subarray(nums, k):
    """
    Maximum average of subarray of size k (related to Kadane's).
    This is actually a sliding window problem, but included for completeness.

    Args:
        nums: list of integers
        k: size of subarray

    Returns:
        maximum average of any subarray of size k
    """
    # TODO: Handle edge case
    #     if not nums or k > len(nums):
    #         return 0.0

    # TODO: Calculate sum of first k elements
    #     window_sum = sum(nums[:k])
    #     max_sum = window_sum

    # TODO: Slide window
    #     for i in range(k, len(nums)):
    #         # Add new element, remove old element
    #         window_sum += nums[i] - nums[i - k]
    #         max_sum = max(max_sum, window_sum)

    # TODO: Return maximum average
    #     return max_sum / k

    pass


def max_subarray_length_k(nums, k):
    """
    Maximum sum of subarray with length at most k.

    Args:
        nums: list of integers
        k: maximum length of subarray

    Returns:
        maximum sum of subarray with length <= k
    """
    # TODO: Handle edge case
    #     if not nums:
    #         return 0

    # TODO: Initialize result
    #     max_sum = float('-inf')

    # TODO: Try all window sizes from 1 to k
    #     for length in range(1, min(k, len(nums)) + 1):
    #         # Calculate sum of first window of this length
    #         window_sum = sum(nums[:length])
    #         max_sum = max(max_sum, window_sum)
    #
    #         # Slide window
    #         for i in range(length, len(nums)):
    #             window_sum += nums[i] - nums[i - length]
    #             max_sum = max(max_sum, window_sum)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def max_subarray_length_at_least_k(nums, k):
    """
    Maximum sum of subarray with length at least k.

    Args:
        nums: list of integers
        k: minimum length of subarray

    Returns:
        maximum sum of subarray with length >= k
    """
    # TODO: Handle edge case
    #     if not nums or k > len(nums):
    #         return float('-inf')

    # TODO: Calculate prefix sums
    #     prefix = [0]
    #     for num in nums:
    #         prefix.append(prefix[-1] + num)

    # TODO: Initialize result and min_prefix
    #     max_sum = float('-inf')
    #     min_prefix = 0

    # TODO: For each position i, consider subarray ending at i
    #     for i in range(k, len(nums) + 1):
    #         # Sum of subarray [j+1, i] = prefix[i] - prefix[j]
    #         # We want length >= k, so j <= i - k
    #
    #         # Update min_prefix from valid positions
    #         if i >= k:
    #             min_prefix = min(min_prefix, prefix[i - k])
    #
    #         # Calculate max sum ending at i with length >= k
    #         max_sum = max(max_sum, prefix[i] - min_prefix)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def count_subarrays_with_sum_k(nums, k):
    """
    Count number of subarrays with sum equal to k.
    Related to Kadane's concept.

    Args:
        nums: list of integers
        k: target sum

    Returns:
        number of subarrays with sum equal to k
    """
    # TODO: Use hash map to track prefix sums
    #     from collections import defaultdict
    #     prefix_sum = 0
    #     count = 0
    #     sum_count = defaultdict(int)
    #     sum_count[0] = 1  # Empty prefix

    # TODO: Iterate through array
    #     for num in nums:
    #         prefix_sum += num
    #
    #         # If (prefix_sum - k) exists, we found subarrays
    #         if (prefix_sum - k) in sum_count:
    #             count += sum_count[prefix_sum - k]
    #
    #         # Add current prefix sum to map
    #         sum_count[prefix_sum] += 1

    # TODO: Return count
    #     return count

    pass


def max_subarray_sum_divisible_by_k(nums, k):
    """
    Maximum sum of subarray whose sum is divisible by k.

    Args:
        nums: list of integers
        k: divisor

    Returns:
        maximum sum divisible by k
    """
    # TODO: Calculate prefix sums modulo k
    #     from collections import defaultdict
    #     prefix_sum = 0
    #     max_sum = float('-inf')
    #     # Track first occurrence of each remainder
    #     remainder_map = {0: -1}  # remainder -> index
    #     remainder_sum = {0: 0}   # remainder -> actual prefix sum

    # TODO: Iterate through array
    #     for i, num in enumerate(nums):
    #         prefix_sum += num
    #         remainder = prefix_sum % k
    #
    #         # If we've seen this remainder before
    #         if remainder in remainder_map:
    #             # Sum from that point to here is divisible by k
    #             subarray_sum = prefix_sum - remainder_sum[remainder]
    #             max_sum = max(max_sum, subarray_sum)
    #         else:
    #             # First time seeing this remainder
    #             remainder_map[remainder] = i
    #             remainder_sum[remainder] = prefix_sum

    # TODO: Return maximum sum
    #     return max_sum if max_sum != float('-inf') else 0

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Basic maximum subarray
    nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    result1 = max_subarray(nums1)
    assert result1 == 6  # [4, -1, 2, 1]
    print("✓ Test 1: Basic maximum subarray → 6")

    # Test 2: All negative
    nums2 = [-3, -2, -5, -1, -4]
    result2 = max_subarray(nums2)
    assert result2 == -1  # [-1]
    print("✓ Test 2: All negative → -1")

    # Test 3: All positive
    nums3 = [1, 2, 3, 4, 5]
    result3 = max_subarray(nums3)
    assert result3 == 15  # [1, 2, 3, 4, 5]
    print("✓ Test 3: All positive → 15")

    # Test 4: Maximum with indices
    nums4 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_sum, start, end = max_subarray_with_indices(nums4)
    assert max_sum == 6
    assert start == 3
    assert end == 6
    print(f"✓ Test 4: Maximum with indices → sum={max_sum}, [{start}, {end}]")

    # Test 5: Minimum subarray
    nums5 = [1, -2, -3, 4, 5, -6]
    result5 = min_subarray(nums5)
    assert result5 == -6  # [-6]
    print("✓ Test 5: Minimum subarray → -6")

    # Test 6: Maximum product
    nums6 = [2, 3, -2, 4]
    result6 = max_product_subarray(nums6)
    assert result6 == 6  # [2, 3]
    print("✓ Test 6: Maximum product → 6")

    # Test 7: Maximum product with negative
    nums7 = [-2, 0, -1]
    result7 = max_product_subarray(nums7)
    assert result7 == 0  # [0]
    print("✓ Test 7: Maximum product with negative → 0")

    # Test 8: Maximum product all negative
    nums8 = [-2, -3, -4]
    result8 = max_product_subarray(nums8)
    assert result8 == 24  # [-2, -3, -4]
    print("✓ Test 8: Maximum product all negative → 24")

    # Test 9: Circular array
    nums9 = [5, -3, 5]
    result9 = max_circular_subarray(nums9)
    assert result9 == 10  # [5, 5] (wraps around)
    print("✓ Test 9: Circular array → 10")

    # Test 10: Circular array (no wrap better)
    nums10 = [-2, -3, -1]
    result10 = max_circular_subarray(nums10)
    assert result10 == -1  # [-1]
    print("✓ Test 10: Circular all negative → -1")

    # Test 11: Stock profit
    prices11 = [7, 1, 5, 3, 6, 4]
    result11 = max_profit(prices11)
    assert result11 == 5  # Buy at 1, sell at 6
    print("✓ Test 11: Stock profit → 5")

    # Test 12: Stock profit (no profit)
    prices12 = [7, 6, 4, 3, 1]
    result12 = max_profit(prices12)
    assert result12 == 0
    print("✓ Test 12: Stock no profit → 0")

    # Test 13: Stock profit (Kadane's approach)
    prices13 = [7, 1, 5, 3, 6, 4]
    result13 = max_profit_kadanes(prices13)
    assert result13 == 5
    print("✓ Test 13: Stock profit (Kadane's) → 5")

    # Test 14: 2D matrix maximum rectangle
    matrix14 = [
        [1, 2, -1, -4, -20],
        [-8, -3, 4, 2, 1],
        [3, 8, 10, 1, 3],
        [-4, -1, 1, 7, -6]
    ]
    result14 = max_sum_rectangle(matrix14)
    assert result14 == 29  # Rectangle from (1,1) to (2,3)
    print("✓ Test 14: 2D maximum rectangle → 29")

    # Test 15: Maximum average subarray
    nums15 = [1, 12, -5, -6, 50, 3]
    result15 = max_average_subarray(nums15, 4)
    assert result15 == 12.75  # [12, -5, -6, 50]
    print("✓ Test 15: Maximum average → 12.75")

    # Test 16: Empty array
    assert max_subarray([]) == 0
    print("✓ Test 16: Empty array → 0")

    # Test 17: Single element
    assert max_subarray([5]) == 5
    print("✓ Test 17: Single element → 5")

    # Test 18: Single negative element
    assert max_subarray([-5]) == -5
    print("✓ Test 18: Single negative → -5")

    # Test 19: Two elements
    nums19 = [1, -2]
    assert max_subarray(nums19) == 1
    print("✓ Test 19: Two elements → 1")

    # Test 20: Alternating positive/negative
    nums20 = [1, -1, 1, -1, 1]
    assert max_subarray(nums20) == 1
    print("✓ Test 20: Alternating → 1")

    # Test 21: Large positive then large negative
    nums21 = [10, -20, 15, -10, 8]
    assert max_subarray(nums21) == 15
    print("✓ Test 21: Large swings → 15")

    # Test 22: Circular with all positive
    nums22 = [1, 2, 3, 4, 5]
    result22 = max_circular_subarray(nums22)
    assert result22 == 15  # Entire array
    print("✓ Test 22: Circular all positive → 15")

    # Test 23: Product with zeros
    nums23 = [2, 3, 0, 4, 5]
    result23 = max_product_subarray(nums23)
    assert result23 == 20  # [4, 5]
    print("✓ Test 23: Product with zeros → 20")

    # Test 24: Count subarrays sum k
    nums24 = [1, 1, 1]
    result24 = count_subarrays_with_sum_k(nums24, 2)
    assert result24 == 2  # [1,1] at indices (0,1) and (1,2)
    print("✓ Test 24: Count subarrays sum=2 → 2")

    # Test 25: Count subarrays with negative
    nums25 = [1, -1, 0]
    result25 = count_subarrays_with_sum_k(nums25, 0)
    assert result25 == 3  # [1,-1], [0], [1,-1,0]
    print("✓ Test 25: Count subarrays sum=0 → 3")

    print("\nAll tests passed! 🎉")
