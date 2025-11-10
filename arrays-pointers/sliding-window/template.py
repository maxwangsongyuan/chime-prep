"""
Sliding Window Template - Practice File

TODO: Implement sliding window algorithms
- Fixed window (constant size)
- Variable window (dynamic size)
- Character frequency tracking
- Minimum window problems
- Maximum window problems
"""


def max_sum_subarray_k(arr, k):
    """
    Find maximum sum of any contiguous subarray of size k.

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

    # TODO: Slide window from position k to end
    #     for i in range(k, len(arr)):
    #         # Remove leftmost element, add rightmost element
    #         window_sum = window_sum - arr[i - k] + arr[i]
    #         max_sum = max(max_sum, window_sum)

    # TODO: Return maximum sum
    #     return max_sum

    pass


def avg_of_subarrays_k(arr, k):
    """
    Find average of all contiguous subarrays of size k.

    Args:
        arr: list of integers
        k: window size

    Returns:
        list of averages
    """
    # TODO: Handle edge case
    #     if len(arr) < k:
    #         return []

    # TODO: Initialize result list and first window sum
    #     result = []
    #     window_sum = sum(arr[:k])
    #     result.append(window_sum / k)

    # TODO: Slide window and calculate averages
    #     for i in range(k, len(arr)):
    #         window_sum = window_sum - arr[i - k] + arr[i]
    #         result.append(window_sum / k)

    # TODO: Return result
    #     return result

    pass


def max_consecutive_ones_k_flips(arr, k):
    """
    Find max consecutive 1s if you can flip at most k 0s to 1s.

    Args:
        arr: list of 0s and 1s
        k: max number of 0s to flip

    Returns:
        length of longest subarray with all 1s after flips
    """
    # TODO: Initialize variables
    #     left = 0
    #     max_length = 0
    #     zeros_count = 0

    # TODO: Expand window with right pointer
    #     for right in range(len(arr)):
    #         # Count zeros in window
    #         if arr[right] == 0:
    #             zeros_count += 1
    #
    #         # Contract window if too many zeros
    #         while zeros_count > k:
    #             if arr[left] == 0:
    #                 zeros_count -= 1
    #             left += 1
    #
    #         # Update max length
    #         max_length = max(max_length, right - left + 1)

    # TODO: Return maximum length
    #     return max_length

    pass


def longest_substring_without_repeating(s):
    """
    Find length of longest substring without repeating characters.

    Args:
        s: string

    Returns:
        length of longest substring
    """
    # TODO: Initialize variables
    #     char_set = set()
    #     left = 0
    #     max_length = 0

    # TODO: Expand window with right pointer
    #     for right in range(len(s)):
    #         # Contract window while duplicate exists
    #         while s[right] in char_set:
    #             char_set.remove(s[left])
    #             left += 1
    #
    #         # Add current character
    #         char_set.add(s[right])
    #
    #         # Update max length
    #         max_length = max(max_length, right - left + 1)

    # TODO: Return maximum length
    #     return max_length

    pass


def longest_substring_k_distinct(s, k):
    """
    Find length of longest substring with at most k distinct characters.

    Args:
        s: string
        k: max number of distinct characters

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


def fruits_into_baskets(fruits):
    """
    Pick maximum fruits from trees with at most 2 types.
    (Same as longest substring with k=2 distinct elements)

    Args:
        fruits: list of integers (fruit types)

    Returns:
        maximum number of fruits that can be collected
    """
    # TODO: Use longest_substring_k_distinct with k=2
    #     from collections import defaultdict
    #
    #     fruit_count = defaultdict(int)
    #     left = 0
    #     max_fruits = 0
    #
    #     for right in range(len(fruits)):
    #         fruit_count[fruits[right]] += 1
    #
    #         while len(fruit_count) > 2:
    #             fruit_count[fruits[left]] -= 1
    #             if fruit_count[fruits[left]] == 0:
    #                 del fruit_count[fruits[left]]
    #             left += 1
    #
    #         max_fruits = max(max_fruits, right - left + 1)
    #
    #     return max_fruits

    pass


def min_size_subarray_sum(target, nums):
    """
    Find minimal length of contiguous subarray with sum >= target.

    Args:
        target: target sum
        nums: list of positive integers

    Returns:
        minimal length, or 0 if no such subarray exists
    """
    # TODO: Initialize variables
    #     left = 0
    #     window_sum = 0
    #     min_length = float('inf')

    # TODO: Expand window with right pointer
    #     for right in range(len(nums)):
    #         # Add current element to window
    #         window_sum += nums[right]
    #
    #         # Contract window while sum >= target
    #         while window_sum >= target:
    #             min_length = min(min_length, right - left + 1)
    #             window_sum -= nums[left]
    #             left += 1

    # TODO: Return result
    #     return min_length if min_length != float('inf') else 0

    pass


