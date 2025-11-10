"""
Two Pointers Template - Practice File

TODO: Implement two pointers algorithms
- Opposite direction (converging pointers)
- Same direction (fast & slow)
- Sliding window (fixed and variable)
- 3Sum and 4Sum patterns
"""


def two_sum_sorted(arr, target):
    """
    Find pair that sums to target in sorted array.

    Args:
        arr: sorted list of integers
        target: target sum

    Returns:
        [left_index, right_index] or None if not found
    """
    # TODO: Initialize two pointers
    #     left, right = 0, len(arr) - 1

    # TODO: Loop while pointers haven't crossed
    #     while left < right:
    #         current_sum = arr[left] + arr[right]
    #
    #         if current_sum == target:
    #             return [left, right]
    #         elif current_sum < target:
    #             left += 1  # Need larger sum
    #         else:
    #             right -= 1  # Need smaller sum

    # TODO: Return None if no pair found
    #     return None

    pass


def is_palindrome(s):
    """
    Check if string is palindrome.

    Args:
        s: string to check

    Returns:
        True if palindrome, False otherwise
    """
    # TODO: Initialize pointers at both ends
    #     left, right = 0, len(s) - 1

    # TODO: Compare characters while moving toward center
    #     while left < right:
    #         if s[left] != s[right]:
    #             return False
    #         left += 1
    #         right -= 1

    # TODO: Return True if all characters match
    #     return True

    pass


def is_palindrome_alphanumeric(s):
    """
    Check if string is palindrome, ignoring non-alphanumeric characters.
    Example: "A man, a plan, a canal: Panama" → True

    Args:
        s: string to check

    Returns:
        True if palindrome, False otherwise
    """
    # TODO: Initialize pointers
    #     left, right = 0, len(s) - 1

    # TODO: Skip non-alphanumeric from left
    #     while left < right:
    #         while left < right and not s[left].isalnum():
    #             left += 1

    # TODO: Skip non-alphanumeric from right
    #         while left < right and not s[right].isalnum():
    #             right -= 1

    # TODO: Compare (case-insensitive)
    #         if s[left].lower() != s[right].lower():
    #             return False
    #
    #         left += 1
    #         right -= 1

    # TODO: Return True if palindrome
    #     return True

    pass


def reverse_array(arr):
    """
    Reverse array in-place.

    Args:
        arr: list to reverse

    Returns:
        reversed list (same as arr, modified in-place)
    """
    # TODO: Initialize pointers at both ends
    #     left, right = 0, len(arr) - 1

    # TODO: Swap elements while moving toward center
    #     while left < right:
    #         arr[left], arr[right] = arr[right], arr[left]
    #         left += 1
    #         right -= 1

    # TODO: Return modified array
    #     return arr

    pass


def remove_duplicates(nums):
    """
    Remove duplicates from sorted array in-place.

    Args:
        nums: sorted list of integers

    Returns:
        length of array with unique elements
    """
    # TODO: Handle empty array
    #     if not nums:
    #         return 0

    # TODO: Initialize slow pointer (position for next unique element)
    #     slow = 0

    # TODO: Fast pointer scans through array
    #     for fast in range(1, len(nums)):
    #         # Found new unique element
    #         if nums[fast] != nums[slow]:
    #             slow += 1
    #             nums[slow] = nums[fast]

    # TODO: Return length of unique elements
    #     return slow + 1

    pass


def move_zeros(nums):
    """
    Move all zeros to end, maintain relative order of non-zeros.

    Args:
        nums: list of integers

    Returns:
        None (modifies nums in-place)
    """
    # TODO: Initialize slow pointer (position for next non-zero)
    #     slow = 0

    # TODO: Fast pointer scans for non-zero elements
    #     for fast in range(len(nums)):
    #         if nums[fast] != 0:
    #             # Swap non-zero to slow position
    #             nums[slow], nums[fast] = nums[fast], nums[slow]
    #             slow += 1

    pass


def partition_array(nums, pivot):
    """
    Partition array: elements < pivot on left, >= pivot on right.

    Args:
        nums: list of integers
        pivot: partition value

    Returns:
        index where >= pivot starts
    """
    # TODO: Initialize left pointer (position for next element < pivot)
    #     left = 0

    # TODO: Scan through array
    #     for right in range(len(nums)):
    #         if nums[right] < pivot:
    #             nums[left], nums[right] = nums[right], nums[left]
    #             left += 1

    # TODO: Return partition index
    #     return left

    pass


