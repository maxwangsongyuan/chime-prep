"""
Backtracking Template - Practice File

TODO: Implement backtracking algorithms
- Subsets (Power Set)
- Permutations
- Combinations
- Combination Sum
- Palindrome Partitioning
- N-Queens
- Generate Parentheses
- Word Search
"""


def subsets(nums):
    """
    Generate all subsets of nums (Power Set).

    Args:
        nums: list of integers

    Returns:
        list of all subsets (each subset is a list)

    Example: [1,2,3] → [[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]
    """
    # TODO: Initialize result list
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path):
    #         # Every path is a valid subset
    #         result.append(path.copy())
    #
    #         # Try adding each remaining element
    #         for i in range(start, len(nums)):
    #             path.append(nums[i])           # Make choice
    #             backtrack(i + 1, path)         # Explore
    #             path.pop()                     # Undo choice

    # TODO: Start backtracking
    #     backtrack(0, [])
    #     return result

    pass


def subsets_with_duplicates(nums):
    """
    Generate all subsets when nums contains duplicates.

    Args:
        nums: list of integers (may contain duplicates)

    Returns:
        list of all unique subsets

    Example: [1,2,2] → [[], [1], [2], [1,2], [2,2], [1,2,2]]
    """
    # TODO: Sort to group duplicates together
    #     nums.sort()
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path):
    #         result.append(path.copy())
    #
    #         for i in range(start, len(nums)):
    #             # Skip duplicates
    #             if i > start and nums[i] == nums[i - 1]:
    #                 continue
    #
    #             path.append(nums[i])
    #             backtrack(i + 1, path)
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [])
    #     return result

    pass


def permute(nums):
    """
    Generate all permutations of nums.

    Args:
        nums: list of distinct integers

    Returns:
        list of all permutations

    Example: [1,2,3] → [[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]]
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(path, remaining):
    #         # Base case: used all elements
    #         if not remaining:
    #             result.append(path.copy())
    #             return
    #
    #         # Try each remaining element
    #         for i in range(len(remaining)):
    #             path.append(remaining[i])
    #             backtrack(path, remaining[:i] + remaining[i+1:])
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack([], nums)
    #     return result

    pass


def permute_unique(nums):
    """
    Generate all unique permutations when nums contains duplicates.

    Args:
        nums: list of integers (may contain duplicates)

    Returns:
        list of all unique permutations

    Example: [1,1,2] → [[1,1,2], [1,2,1], [2,1,1]]
    """
    # TODO: Sort and track used elements
    #     nums.sort()
    #     result = []
    #     used = [False] * len(nums)

    # TODO: Define backtrack function
    #     def backtrack(path):
    #         if len(path) == len(nums):
    #             result.append(path.copy())
    #             return
    #
    #         for i in range(len(nums)):
    #             # Skip if already used
    #             if used[i]:
    #                 continue
    #
    #             # Skip duplicates: if nums[i] == nums[i-1] and i-1 not used
    #             if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
    #                 continue
    #
    #             path.append(nums[i])
    #             used[i] = True
    #             backtrack(path)
    #             path.pop()
    #             used[i] = False

    # TODO: Start backtracking
    #     backtrack([])
    #     return result

    pass


def combine(n, k):
    """
    Generate all combinations of k numbers from 1 to n.

    Args:
        n: upper bound (inclusive)
        k: size of each combination

    Returns:
        list of all k-combinations

    Example: n=4, k=2 → [[1,2], [1,3], [1,4], [2,3], [2,4], [3,4]]
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path):
    #         # Base case: path has k elements
    #         if len(path) == k:
    #             result.append(path.copy())
    #             return
    #
    #         # Pruning: not enough remaining elements
    #         need = k - len(path)
    #         remain = n - start + 1
    #         if remain < need:
    #             return
    #
    #         # Try each remaining number
    #         for i in range(start, n + 1):
    #             path.append(i)
    #             backtrack(i + 1, path)
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack(1, [])
    #     return result

    pass