def longest_repeating_character_replacement(s, k):
    """
    Find longest substring with same characters after k replacements.

    Args:
        s: string
        k: max number of replacements

    Returns:
        length of longest valid substring
    """
    # TODO: Import Counter
    #     from collections import Counter

    # TODO: Initialize variables
    #     char_count = Counter()
    #     left = 0
    #     max_length = 0
    #     max_freq = 0

    # TODO: Expand window with right pointer
    #     for right in range(len(s)):
    #         # Add character to window
    #         char_count[s[right]] += 1
    #         max_freq = max(max_freq, char_count[s[right]])
    #
    #         # If window size - max_freq > k, need to contract
    #         # (max_freq chars can stay, need to replace others)
    #         if (right - left + 1) - max_freq > k:
    #             char_count[s[left]] -= 1
    #             left += 1
    #
    #         # Update max length
    #         max_length = max(max_length, right - left + 1)

    # TODO: Return maximum length
    #     return max_length

    pass


def min_window_substring(s, t):
    """
    Find minimum window in s that contains all characters of t.

    Args:
        s: source string
        t: target string (characters to find)

    Returns:
        minimum window substring, or empty string if not found
    """
    # TODO: Import Counter
    #     from collections import Counter

    # TODO: Handle edge cases
    #     if not s or not t:
    #         return ""

    # TODO: Count characters in t
    #     t_count = Counter(t)
    #     required = len(t_count)

    # TODO: Initialize variables
    #     left = 0
    #     formed = 0  # Number of unique chars in current window with desired frequency
    #     window_counts = {}
    #
    #     # (window length, left, right)
    #     ans = float('inf'), None, None

    # TODO: Expand window with right pointer
    #     for right in range(len(s)):
    #         char = s[right]
    #         window_counts[char] = window_counts.get(char, 0) + 1
    #
    #         # Check if frequency matches
    #         if char in t_count and window_counts[char] == t_count[char]:
    #             formed += 1
    #
    #         # Contract window while we have all required characters
    #         while left <= right and formed == required:
    #             char = s[left]
    #
    #             # Update result if this window is smaller
    #             if right - left + 1 < ans[0]:
    #                 ans = (right - left + 1, left, right)
    #
    #             # Remove leftmost character
    #             window_counts[char] -= 1
    #             if char in t_count and window_counts[char] < t_count[char]:
    #                 formed -= 1
    #
    #             left += 1

    # TODO: Return result
    #     return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]

    pass


def find_all_anagrams(s, p):
    """
    Find all start indices of p's anagrams in s.

    Args:
        s: source string
        p: pattern string

    Returns:
        list of start indices
    """
    # TODO: Import Counter
    #     from collections import Counter

    # TODO: Handle edge case
    #     if len(p) > len(s):
    #         return []

    # TODO: Count characters in p
    #     p_count = Counter(p)
    #     window_count = Counter()

    # TODO: Initialize variables
    #     result = []
    #     left = 0
    #     right = 0

    # TODO: Build initial window
    #     while right < len(p):
    #         window_count[s[right]] += 1
    #         right += 1

    # TODO: Slide window and check for anagrams
    #     # Check first window
    #     if window_count == p_count:
    #         result.append(left)
    #
    #     # Slide window
    #     while right < len(s):
    #         # Add new character
    #         window_count[s[right]] += 1
    #
    #         # Remove old character
    #         window_count[s[left]] -= 1
    #         if window_count[s[left]] == 0:
    #             del window_count[s[left]]
    #
    #         left += 1
    #         right += 1
    #
    #         # Check if anagram
    #         if window_count == p_count:
    #             result.append(left)

    # TODO: Return result
    #     return result

    pass


