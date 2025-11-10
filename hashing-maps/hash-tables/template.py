"""
Hash Tables Template - Practice File

TODO: Implement hash table algorithms
- Frequency counter patterns
- Complement/pair finding (Two Sum)
- Grouping/anagrams
- Sliding window + hash table
- Index/position tracking
- First unique/non-repeating character
- Longest substring patterns
"""


def two_sum(nums, target):
    """
    Find two numbers that sum to target.

    Args:
        nums: list of integers
        target: target sum

    Returns:
        list of two indices, or None if not found
    """
    # TODO: Use hash map to store complements
    #     seen = {}
    #     for i, num in enumerate(nums):
    #         complement = target - num
    #         if complement in seen:
    #             return [seen[complement], i]
    #         seen[num] = i
    #     return None

    pass


def contains_duplicate(nums):
    """
    Check if array contains duplicates.

    Args:
        nums: list of integers

    Returns:
        True if duplicates exist, False otherwise
    """
    # TODO: Use set to track seen elements
    #     seen = set()
    #     for num in nums:
    #         if num in seen:
    #             return True
    #         seen.add(num)
    #     return False

    pass


def frequency_counter(arr):
    """
    Count frequency of each element.

    Args:
        arr: list of elements

    Returns:
        dict mapping element to frequency
    """
    # TODO: Use dict to count occurrences
    #     freq = {}
    #     for element in arr:
    #         freq[element] = freq.get(element, 0) + 1
    #     return freq

    # TODO: Or use Counter from collections
    #     from collections import Counter
    #     return Counter(arr)

    pass


def find_most_frequent(arr):
    """
    Find the most frequent element.

    Args:
        arr: list of elements

    Returns:
        most frequent element
    """
    # TODO: Count frequencies and find max
    #     freq = {}
    #     max_count = 0
    #     max_element = None
    #
    #     for element in arr:
    #         freq[element] = freq.get(element, 0) + 1
    #         if freq[element] > max_count:
    #             max_count = freq[element]
    #             max_element = element
    #
    #     return max_element

    pass


def group_anagrams(words):
    """
    Group words that are anagrams of each other.

    Args:
        words: list of strings

    Returns:
        list of grouped anagrams
    """
    # TODO: Use sorted string as key
    #     from collections import defaultdict
    #
    #     groups = defaultdict(list)
    #     for word in words:
    #         # Use sorted characters as canonical form
    #         key = ''.join(sorted(word))
    #         groups[key].append(word)
    #
    #     return list(groups.values())

    pass


def is_isomorphic(s, t):
    """
    Check if two strings are isomorphic.
    Example: "egg" and "add" are isomorphic (e->a, g->d)

    Args:
        s: first string
        t: second string

    Returns:
        True if isomorphic, False otherwise
    """
    # TODO: Use two hash maps for bidirectional mapping
    #     if len(s) != len(t):
    #         return False
    #
    #     s_to_t = {}
    #     t_to_s = {}
    #
    #     for char_s, char_t in zip(s, t):
    #         # Check s -> t mapping
    #         if char_s in s_to_t:
    #             if s_to_t[char_s] != char_t:
    #                 return False
    #         else:
    #             s_to_t[char_s] = char_t
    #
    #         # Check t -> s mapping
    #         if char_t in t_to_s:
    #             if t_to_s[char_t] != char_s:
    #                 return False
    #         else:
    #             t_to_s[char_t] = char_s
    #
    #     return True

    pass


def first_unique_char(s):
    """
    Find first non-repeating character in string.

    Args:
        s: string

    Returns:
        index of first unique character, or -1 if none
    """
    # TODO: Count frequencies, then find first with count 1
    #     from collections import Counter
    #
    #     freq = Counter(s)
    #
    #     for i, char in enumerate(s):
    #         if freq[char] == 1:
    #             return i
    #
    #     return -1

    pass


def longest_substring_without_repeating(s):
    """
    Find length of longest substring without repeating characters.

    Args:
        s: string

    Returns:
        length of longest substring
    """
    # TODO: Sliding window + hash set
    #     char_set = set()
    #     left = 0
    #     max_length = 0
    #
    #     for right in range(len(s)):
    #         # Shrink window until no duplicates
    #         while s[right] in char_set:
    #             char_set.remove(s[left])
    #             left += 1
    #
    #         # Add current character
    #         char_set.add(s[right])
    #         max_length = max(max_length, right - left + 1)
    #
    #     return max_length

    pass


