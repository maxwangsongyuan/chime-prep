"""
LC 78 - Subsets
Difficulty: Medium
Topics: Array, Backtracking, Bit Manipulation
LeetCode 75: Yes (Fundamental backtracking pattern)

Given an integer array nums of unique elements, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.

Example 1:
Input: nums = [1,2,3]
Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

Example 2:
Input: nums = [1]
Output: [[],[1]]

Example 3:
Input: nums = []
Output: [[]]

Constraints:
- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10
- All the numbers of nums are unique

Interview Context:
- Most fundamental backtracking pattern
- Tests understanding of "Choose → Explore → Undo" paradigm
- Multiple solution approaches (backtracking, iterative, bit manipulation)
- Foundation for many other backtracking problems
- Very common in FAANG interviews
"""


def subsets(nums):
    """
    Generate all subsets using backtracking (most common approach).

    Time: O(n × 2^n) - 2^n subsets, each takes O(n) to copy
    Space: O(n) - recursion depth + path array

    Approach: Backtracking with start index
    1. Every path is a valid subset (including empty)
    2. At each step, decide: include current element or not
    3. Use start index to avoid duplicates ([1,2] vs [2,1])
    4. Backtrack by removing last element

    Key insight: We're building a decision tree:
                    []
                  /    \
               [1]      []
              /  \      /  \
          [1,2] [1]  [2]  []
          /  \  / \  / \  / \
        ...  (8 total leaves = 2^3 subsets)
    """
    result = []

    def backtrack(start, path):
        # Every path is a valid subset
        result.append(path.copy())  # MUST copy, not reference

        # Try adding each remaining element
        for i in range(start, len(nums)):
            path.append(nums[i])       # Make choice
            backtrack(i + 1, path)     # Explore (i+1 prevents duplicates)
            path.pop()                 # Undo choice

    backtrack(0, [])
    return result


def subsets_iterative(nums):
    """
    Iterative approach: start with [[]], add each element to existing subsets.

    Time: O(n × 2^n)
    Space: O(1) excluding output

    Approach:
    1. Start with [[]] (empty subset)
    2. For each number, add it to all existing subsets
    3. This creates new subsets, add them to result

    Example: nums = [1,2,3]
    Start:        [[]]
    Add 1:        [[], [1]]
    Add 2:        [[], [1], [2], [1,2]]
    Add 3:        [[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]
    """
    result = [[]]  # Start with empty subset

    for num in nums:
        # Add current number to all existing subsets
        new_subsets = [existing + [num] for existing in result]
        result.extend(new_subsets)

    return result


def subsets_bitmask(nums):
    """
    Bit manipulation approach: each subset corresponds to a binary number.

    Time: O(n × 2^n)
    Space: O(1) excluding output

    Approach:
    1. There are 2^n possible subsets
    2. Each subset can be represented as n-bit binary number
    3. If bit i is set, include nums[i] in subset

    Example: nums = [1,2,3] (n=3, so 2^3 = 8 subsets)
    000 = []
    001 = [3]
    010 = [2]
    011 = [2,3]
    100 = [1]
    101 = [1,3]
    110 = [1,2]
    111 = [1,2,3]
    """
    n = len(nums)
    result = []

    # Iterate through all 2^n possible subsets
    for mask in range(1 << n):  # 1 << n = 2^n
        subset = []

        # Check each bit position
        for i in range(n):
            # If bit i is set, include nums[i]
            if mask & (1 << i):
                subset.append(nums[i])

        result.append(subset)

    return result