def permutation_in_string(s1, s2):
    """
    Check if s2 contains permutation of s1.

    Args:
        s1: pattern string
        s2: source string

    Returns:
        True if s2 contains permutation of s1
    """
    # TODO: Use find_all_anagrams logic
    #     from collections import Counter
    #
    #     if len(s1) > len(s2):
    #         return False
    #
    #     s1_count = Counter(s1)
    #     window_count = Counter()
    #
    #     # Build initial window
    #     for i in range(len(s1)):
    #         window_count[s2[i]] += 1
    #
    #     # Check first window
    #     if window_count == s1_count:
    #         return True
    #
    #     # Slide window
    #     for i in range(len(s1), len(s2)):
    #         # Add new character
    #         window_count[s2[i]] += 1
    #
    #         # Remove old character
    #         left_char = s2[i - len(s1)]
    #         window_count[left_char] -= 1
    #         if window_count[left_char] == 0:
    #             del window_count[left_char]
    #
    #         # Check if permutation
    #         if window_count == s1_count:
    #             return True
    #
    #     return False

    pass


def num_subarrays_product_less_than_k(nums, k):
    """
    Find number of contiguous subarrays where product < k.

    Args:
        nums: list of positive integers
        k: threshold

    Returns:
        count of valid subarrays
    """
    # TODO: Handle edge case
    #     if k <= 1:
    #         return 0

    # TODO: Initialize variables
    #     left = 0
    #     product = 1
    #     count = 0

    # TODO: Expand window with right pointer
    #     for right in range(len(nums)):
    #         # Add current element to product
    #         product *= nums[right]
    #
    #         # Contract window while product >= k
    #         while product >= k:
    #             product //= nums[left]
    #             left += 1
    #
    #         # Add count of subarrays ending at right
    #         # [left...right], [left+1...right], ..., [right]
    #         count += right - left + 1

    # TODO: Return count
    #     return count

    pass


def longest_subarray_ones_after_delete(nums):
    """
    Find longest subarray of 1s after deleting one element.

    Args:
        nums: list of 0s and 1s

    Returns:
        length of longest subarray of 1s after one deletion
    """
    # TODO: Use sliding window with at most 1 zero
    #     left = 0
    #     zeros_count = 0
    #     max_length = 0

    # TODO: Expand window
    #     for right in range(len(nums)):
    #         if nums[right] == 0:
    #             zeros_count += 1
    #
    #         # Contract if more than 1 zero
    #         while zeros_count > 1:
    #             if nums[left] == 0:
    #                 zeros_count -= 1
    #             left += 1
    #
    #         # Update max length
    #         # Subtract 1 because we must delete one element
    #         max_length = max(max_length, right - left)

    # TODO: Return maximum length
    #     return max_length

    pass


def max_vowels_in_substring(s, k):
    """
    Find maximum number of vowels in any substring of length k.

    Args:
        s: string
        k: window size

    Returns:
        maximum number of vowels
    """
    # TODO: Define vowels
    #     vowels = set('aeiouAEIOU')

    # TODO: Count vowels in first window
    #     vowel_count = sum(1 for c in s[:k] if c in vowels)
    #     max_vowels = vowel_count

    # TODO: Slide window
    #     for i in range(k, len(s)):
    #         # Remove left character
    #         if s[i - k] in vowels:
    #             vowel_count -= 1
    #
    #         # Add right character
    #         if s[i] in vowels:
    #             vowel_count += 1
    #
    #         # Update maximum
    #         max_vowels = max(max_vowels, vowel_count)

    # TODO: Return maximum
    #     return max_vowels

    pass