def longest_substring_k_distinct(s, k):
    """
    Find length of longest substring with at most k distinct characters.

    Args:
        s: string
        k: maximum distinct characters allowed

    Returns:
        length of longest valid substring
    """
    # TODO: Sliding window + hash map for character counts
    #     from collections import defaultdict
    #
    #     char_count = defaultdict(int)
    #     left = 0
    #     max_length = 0
    #
    #     for right in range(len(s)):
    #         # Expand window
    #         char_count[s[right]] += 1
    #
    #         # Shrink window if too many distinct characters
    #         while len(char_count) > k:
    #             char_count[s[left]] -= 1
    #             if char_count[s[left]] == 0:
    #                 del char_count[s[left]]
    #             left += 1
    #
    #         max_length = max(max_length, right - left + 1)
    #
    #     return max_length

    pass


def subarray_sum_equals_k(nums, k):
    """
    Count number of continuous subarrays that sum to k.

    Args:
        nums: list of integers
        k: target sum

    Returns:
        count of valid subarrays
    """
    # TODO: Use prefix sum + hash map
    #     from collections import defaultdict
    #
    #     prefix_sum = 0
    #     sum_count = defaultdict(int)
    #     sum_count[0] = 1  # Empty prefix
    #     count = 0
    #
    #     for num in nums:
    #         prefix_sum += num
    #
    #         # Check if (prefix_sum - k) exists
    #         if prefix_sum - k in sum_count:
    #             count += sum_count[prefix_sum - k]
    #
    #         # Add current prefix sum
    #         sum_count[prefix_sum] += 1
    #
    #     return count

    pass


def top_k_frequent(nums, k):
    """
    Find k most frequent elements.

    Args:
        nums: list of integers
        k: number of elements to return

    Returns:
        list of k most frequent elements
    """
    # TODO: Count frequencies and use heap or sorting
    #     from collections import Counter
    #     import heapq
    #
    #     # Count frequencies
    #     freq = Counter(nums)
    #
    #     # Use heap to find k largest
    #     return heapq.nlargest(k, freq.keys(), key=freq.get)

    # TODO: Alternative - bucket sort approach
    #     from collections import Counter
    #
    #     freq = Counter(nums)
    #     # Create buckets where bucket[i] contains elements with frequency i
    #     buckets = [[] for _ in range(len(nums) + 1)]
    #
    #     for num, count in freq.items():
    #         buckets[count].append(num)
    #
    #     # Collect k most frequent from highest buckets
    #     result = []
    #     for i in range(len(buckets) - 1, 0, -1):
    #         for num in buckets[i]:
    #             result.append(num)
    #             if len(result) == k:
    #                 return result
    #
    #     return result

    pass


def find_pairs_with_difference(arr, k):
    """
    Find all unique pairs with difference k.

    Args:
        arr: list of integers
        k: target difference

    Returns:
        list of pairs [a, b] where b - a = k
    """
    # TODO: Use hash set for O(n) solution
    #     num_set = set(arr)
    #     result = []
    #
    #     for num in arr:
    #         # Check if num + k exists
    #         if num + k in num_set:
    #             result.append([num, num + k])
    #
    #     return result

    pass


def longest_consecutive_sequence(nums):
    """
    Find length of longest consecutive sequence.
    Example: [100, 4, 200, 1, 3, 2] → 4 (sequence: 1, 2, 3, 4)

    Args:
        nums: list of integers

    Returns:
        length of longest consecutive sequence
    """
    # TODO: Use hash set for O(n) solution
    #     if not nums:
    #         return 0
    #
    #     num_set = set(nums)
    #     max_length = 0
    #
    #     for num in num_set:
    #         # Only start counting if this is the beginning of a sequence
    #         if num - 1 not in num_set:
    #             current_num = num
    #             current_length = 1
    #
    #             # Count consecutive numbers
    #             while current_num + 1 in num_set:
    #                 current_num += 1
    #                 current_length += 1
    #
    #             max_length = max(max_length, current_length)
    #
    #     return max_length

    pass


def four_sum_count(A, B, C, D):
    """
    Count tuples (i, j, k, l) where A[i] + B[j] + C[k] + D[l] = 0.

    Args:
        A, B, C, D: four lists of integers

    Returns:
        count of valid tuples
    """
    # TODO: Use hash map to split into two pair problems
    #     from collections import defaultdict
    #
    #     # Store sums of A[i] + B[j]
    #     sum_count = defaultdict(int)
    #     for a in A:
    #         for b in B:
    #             sum_count[a + b] += 1
    #
    #     # Count how many times -(C[k] + D[l]) appears
    #     count = 0
    #     for c in C:
    #         for d in D:
    #             target = -(c + d)
    #             if target in sum_count:
    #                 count += sum_count[target]
    #
    #     return count

    pass