def max_sum_subarray_k(arr, k):
    """
    Find maximum sum of subarray of size k (fixed window).

    Args:
        arr: list of integers
        k: window size

    Returns:
        maximum sum of size k subarray
    """
    # TODO: Handle edge case
    #     if len(arr) < k:
    #         return None

    # TODO: Calculate sum of first window
    #     window_sum = sum(arr[:k])
    #     max_sum = window_sum

    # TODO: Slide window
    #     for right in range(k, len(arr)):
    #         # Add new element, remove left element
    #         window_sum += arr[right] - arr[right - k]
    #         max_sum = max(max_sum, window_sum)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def longest_substring_k_distinct(s, k):
    """
    Longest substring with at most k distinct characters (variable window).

    Args:
        s: string
        k: maximum number of distinct characters

    Returns:
        length of longest valid substring
    """
    # TODO: Import defaultdict
    #     from collections import defaultdict

    # TODO: Initialize variables
    #     char_count = defaultdict(int)
    #     left = 0
    #     max_length = 0

    # TODO: Expand window with right pointer
    #     for right in range(len(s)):
    #         # Add character to window
    #         char_count[s[right]] += 1
    #
    #         # Contract window if too many distinct chars
    #         while len(char_count) > k:
    #             char_count[s[left]] -= 1
    #             if char_count[s[left]] == 0:
    #                 del char_count[s[left]]
    #             left += 1
    #
    #         # Update max length
    #         max_length = max(max_length, right - left + 1)

    # TODO: Return maximum length
    #     return max_length

    pass


def three_sum(nums):
    """
    Find all unique triplets that sum to zero.

    Args:
        nums: list of integers

    Returns:
        list of triplets [a, b, c] where a + b + c = 0
    """
    # TODO: Sort array first
    #     nums.sort()
    #     result = []

    # TODO: Fix first element, use two pointers for remaining two
    #     for i in range(len(nums) - 2):
    #         # Skip duplicates for first element
    #         if i > 0 and nums[i] == nums[i - 1]:
    #             continue
    #
    #         # Two pointers for remaining elements
    #         left, right = i + 1, len(nums) - 1
    #         target = -nums[i]
    #
    #         while left < right:
    #             current_sum = nums[left] + nums[right]
    #
    #             if current_sum == target:
    #                 result.append([nums[i], nums[left], nums[right]])
    #
    #                 # Skip duplicates
    #                 while left < right and nums[left] == nums[left + 1]:
    #                     left += 1
    #                 while left < right and nums[right] == nums[right - 1]:
    #                     right -= 1
    #
    #                 left += 1
    #                 right -= 1
    #             elif current_sum < target:
    #                 left += 1
    #             else:
    #                 right -= 1

    # TODO: Return result
    #     return result

    pass


def three_sum_closest(nums, target):
    """
    Find three integers whose sum is closest to target.

    Args:
        nums: list of integers
        target: target sum

    Returns:
        sum of three integers closest to target
    """
    # TODO: Sort array
    #     nums.sort()
    #     closest_sum = float('inf')

    # TODO: Fix first element, use two pointers
    #     for i in range(len(nums) - 2):
    #         left, right = i + 1, len(nums) - 1
    #
    #         while left < right:
    #             current_sum = nums[i] + nums[left] + nums[right]
    #
    #             # Update closest if this is better
    #             if abs(target - current_sum) < abs(target - closest_sum):
    #                 closest_sum = current_sum
    #
    #             # Move pointers
    #             if current_sum < target:
    #                 left += 1
    #             elif current_sum > target:
    #                 right -= 1
    #             else:
    #                 return current_sum  # Exact match

    # TODO: Return closest sum
    #     return closest_sum

    pass


def container_with_most_water(heights):
    """
    Find two lines that together with x-axis form container with most water.

    Args:
        heights: list of integers representing line heights

    Returns:
        maximum area of water that can be contained
    """
    # TODO: Initialize pointers and max area
    #     left, right = 0, len(heights) - 1
    #     max_area = 0

    # TODO: Calculate area for each pair
    #     while left < right:
    #         # Area = width × min(left_height, right_height)
    #         width = right - left
    #         height = min(heights[left], heights[right])
    #         area = width * height
    #         max_area = max(max_area, area)
    #
    #         # Move pointer with smaller height (limiting factor)
    #         if heights[left] < heights[right]:
    #             left += 1
    #         else:
    #             right -= 1

    # TODO: Return maximum area
    #     return max_area

    pass


def trapping_rain_water(heights):
    """
    Calculate how much water can be trapped after raining.

    Args:
        heights: list of non-negative integers representing elevation map

    Returns:
        total units of water that can be trapped
    """
    # TODO: Handle edge cases
    #     if not heights or len(heights) < 3:
    #         return 0

    # TODO: Initialize pointers and max heights
    #     left, right = 0, len(heights) - 1
    #     left_max = right_max = 0
    #     water = 0

    # TODO: Process from both ends
    #     while left < right:
    #         if heights[left] < heights[right]:
    #             # Process left side
    #             if heights[left] >= left_max:
    #                 left_max = heights[left]
    #             else:
    #                 water += left_max - heights[left]
    #             left += 1
    #         else:
    #             # Process right side
    #             if heights[right] >= right_max:
    #                 right_max = heights[right]
    #             else:
    #                 water += right_max - heights[right]
    #             right -= 1

    # TODO: Return total water
    #     return water

    pass