def count_good_substrings(s):
    """
    Count substrings of length 3 with distinct characters.

    Args:
        s: string

    Returns:
        count of good substrings
    """
    # TODO: Handle edge case
    #     if len(s) < 3:
    #         return 0

    # TODO: Initialize count
    #     count = 0

    # TODO: Slide window of size 3
    #     for i in range(len(s) - 2):
    #         window = s[i:i+3]
    #         # Check if all characters are distinct
    #         if len(set(window)) == 3:
    #             count += 1

    # TODO: Return count
    #     return count

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Max sum subarray k
    arr1 = [2, 1, 5, 1, 3, 2]
    assert max_sum_subarray_k(arr1, 3) == 9  # [5, 1, 3]
    print("✓ Test 1: Max sum subarray k=3 → 9")

    # Test 2: Average of subarrays k
    arr2 = [1, 3, 2, 6, -1, 4, 1, 8, 2]
    result2 = avg_of_subarrays_k(arr2, 5)
    expected2 = [2.2, 2.8, 2.4, 3.6, 2.8]
    assert result2 == expected2
    print("✓ Test 2: Averages of k=5 → [2.2, 2.8, 2.4, 3.6, 2.8]")

    # Test 3: Max consecutive ones with k flips
    arr3 = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
    assert max_consecutive_ones_k_flips(arr3, 2) == 6
    print("✓ Test 3: Max consecutive 1s (k=2 flips) → 6")

    # Test 4: Longest substring without repeating
    assert longest_substring_without_repeating("abcabcbb") == 3  # "abc"
    assert longest_substring_without_repeating("bbbbb") == 1  # "b"
    assert longest_substring_without_repeating("pwwkew") == 3  # "wke"
    print("✓ Test 4: Longest substring without repeating")

    # Test 5: Longest substring k distinct
    assert longest_substring_k_distinct("eceba", 2) == 3  # "ece"
    assert longest_substring_k_distinct("aa", 1) == 2  # "aa"
    print("✓ Test 5: Longest substring with k=2 distinct → 3")

    # Test 6: Fruits into baskets
    assert fruits_into_baskets([1, 2, 1]) == 3
    assert fruits_into_baskets([0, 1, 2, 2]) == 3  # [1, 2, 2]
    assert fruits_into_baskets([1, 2, 3, 2, 2]) == 4  # [2, 3, 2, 2]
    print("✓ Test 6: Fruits into baskets (k=2 types)")

    # Test 7: Min size subarray sum
    assert min_size_subarray_sum(7, [2, 3, 1, 2, 4, 3]) == 2  # [4, 3]
    assert min_size_subarray_sum(4, [1, 4, 4]) == 1  # [4]
    assert min_size_subarray_sum(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0  # impossible
    print("✓ Test 7: Min size subarray sum ≥ target")

    # Test 8: Longest repeating character replacement
    assert longest_repeating_character_replacement("ABAB", 2) == 4  # "AAAA" or "BBBB"
    assert longest_repeating_character_replacement("AABABBA", 1) == 4  # "AABA" → "AAAA"
    print("✓ Test 8: Longest repeating char replacement (k=2) → 4")

    # Test 9: Min window substring
    assert min_window_substring("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window_substring("a", "a") == "a"
    assert min_window_substring("a", "aa") == ""
    print("✓ Test 9: Min window substring → 'BANC'")

    # Test 10: Find all anagrams
    result10 = find_all_anagrams("cbaebabacd", "abc")
    assert result10 == [0, 6]  # "cba" at 0, "bac" at 6
    print("✓ Test 10: Find all anagrams → [0, 6]")

    # Test 11: Permutation in string
    assert permutation_in_string("ab", "eidbaooo") == True  # "ba"
    assert permutation_in_string("ab", "eidboaoo") == False
    print("✓ Test 11: Permutation in string")

    # Test 12: Num subarrays product < k
    assert num_subarrays_product_less_than_k([10, 5, 2, 6], 100) == 8
    assert num_subarrays_product_less_than_k([1, 2, 3], 0) == 0
    print("✓ Test 12: Num subarrays product < k → 8")

    # Test 13: Longest subarray of 1s after delete
    assert longest_subarray_ones_after_delete([1, 1, 0, 1]) == 3
    assert longest_subarray_ones_after_delete([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5
    assert longest_subarray_ones_after_delete([1, 1, 1]) == 2  # must delete one
    print("✓ Test 13: Longest subarray 1s after delete")

    # Test 14: Max vowels in substring
    assert max_vowels_in_substring("abciiidef", 3) == 3  # "iii"
    assert max_vowels_in_substring("aeiou", 2) == 2  # "ae", "ei", "io", "ou"
    assert max_vowels_in_substring("leetcode", 3) == 2  # "lee"
    print("✓ Test 14: Max vowels in substring k=3")

    # Test 15: Count good substrings
    assert count_good_substrings("xyzzaz") == 1  # "xyz"
    assert count_good_substrings("aababcabc") == 4  # "aba", "abc", "bca", "abc"
    print("✓ Test 15: Count good substrings (length 3, distinct)")

    # Test 16: Empty array
    assert max_sum_subarray_k([], 3) == None
    print("✓ Test 16: Empty array")

    # Test 17: k > array length
    assert max_sum_subarray_k([1, 2], 3) == None
    print("✓ Test 17: k > array length")

    # Test 18: Single element
    assert longest_substring_without_repeating("a") == 1
    print("✓ Test 18: Single element string")

    # Test 19: All same characters
    assert longest_substring_k_distinct("aaaa", 1) == 4
    print("✓ Test 19: All same characters")

    # Test 20: Negative numbers in sum
    arr20 = [-1, 2, 3]
    assert max_sum_subarray_k(arr20, 2) == 5  # [2, 3]
    print("✓ Test 20: Negative numbers in array")

    print("\nAll tests passed! 🎉")