def find_all_duplicates(nums):
    """
    Find all elements that appear twice in array where 1 ≤ nums[i] ≤ n.

    Args:
        nums: list of integers in range [1, n]

    Returns:
        list of duplicates
    """
    # TODO: Use hash set to track seen elements
    #     seen = set()
    #     duplicates = []
    #
    #     for num in nums:
    #         if num in seen:
    #             duplicates.append(num)
    #         else:
    #             seen.add(num)
    #
    #     return duplicates

    # TODO: Alternative - O(1) space using array indices as hash
    #     duplicates = []
    #
    #     for num in nums:
    #         index = abs(num) - 1
    #         if nums[index] < 0:
    #             # Already marked as seen
    #             duplicates.append(abs(num))
    #         else:
    #             # Mark as seen by negating
    #             nums[index] = -nums[index]
    #
    #     # Restore original array if needed
    #     for i in range(len(nums)):
    #         nums[i] = abs(nums[i])
    #
    #     return duplicates

    pass


def intersection_of_arrays(nums1, nums2):
    """
    Find intersection of two arrays (unique elements).

    Args:
        nums1: first array
        nums2: second array

    Returns:
        list of intersection elements
    """
    # TODO: Use hash sets
    #     set1 = set(nums1)
    #     set2 = set(nums2)
    #     return list(set1 & set2)  # Set intersection

    # TODO: Alternative - single pass
    #     set1 = set(nums1)
    #     result = set()
    #
    #     for num in nums2:
    #         if num in set1:
    #             result.add(num)
    #
    #     return list(result)

    pass


def valid_sudoku(board):
    """
    Check if 9x9 Sudoku board is valid.

    Args:
        board: 9x9 grid of strings ('1'-'9' or '.')

    Returns:
        True if valid, False otherwise
    """
    # TODO: Use hash sets to track seen numbers in rows, cols, boxes
    #     rows = [set() for _ in range(9)]
    #     cols = [set() for _ in range(9)]
    #     boxes = [set() for _ in range(9)]
    #
    #     for i in range(9):
    #         for j in range(9):
    #             if board[i][j] == '.':
    #                 continue
    #
    #             num = board[i][j]
    #             box_idx = (i // 3) * 3 + (j // 3)
    #
    #             # Check if number already seen
    #             if num in rows[i] or num in cols[j] or num in boxes[box_idx]:
    #                 return False
    #
    #             # Mark as seen
    #             rows[i].add(num)
    #             cols[j].add(num)
    #             boxes[box_idx].add(num)
    #
    #     return True

    pass