def subsets_verbose(nums):
    """
    Verbose version with detailed step-by-step logging.
    """
    result = []

    def backtrack(start, path, depth=0):
        indent = "  " * depth

        # Log current state
        print(f"{indent}At depth {depth}, start={start}, path={path}")

        # Every path is a valid subset
        result.append(path.copy())
        print(f"{indent}→ Added subset: {path}")

        # Try adding each remaining element
        for i in range(start, len(nums)):
            print(f"{indent}Trying to add nums[{i}]={nums[i]}")

            # Make choice
            path.append(nums[i])
            print(f"{indent}  Path after adding: {path}")

            # Explore
            backtrack(i + 1, path, depth + 1)

            # Undo choice
            removed = path.pop()
            print(f"{indent}  Backtracked: removed {removed}, path={path}")

    print("=" * 60)
    print("Backtracking Process - Subsets")
    print("=" * 60)
    print(f"Input: nums = {nums}")
    print(f"Target: Generate all 2^{len(nums)} = {2**len(nums)} subsets")
    print("=" * 60)

    backtrack(0, [], 0)

    print("\n" + "=" * 60)
    print(f"Final result: {len(result)} subsets")
    print("=" * 60)

    return result


# Test cases
if __name__ == "__main__":
    print("Testing Subsets Generation:")
    print("=" * 60)

    # Test 1: Standard case
    nums1 = [1, 2, 3]
    result1 = subsets(nums1)
    expected1 = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert len(result1) == 8
    assert sorted([sorted(s) for s in result1]) == sorted([sorted(s) for s in expected1])
    print("✓ Test 1: [1,2,3] → 8 subsets")

    # Test 2: Single element
    nums2 = [1]
    result2 = subsets(nums2)
    assert len(result2) == 2
    assert [] in result2 and [1] in result2
    print("✓ Test 2: [1] → 2 subsets")

    # Test 3: Empty array
    nums3 = []
    result3 = subsets(nums3)
    assert result3 == [[]]
    print("✓ Test 3: [] → 1 subset (empty)")

    # Test 4: Two elements
    nums4 = [1, 2]
    result4 = subsets(nums4)
    assert len(result4) == 4
    print("✓ Test 4: [1,2] → 4 subsets")

    # Test 5: Negative numbers
    nums5 = [-1, 0, 1]
    result5 = subsets(nums5)
    assert len(result5) == 8
    print("✓ Test 5: [-1,0,1] → 8 subsets")

    # Test 6: Verify iterative approach
    nums6 = [1, 2, 3]
    result6_iterative = subsets_iterative(nums6)
    assert len(result6_iterative) == 8
    assert sorted([sorted(s) for s in result6_iterative]) == sorted([sorted(s) for s in expected1])
    print("✓ Test 6: Iterative approach → 8 subsets")

    # Test 7: Verify bitmask approach
    nums7 = [1, 2, 3]
    result7_bitmask = subsets_bitmask(nums7)
    assert len(result7_bitmask) == 8
    assert sorted([sorted(s) for s in result7_bitmask]) == sorted([sorted(s) for s in expected1])
    print("✓ Test 7: Bitmask approach → 8 subsets")

    # Test 8: Four elements (2^4 = 16 subsets)
    nums8 = [1, 2, 3, 4]
    result8 = subsets(nums8)
    assert len(result8) == 16
    print("✓ Test 8: [1,2,3,4] → 16 subsets")

    # Test 9: Large input (2^10 = 1024 subsets)
    nums9 = list(range(10))
    result9 = subsets(nums9)
    assert len(result9) == 1024
    print("✓ Test 9: 10 elements → 1024 subsets")

    # Test 10: Verify no duplicates in result
    nums10 = [1, 2]
    result10 = subsets(nums10)
    result10_sorted = [tuple(sorted(s)) for s in result10]
    assert len(result10_sorted) == len(set(result10_sorted))
    print("✓ Test 10: No duplicate subsets")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    nums_demo = [1, 2, 3]
    subsets_verbose(nums_demo)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n × 2^n)")
    print("  - Number of subsets: 2^n (each element: include or not)")
    print("  - Copying each subset: O(n) on average")
    print("  - Total: O(n × 2^n)")
    print("\nSpace Complexity: O(n)")
    print("  - Recursion depth: O(n) (maximum depth of call stack)")
    print("  - Path array: O(n) (stores current subset)")
    print("  - Output space: O(n × 2^n) (not counted in space complexity)")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Decision Tree Visualization:")
    print("   Each level represents a decision: include element or not")
    print("                    []")
    print("                  /    \\")
    print("               [1]      []")
    print("              /  \\      /  \\")
    print("          [1,2] [1]  [2]  []")
    print("          /  \\  / \\  / \\  / \\")
    print("       [1,2,3] ... (8 leaves total)")
    print()
    print("2. Start Index Prevents Duplicates:")
    print("   - Without start: [1,2] and [2,1] would both appear")
    print("   - With start: only [1,2] appears (always pick forward)")
    print()
    print("3. Why Every Path is Valid:")
    print("   - A subset can have any length (0 to n)")
    print("   - Empty set [] is a valid subset")
    print("   - So we add path at every recursive call, not just base case")
    print()
    print("4. Backtracking Template Applied:")
    print("   - Choose: path.append(nums[i])")
    print("   - Explore: backtrack(i + 1, path)")
    print("   - Undo: path.pop()")

    print("\n" + "=" * 60)
    print("Three Approaches Comparison:")
    print("=" * 60)
    print("1. Backtracking (Recursive):")
    print("   ✓ Most intuitive and natural")
    print("   ✓ Easy to extend to variants (duplicates, sum constraints)")
    print("   ✓ Shows classic backtracking pattern")
    print("   - Uses O(n) recursion stack")
    print()
    print("2. Iterative:")
    print("   ✓ No recursion overhead")
    print("   ✓ Easy to understand the growth pattern")
    print("   ✓ O(1) extra space (excluding output)")
    print("   - Harder to extend to complex variants")
    print()
    print("3. Bit Manipulation:")
    print("   ✓ Elegant mathematical approach")
    print("   ✓ Fixed number of iterations (2^n)")
    print("   ✓ O(1) extra space (excluding output)")
    print("   - Less intuitive for beginners")
    print("   - Only works when n ≤ 30 (2^30 ≈ 1 billion)")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ result.append(path) instead of result.append(path.copy())")
    print("   → All subsets will reference same list, end up as [last subset]")
    print("✓ Always copy: result.append(path.copy()) or result.append(path[:])")
    print()
    print("❌ backtrack(start + 1) instead of backtrack(i + 1)")
    print("   → Won't skip elements properly, wrong results")
    print("✓ Use i + 1 to move past current element")
    print()
    print("❌ Only adding result at base case (when start >= len(nums))")
    print("   → Misses shorter subsets, only gets full-length ones")
    print("✓ Add result at every call (every path is valid)")
    print()
    print("❌ Forgetting to backtrack (no path.pop())")
    print("   → Path keeps growing, wrong results")
    print("✓ Always undo choice: path.pop()")
    print()
    print("❌ range(len(nums)) instead of range(start, len(nums))")
    print("   → Creates duplicate subsets like [2,1] and [1,2]")
    print("✓ Use start index to only look forward")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Mention that there are 2^n subsets (power set)")
    print("• Explain why start index prevents duplicates")
    print("• Walk through small example (n=2 or n=3)")
    print("• Discuss all three approaches if time permits")
    print("• Emphasize path.copy() vs path reference")
    print("• Mention that empty set [] is always included")
    print("• Test edge cases: empty array, single element")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: What if array has duplicates?")
    print("A: Sort first, then skip duplicates: if i > start and nums[i] == nums[i-1]: continue")
    print("   See LC 90: Subsets II")
    print()
    print("Q: Can you generate subsets of specific length k?")
    print("A: Add condition: if len(path) == k: result.append(path.copy()); return")
    print("   See LC 77: Combinations")
    print()
    print("Q: What if we need subsets that sum to target?")
    print("A: Add pruning: if sum(path) == target: add to result; if sum > target: return")
    print("   See LC 39: Combination Sum")
    print()
    print("Q: Can you do this iteratively?")
    print("A: Yes! Start with [[]], for each num add it to all existing subsets.")
    print()
    print("Q: How many recursive calls are made?")
    print("A: 2^n calls (one for each subset in the decision tree)")
    print()
    print("Q: Is this a complete search (exhaustive)?")
    print("A: Yes! We explore ALL possible combinations, no pruning.")

    print("\n" + "=" * 60)
    print("Why Backtracking Works Here:")
    print("=" * 60)
    print("Backtracking is perfect for 'generate all combinations' problems:")
    print()
    print("1. Decision at Each Step:")
    print("   For each element: include it or skip it")
    print()
    print("2. Undo Allows Exploration:")
    print("   Try including element, backtrack, then try skipping it")
    print()
    print("3. No Constraint to Satisfy:")
    print("   Every path is valid (unlike N-Queens where many are invalid)")
    print()
    print("4. Natural Recursion:")
    print("   Subproblem: generate subsets from remaining elements")
    print()
    print("5. Efficient Pruning with Start Index:")
    print("   Only look forward, never backward → prevents duplicates")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 90: Subsets II (with duplicates)")
    print("• LC 77: Combinations (subsets of length k)")
    print("• LC 39: Combination Sum (subsets summing to target)")
    print("• LC 40: Combination Sum II (with duplicates, sum to target)")
    print("• LC 46: Permutations (order matters)")
    print("• LC 47: Permutations II (with duplicates, order matters)")
    print("• LC 131: Palindrome Partitioning (partition into valid substrings)")

    print("\n" + "=" * 60)
    print("Pattern Recognition:")
    print("=" * 60)
    print("Use this EXACT pattern for:")
    print()
    print("✓ Generate all subsets/combinations")
    print("✓ 'Find all ways to...' problems")
    print("✓ Exhaustive search with no complex constraints")
    print("✓ Problems asking for ALL possible results (not just one)")
    print()
    print("Modify this pattern by:")
    print("• Adding constraints (sum, length, validity checks)")
    print("• Changing when to add to result (only at certain conditions)")
    print("• Sorting and skipping duplicates (for arrays with duplicates)")
    print("• Adding pruning (early termination when constraint violated)")

    print("\n" + "=" * 60)
    print("Bit Manipulation Deep Dive:")
    print("=" * 60)
    print("For nums = [1,2,3], each subset maps to 3-bit number:")
    print()
    print("Binary | Decimal | Bits | Subset")
    print("-------|---------|------|--------")
    print("  000  |    0    |      | []")
    print("  001  |    1    | ...1 | [3]")
    print("  010  |    2    | ..1. | [2]")
    print("  011  |    3    | ..11 | [2,3]")
    print("  100  |    4    | 1... | [1]")
    print("  101  |    5    | 1..1 | [1,3]")
    print("  110  |    6    | 11.. | [1,2]")
    print("  111  |    7    | 111  | [1,2,3]")
    print()
    print("Code logic:")
    print("  for mask in range(2^n):        # 0 to 7")
    print("      for i in range(n):         # Check each bit")
    print("          if mask & (1 << i):    # If bit i is set")
    print("              include nums[i]")
    print()
    print("Example: mask = 5 (binary 101)")
    print("  i=0: 5 & (1<<0) = 5 & 1 = 1 → include nums[0]=1")
    print("  i=1: 5 & (1<<1) = 5 & 2 = 0 → skip nums[1]=2")
    print("  i=2: 5 & (1<<2) = 5 & 4 = 4 → include nums[2]=3")
    print("  Result: [1, 3]")

    print("\n" + "=" * 60)
    print("Practical Usage:")
    print("=" * 60)
    print("When to use each approach:")
    print()
    print("Backtracking:")
    print("  • Default choice for interviews")
    print("  • Need to extend with constraints")
    print("  • Need to explain thought process clearly")
    print()
    print("Iterative:")
    print("  • Want to avoid recursion")
    print("  • Simple subset generation only")
    print("  • Educational purposes (shows growth pattern)")
    print()
    print("Bit Manipulation:")
    print("  • n is small (≤ 20)")
    print("  • Want to show mathematical elegance")
    print("  • Generating exact subset by index")
    print("  • Subset counting without generation")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