def combination_sum(candidates, target):
    """
    Find all combinations that sum to target (can reuse elements).

    Args:
        candidates: list of distinct positive integers
        target: target sum

    Returns:
        list of all valid combinations

    Example: candidates=[2,3,6,7], target=7 → [[2,2,3], [7]]
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path, remaining):
    #         # Base case: found valid combination
    #         if remaining == 0:
    #             result.append(path.copy())
    #             return
    #
    #         # Pruning: remaining < 0
    #         if remaining < 0:
    #             return
    #
    #         # Try each candidate
    #         for i in range(start, len(candidates)):
    #             path.append(candidates[i])
    #             # Can reuse same element: pass i (not i + 1)
    #             backtrack(i, path, remaining - candidates[i])
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [], target)
    #     return result

    pass


def combination_sum2(candidates, target):
    """
    Find all combinations that sum to target (each number used once).

    Args:
        candidates: list of integers (may contain duplicates)
        target: target sum

    Returns:
        list of all unique valid combinations

    Example: candidates=[10,1,2,7,6,1,5], target=8 → [[1,1,6], [1,2,5], [1,7], [2,6]]
    """
    # TODO: Sort to handle duplicates
    #     candidates.sort()
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path, remaining):
    #         if remaining == 0:
    #             result.append(path.copy())
    #             return
    #
    #         if remaining < 0:
    #             return
    #
    #         for i in range(start, len(candidates)):
    #             # Skip duplicates
    #             if i > start and candidates[i] == candidates[i - 1]:
    #                 continue
    #
    #             path.append(candidates[i])
    #             # Each number used once: pass i + 1
    #             backtrack(i + 1, path, remaining - candidates[i])
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [], target)
    #     return result

    pass


def partition_palindromes(s):
    """
    Partition string into palindrome substrings.

    Args:
        s: string to partition

    Returns:
        list of all valid palindrome partitions

    Example: "aab" → [["a","a","b"], ["aa","b"]]
    """
    # TODO: Helper to check palindrome
    #     def is_palindrome(substr):
    #         return substr == substr[::-1]

    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path):
    #         # Base case: processed entire string
    #         if start == len(s):
    #             result.append(path.copy())
    #             return
    #
    #         # Try all possible next substrings
    #         for end in range(start + 1, len(s) + 1):
    #             substr = s[start:end]
    #             if is_palindrome(substr):
    #                 path.append(substr)
    #                 backtrack(end, path)
    #                 path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [])
    #     return result

    pass


def solve_n_queens(n):
    """
    Place N queens on N×N board (no two queens attack each other).

    Args:
        n: board size (n×n)

    Returns:
        list of all valid board configurations

    Example: n=4 → [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
    """
    # TODO: Initialize result and board
    #     result = []
    #     board = [['.'] * n for _ in range(n)]

    # TODO: Track attacked columns and diagonals
    #     cols = set()
    #     diag1 = set()  # row - col
    #     diag2 = set()  # row + col

    # TODO: Define backtrack function
    #     def backtrack(row):
    #         # Base case: placed all queens
    #         if row == n:
    #             result.append([''.join(row) for row in board])
    #             return
    #
    #         # Try placing queen in each column
    #         for col in range(n):
    #             # Check if position is attacked
    #             if (col in cols or
    #                 (row - col) in diag1 or
    #                 (row + col) in diag2):
    #                 continue
    #
    #             # Make choice: place queen
    #             board[row][col] = 'Q'
    #             cols.add(col)
    #             diag1.add(row - col)
    #             diag2.add(row + col)
    #
    #             # Explore: move to next row
    #             backtrack(row + 1)
    #
    #             # Undo choice: remove queen
    #             board[row][col] = '.'
    #             cols.remove(col)
    #             diag1.remove(row - col)
    #             diag2.remove(row + col)

    # TODO: Start backtracking
    #     backtrack(0)
    #     return result

    pass


def generate_parentheses(n):
    """
    Generate all combinations of well-formed parentheses.

    Args:
        n: number of pairs of parentheses

    Returns:
        list of all valid combinations

    Example: n=3 → ["((()))","(()())","(())()","()(())","()()()"]
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(path, open_count, close_count):
    #         # Base case: used all parentheses
    #         if len(path) == 2 * n:
    #             result.append(''.join(path))
    #             return
    #
    #         # Try adding '(' if we haven't used all
    #         if open_count < n:
    #             path.append('(')
    #             backtrack(path, open_count + 1, close_count)
    #             path.pop()
    #
    #         # Try adding ')' if it won't create invalid combo
    #         if close_count < open_count:
    #             path.append(')')
    #             backtrack(path, open_count, close_count + 1)
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack([], 0, 0)
    #     return result

    pass


def word_search(board, word):
    """
    Search for word in 2D board (can move up/down/left/right).

    Args:
        board: 2D grid of characters
        word: word to search for

    Returns:
        True if word exists, False otherwise

    Example:
    board = [['A','B','C','E'],
             ['S','F','C','S'],
             ['A','D','E','E']]
    word = "ABCCED" → True
    """
    # TODO: Handle edge cases
    #     if not board or not board[0]:
    #         return False

    # TODO: Get dimensions
    #     rows, cols = len(board), len(board[0])

    # TODO: Define backtrack function
    #     def backtrack(row, col, index):
    #         # Base case: found entire word
    #         if index == len(word):
    #             return True
    #
    #         # Check boundaries
    #         if (row < 0 or row >= rows or
    #             col < 0 or col >= cols or
    #             board[row][col] != word[index]):
    #             return False
    #
    #         # Make choice: mark cell as visited
    #         temp = board[row][col]
    #         board[row][col] = '#'
    #
    #         # Explore: try all 4 directions
    #         found = (backtrack(row + 1, col, index + 1) or
    #                  backtrack(row - 1, col, index + 1) or
    #                  backtrack(row, col + 1, index + 1) or
    #                  backtrack(row, col - 1, index + 1))
    #
    #         # Undo choice: restore cell
    #         board[row][col] = temp
    #
    #         return found

    # TODO: Try starting from each cell
    #     for i in range(rows):
    #         for j in range(cols):
    #             if backtrack(i, j, 0):
    #                 return True
    #
    #     return False

    pass


def letter_combinations(digits):
    """
    Generate all letter combinations from phone number.

    Args:
        digits: string of digits (2-9)

    Returns:
        list of all possible letter combinations

    Example: "23" → ["ad","ae","af","bd","be","bf","cd","ce","cf"]
    """
    # TODO: Handle edge case
    #     if not digits:
    #         return []

    # TODO: Define digit to letters mapping
    #     phone = {
    #         '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
    #         '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    #     }

    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(index, path):
    #         # Base case: processed all digits
    #         if index == len(digits):
    #             result.append(''.join(path))
    #             return
    #
    #         # Get letters for current digit
    #         digit = digits[index]
    #         letters = phone[digit]
    #
    #         # Try each letter
    #         for letter in letters:
    #             path.append(letter)
    #             backtrack(index + 1, path)
    #             path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [])
    #     return result

    pass


def restore_ip_addresses(s):
    """
    Restore all valid IP addresses from string.

    Args:
        s: string of digits

    Returns:
        list of all valid IP addresses

    Example: "25525511135" → ["255.255.11.135", "255.255.111.35"]
    """
    # TODO: Helper to check if segment is valid
    #     def is_valid(segment):
    #         # Length check
    #         if len(segment) > 1 and segment[0] == '0':
    #             return False
    #         # Value check
    #         return 0 <= int(segment) <= 255

    # TODO: Initialize result
    #     result = []

    # TODO: Define backtrack function
    #     def backtrack(start, path):
    #         # Base case: found 4 segments
    #         if len(path) == 4:
    #             if start == len(s):
    #                 result.append('.'.join(path))
    #             return
    #
    #         # Pruning: too many/few characters remaining
    #         remaining = len(s) - start
    #         need = 4 - len(path)
    #         if remaining < need or remaining > need * 3:
    #             return
    #
    #         # Try segments of length 1, 2, 3
    #         for length in range(1, 4):
    #             if start + length > len(s):
    #                 break
    #
    #             segment = s[start:start + length]
    #             if is_valid(segment):
    #                 path.append(segment)
    #                 backtrack(start + length, path)
    #                 path.pop()

    # TODO: Start backtracking
    #     backtrack(0, [])
    #     return result

    pass


# Test your implementation
if __name__ == "__main__":
    print("Testing Backtracking Algorithms:")
    print("=" * 60)

    # Test 1: Subsets
    result1 = subsets([1, 2, 3])
    expected1 = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert sorted([sorted(x) for x in result1]) == sorted([sorted(x) for x in expected1])
    print("✓ Test 1: Subsets [1,2,3] → 8 subsets")

    # Test 2: Subsets with duplicates
    result2 = subsets_with_duplicates([1, 2, 2])
    expected2 = [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]
    assert sorted([sorted(x) for x in result2]) == sorted([sorted(x) for x in expected2])
    print("✓ Test 2: Subsets with duplicates [1,2,2] → 6 unique subsets")

    # Test 3: Permutations
    result3 = permute([1, 2, 3])
    expected3 = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert sorted(result3) == sorted(expected3)
    print("✓ Test 3: Permutations [1,2,3] → 6 permutations")

    # Test 4: Permutations with duplicates
    result4 = permute_unique([1, 1, 2])
    expected4 = [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert sorted(result4) == sorted(expected4)
    print("✓ Test 4: Permutations with duplicates [1,1,2] → 3 unique")

    # Test 5: Combinations
    result5 = combine(4, 2)
    expected5 = [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert sorted(result5) == sorted(expected5)
    print("✓ Test 5: Combinations C(4,2) → 6 combinations")

    # Test 6: Combination Sum (can reuse)
    result6 = combination_sum([2, 3, 6, 7], 7)
    expected6 = [[2, 2, 3], [7]]
    assert sorted([sorted(x) for x in result6]) == sorted([sorted(x) for x in expected6])
    print("✓ Test 6: Combination Sum (reuse) → [[2,2,3], [7]]")

    # Test 7: Combination Sum II (no reuse)
    result7 = combination_sum2([10, 1, 2, 7, 6, 1, 5], 8)
    expected7 = [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert sorted([sorted(x) for x in result7]) == sorted([sorted(x) for x in expected7])
    print("✓ Test 7: Combination Sum II (no reuse) → 4 combinations")

    # Test 8: Palindrome Partitioning
    result8 = partition_palindromes("aab")
    expected8 = [["a", "a", "b"], ["aa", "b"]]
    assert sorted(result8) == sorted(expected8)
    print("✓ Test 8: Palindrome Partitioning 'aab' → 2 partitions")

    # Test 9: N-Queens (n=4)
    result9 = solve_n_queens(4)
    assert len(result9) == 2  # 4-queens has exactly 2 solutions
    print("✓ Test 9: N-Queens (n=4) → 2 solutions")

    # Test 10: Generate Parentheses
    result10 = generate_parentheses(3)
    expected10 = ["((()))", "(()())", "(())()", "()(())", "()()()"]
    assert sorted(result10) == sorted(expected10)
    print("✓ Test 10: Generate Parentheses (n=3) → 5 combinations")

    # Test 11: Word Search
    board11 = [
        ['A', 'B', 'C', 'E'],
        ['S', 'F', 'C', 'S'],
        ['A', 'D', 'E', 'E']
    ]
    assert word_search(board11, "ABCCED") == True
    assert word_search(board11, "SEE") == True
    assert word_search(board11, "ABCB") == False
    print("✓ Test 11: Word Search → found 'ABCCED' and 'SEE'")

    # Test 12: Letter Combinations
    result12 = letter_combinations("23")
    expected12 = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    assert sorted(result12) == sorted(expected12)
    print("✓ Test 12: Letter Combinations '23' → 9 combinations")

    # Test 13: Restore IP Addresses
    result13 = restore_ip_addresses("25525511135")
    expected13 = ["255.255.11.135", "255.255.111.35"]
    assert sorted(result13) == sorted(expected13)
    print("✓ Test 13: Restore IP '25525511135' → 2 valid IPs")

    # Test 14: Edge cases - empty input
    assert subsets([]) == [[]]
    print("✓ Test 14: Subsets [] → [[]]")

    # Test 15: Edge cases - single element
    assert subsets([1]) == [[], [1]]
    print("✓ Test 15: Subsets [1] → [[], [1]]")

    # Test 16: Edge cases - single permutation
    assert permute([1]) == [[1]]
    print("✓ Test 16: Permutations [1] → [[1]]")

    # Test 17: Edge cases - n=1 queens
    result17 = solve_n_queens(1)
    assert result17 == [["Q"]]
    print("✓ Test 17: N-Queens (n=1) → 1 solution")

    # Test 18: Edge cases - n=1 parentheses
    assert generate_parentheses(1) == ["()"]
    print("✓ Test 18: Generate Parentheses (n=1) → ['()']")

    # Test 19: Large input - subsets
    large_subsets = subsets([1, 2, 3, 4, 5])
    assert len(large_subsets) == 32  # 2^5
    print("✓ Test 19: Subsets [1,2,3,4,5] → 32 subsets")

    # Test 20: Large input - permutations
    large_perms = permute([1, 2, 3, 4])
    assert len(large_perms) == 24  # 4!
    print("✓ Test 20: Permutations [1,2,3,4] → 24 permutations")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
    print("\nKey Backtracking Patterns:")
    print("1. Subsets: Include/exclude each element")
    print("2. Permutations: Try each element in each position")
    print("3. Combinations: Choose k elements from n")
    print("4. Combination Sum: Find combinations summing to target")
    print("5. Palindrome Partitioning: Split into palindrome parts")
    print("6. N-Queens: Constraint satisfaction")
    print("7. Generate Parentheses: Build valid combinations")
    print("8. Word Search: Explore grid with backtracking")
    print("9. Letter Combinations: Map digits to letters")
    print("10. Restore IP: Partition string into 4 segments")
    print("\nUniversal Pattern: Choose → Explore → Undo")