def minimum_window_substring(s, t):
    """
    Find minimum window in s that contains all characters in t.

    Args:
        s: source string
        t: target string with required characters

    Returns:
        minimum window substring, or "" if not found
    """
    # TODO: Sliding window + hash map
    #     from collections import Counter, defaultdict
    #
    #     if not s or not t:
    #         return ""
    #
    #     # Count required characters
    #     required = Counter(t)
    #     required_count = len(required)
    #
    #     # Track characters in current window
    #     window = defaultdict(int)
    #     formed = 0  # Number of unique chars with desired frequency
    #
    #     left = 0
    #     min_len = float('inf')
    #     min_left = 0
    #
    #     for right in range(len(s)):
    #         # Expand window
    #         char = s[right]
    #         window[char] += 1
    #
    #         # Check if this character count matches required
    #         if char in required and window[char] == required[char]:
    #             formed += 1
    #
    #         # Contract window while valid
    #         while formed == required_count:
    #             # Update result if this window is smaller
    #             if right - left + 1 < min_len:
    #                 min_len = right - left + 1
    #                 min_left = left
    #
    #             # Remove leftmost character
    #             char = s[left]
    #             window[char] -= 1
    #             if char in required and window[char] < required[char]:
    #                 formed -= 1
    #
    #             left += 1
    #
    #     return "" if min_len == float('inf') else s[min_left:min_left + min_len]

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Two Sum
    nums1 = [2, 7, 11, 15]
    result1 = two_sum(nums1, 9)
    assert result1 == [0, 1]
    print("✓ Test 1: Two Sum → [0, 1]")

    # Test 2: Contains Duplicate
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    print("✓ Test 2: Contains Duplicate")

    # Test 3: Frequency Counter
    arr3 = [1, 2, 2, 3, 3, 3]
    freq3 = frequency_counter(arr3)
    assert freq3 == {1: 1, 2: 2, 3: 3}
    print("✓ Test 3: Frequency Counter → {1:1, 2:2, 3:3}")

    # Test 4: Most Frequent Element
    arr4 = [1, 1, 2, 2, 2, 3]
    assert find_most_frequent(arr4) == 2
    print("✓ Test 4: Most Frequent → 2")

    # Test 5: Group Anagrams
    words5 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups5 = group_anagrams(words5)
    # Sort for comparison
    sorted_groups = [sorted(group) for group in groups5]
    expected = [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    expected_sorted = [sorted(group) for group in expected]
    assert sorted(sorted_groups) == sorted(expected_sorted)
    print("✓ Test 5: Group Anagrams → [[eat,tea,ate], [tan,nat], [bat]]")

    # Test 6: Isomorphic Strings
    assert is_isomorphic("egg", "add") == True
    assert is_isomorphic("foo", "bar") == False
    assert is_isomorphic("paper", "title") == True
    print("✓ Test 6: Isomorphic Strings")

    # Test 7: First Unique Character
    assert first_unique_char("leetcode") == 0  # 'l'
    assert first_unique_char("loveleetcode") == 2  # 'v'
    assert first_unique_char("aabb") == -1
    print("✓ Test 7: First Unique Character")

    # Test 8: Longest Substring Without Repeating
    assert longest_substring_without_repeating("abcabcbb") == 3  # "abc"
    assert longest_substring_without_repeating("bbbbb") == 1  # "b"
    assert longest_substring_without_repeating("pwwkew") == 3  # "wke"
    print("✓ Test 8: Longest Substring Without Repeating")

    # Test 9: Longest Substring K Distinct
    assert longest_substring_k_distinct("eceba", 2) == 3  # "ece"
    assert longest_substring_k_distinct("aa", 1) == 2  # "aa"
    print("✓ Test 9: Longest Substring K Distinct")

    # Test 10: Subarray Sum Equals K
    assert subarray_sum_equals_k([1, 1, 1], 2) == 2  # [1,1] twice
    assert subarray_sum_equals_k([1, 2, 3], 3) == 2  # [1,2] and [3]
    print("✓ Test 10: Subarray Sum Equals K")

    # Test 11: Top K Frequent
    nums11 = [1, 1, 1, 2, 2, 3]
    result11 = top_k_frequent(nums11, 2)
    assert sorted(result11) == [1, 2]
    print("✓ Test 11: Top K Frequent → [1, 2]")

    # Test 12: Find Pairs With Difference
    arr12 = [1, 5, 3, 4, 2]
    pairs12 = find_pairs_with_difference(arr12, 2)
    # Should find [1,3], [3,5], [2,4]
    assert len(pairs12) == 3
    print("✓ Test 12: Find Pairs With Difference K")

    # Test 13: Longest Consecutive Sequence
    assert longest_consecutive_sequence([100, 4, 200, 1, 3, 2]) == 4  # [1,2,3,4]
    assert longest_consecutive_sequence([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    print("✓ Test 13: Longest Consecutive Sequence")

    # Test 14: Four Sum Count
    A = [1, 2]
    B = [-2, -1]
    C = [-1, 2]
    D = [0, 2]
    assert four_sum_count(A, B, C, D) == 2
    print("✓ Test 14: Four Sum Count → 2")

    # Test 15: Find All Duplicates
    nums15 = [4, 3, 2, 7, 8, 2, 3, 1]
    duplicates15 = find_all_duplicates(nums15)
    assert sorted(duplicates15) == [2, 3]
    print("✓ Test 15: Find All Duplicates → [2, 3]")

    # Test 16: Intersection of Arrays
    result16 = intersection_of_arrays([1, 2, 2, 1], [2, 2])
    assert result16 == [2]
    print("✓ Test 16: Intersection → [2]")

    # Test 17: Valid Sudoku
    board17 = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]
    assert valid_sudoku(board17) == True
    print("✓ Test 17: Valid Sudoku → True")

    # Test 18: Minimum Window Substring
    assert minimum_window_substring("ADOBECODEBANC", "ABC") == "BANC"
    assert minimum_window_substring("a", "a") == "a"
    assert minimum_window_substring("a", "aa") == ""
    print("✓ Test 18: Minimum Window Substring → BANC")

    # Test 19: Empty inputs
    assert two_sum([], 0) == None
    assert contains_duplicate([]) == False
    assert frequency_counter([]) == {}
    print("✓ Test 19: Empty inputs")

    # Test 20: Single element
    assert contains_duplicate([1]) == False
    assert first_unique_char("a") == 0
    print("✓ Test 20: Single element")

    print("\nAll tests passed! 🎉")