def sort_colors(nums):
    """
    Sort array with values 0, 1, 2 in-place (Dutch National Flag).

    Args:
        nums: list containing only 0, 1, 2

    Returns:
        None (sorts in-place)
    """
    # TODO: Initialize three pointers
    #     low = 0      # Position for next 0
    #     mid = 0      # Current element to process
    #     high = len(nums) - 1  # Position for next 2

    # TODO: Process elements
    #     while mid <= high:
    #         if nums[mid] == 0:
    #             nums[low], nums[mid] = nums[mid], nums[low]
    #             low += 1
    #             mid += 1
    #         elif nums[mid] == 1:
    #             mid += 1
    #         else:  # nums[mid] == 2
    #             nums[mid], nums[high] = nums[high], nums[mid]
    #             high -= 1

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Two Sum Sorted
    arr1 = [2, 7, 11, 15]
    result1 = two_sum_sorted(arr1, 9)
    assert result1 == [0, 1]
    print("✓ Test 1: Two Sum Sorted → [0, 1]")

    # Test 2: Is Palindrome
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False
    print("✓ Test 2: Is Palindrome")

    # Test 3: Is Palindrome (skip non-alphanumeric)
    assert is_palindrome_alphanumeric("A man, a plan, a canal: Panama") == True
    assert is_palindrome_alphanumeric("race a car") == False
    print("✓ Test 3: Is Palindrome (alphanumeric)")

    # Test 4: Reverse Array
    arr4 = [1, 2, 3, 4, 5]
    reverse_array(arr4)
    assert arr4 == [5, 4, 3, 2, 1]
    print("✓ Test 4: Reverse Array → [5, 4, 3, 2, 1]")

    # Test 5: Remove Duplicates
    arr5 = [1, 1, 2, 2, 3, 4, 4, 5]
    length5 = remove_duplicates(arr5)
    assert length5 == 5
    assert arr5[:length5] == [1, 2, 3, 4, 5]
    print("✓ Test 5: Remove Duplicates → length 5")

    # Test 6: Move Zeros
    arr6 = [0, 1, 0, 3, 12]
    move_zeros(arr6)
    assert arr6 == [1, 3, 12, 0, 0]
    print("✓ Test 6: Move Zeros → [1, 3, 12, 0, 0]")

    # Test 7: Partition Array
    arr7 = [3, 1, 4, 1, 5, 9, 2, 6]
    pivot_idx = partition_array(arr7, 5)
    assert all(arr7[i] < 5 for i in range(pivot_idx))
    assert all(arr7[i] >= 5 for i in range(pivot_idx, len(arr7)))
    print("✓ Test 7: Partition Array (pivot=5)")

    # Test 8: Max Sum Subarray K
    arr8 = [2, 1, 5, 1, 3, 2]
    assert max_sum_subarray_k(arr8, 3) == 9  # [5, 1, 3]
    print("✓ Test 8: Max Sum Subarray K → 9")

    # Test 9: Longest Substring K Distinct
    assert longest_substring_k_distinct("eceba", 2) == 3  # "ece"
    print("✓ Test 9: Longest Substring K Distinct → 3")

    # Test 10: Three Sum
    arr10 = [-1, 0, 1, 2, -1, -4]
    result10 = three_sum(arr10)
    expected10 = [[-1, -1, 2], [-1, 0, 1]]
    assert sorted(result10) == sorted(expected10)
    print("✓ Test 10: Three Sum → [[-1,-1,2], [-1,0,1]]")

    # Test 11: Three Sum Closest
    arr11 = [-1, 2, 1, -4]
    assert three_sum_closest(arr11, 1) == 2  # -1 + 2 + 1 = 2
    print("✓ Test 11: Three Sum Closest → 2")

    # Test 12: Container With Most Water
    heights12 = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    assert container_with_most_water(heights12) == 49  # 7 × 7 = 49
    print("✓ Test 12: Container With Most Water → 49")

    # Test 13: Trapping Rain Water
    heights13 = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    assert trapping_rain_water(heights13) == 6
    print("✓ Test 13: Trapping Rain Water → 6 units")

    # Test 14: Sort Colors
    arr14 = [2, 0, 2, 1, 1, 0]
    sort_colors(arr14)
    assert arr14 == [0, 0, 1, 1, 2, 2]
    print("✓ Test 14: Sort Colors → [0, 0, 1, 1, 2, 2]")

    # Test 15: Empty array
    assert remove_duplicates([]) == 0
    print("✓ Test 15: Empty array")

    # Test 16: Single element
    assert is_palindrome("a") == True
    print("✓ Test 16: Single element palindrome")

    # Test 17: Two elements
    arr17 = [1, 2]
    reverse_array(arr17)
    assert arr17 == [2, 1]
    print("✓ Test 17: Two elements reverse")

    print("\nAll tests passed! 🎉")
