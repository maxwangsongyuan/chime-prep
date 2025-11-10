"""
LC 53 - Maximum Subarray
Difficulty: Medium
Topics: Array, Divide and Conquer, Dynamic Programming, Kadane's Algorithm
LeetCode 75: Yes (Fundamental DP/Kadane's problem)

Given an integer array nums, find the subarray with the largest sum, and return its sum.

Example 1:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

Example 2:
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

Example 3:
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

Constraints:
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

Follow-up: If you have figured out the O(n) solution, try coding another solution using
the divide and conquer approach, which is more subtle.

Interview Context:
- One of the MOST frequently asked algorithm questions
- Tests understanding of dynamic programming fundamentals
- Classic Kadane's Algorithm problem
- Foundation for many other subarray problems
- Common in top tech company interviews (Google, Amazon, Microsoft, Meta)
- Often asked as warm-up or first technical question
"""


def maxSubArray(nums: list[int]) -> int:
    """
    Kadane's Algorithm - Find maximum sum subarray.

    Time: O(n) - single pass through array
    Space: O(1) - only two variables

    Approach: Kadane's Algorithm
    At each position, decide whether to:
    1. Extend the current subarray (current_sum + nums[i])
    2. Start a new subarray (nums[i])

    Key insight: If current_sum becomes negative, it can only decrease
    future sums, so start fresh from current element.

    DP recurrence: dp[i] = max(nums[i], dp[i-1] + nums[i])
    where dp[i] = maximum sum ending at position i
    """
    # Initialize with first element
    max_sum = nums[0]      # Global maximum
    current_sum = nums[0]  # Maximum ending at current position

    # Process remaining elements
    for i in range(1, len(nums)):
        # Key decision: extend current subarray or start new one
        # If current_sum is negative, starting fresh is better
        current_sum = max(nums[i], current_sum + nums[i])

        # Update global maximum
        max_sum = max(max_sum, current_sum)

    return max_sum


def maxSubArray_with_indices(nums: list[int]) -> tuple[int, int, int]:
    """
    Kadane's Algorithm with index tracking.

    Returns: (max_sum, start_index, end_index)

    Time: O(n)
    Space: O(1)
    """
    max_sum = nums[0]
    current_sum = nums[0]

    # Track indices
    start = 0        # Start index of max subarray
    end = 0          # End index of max subarray
    temp_start = 0   # Temporary start when we reset

    for i in range(1, len(nums)):
        # If starting fresh, update temp_start
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum = current_sum + nums[i]

        # Update global maximum and indices
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, start, end


def maxSubArray_divide_conquer(nums: list[int]) -> int:
    """
    Divide and Conquer approach (follow-up solution).

    Time: O(n log n) - T(n) = 2T(n/2) + O(n)
    Space: O(log n) - recursion stack

    Approach:
    1. Divide array into left and right halves
    2. Max subarray is either:
       - Entirely in left half
       - Entirely in right half
       - Crosses the middle
    3. For crossing case, find max extending left from mid
       and max extending right from mid

    Note: This is less efficient than Kadane's O(n), but demonstrates
    divide-and-conquer technique.
    """
    def helper(left: int, right: int) -> int:
        # Base case: single element
        if left == right:
            return nums[left]

        # Divide
        mid = (left + right) // 2

        # Conquer: recursively find max in left and right halves
        left_max = helper(left, mid)
        right_max = helper(mid + 1, right)

        # Combine: find max crossing subarray
        # Find max sum extending left from mid
        left_cross_sum = float('-inf')
        curr_sum = 0
        for i in range(mid, left - 1, -1):
            curr_sum += nums[i]
            left_cross_sum = max(left_cross_sum, curr_sum)

        # Find max sum extending right from mid+1
        right_cross_sum = float('-inf')
        curr_sum = 0
        for i in range(mid + 1, right + 1):
            curr_sum += nums[i]
            right_cross_sum = max(right_cross_sum, curr_sum)

        # Max crossing sum
        cross_max = left_cross_sum + right_cross_sum

        # Return maximum of three possibilities
        return max(left_max, right_max, cross_max)

    return helper(0, len(nums) - 1)


def maxSubArray_verbose(nums: list[int]) -> int:
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 70)
    print("Kadane's Algorithm - Maximum Subarray")
    print("=" * 70)
    print(f"Input array: {nums}")
    print(f"Length: {len(nums)}\n")

    # Initialize
    max_sum = nums[0]
    current_sum = nums[0]
    start = 0
    end = 0
    temp_start = 0

    print("Initialization:")
    print(f"  max_sum = {max_sum} (global maximum)")
    print(f"  current_sum = {current_sum} (max ending at current position)")
    print(f"  Indices: start={start}, end={end}\n")

    print("Processing array:")
    print("-" * 70)

    for i in range(1, len(nums)):
        old_current = current_sum

        # Decision point
        extend = current_sum + nums[i]
        start_new = nums[i]

        print(f"\nPosition {i}: nums[{i}] = {nums[i]}")
        print(f"  Current subarray sum: {current_sum}")
        print(f"  Option 1 (extend): {current_sum} + {nums[i]} = {extend}")
        print(f"  Option 2 (start new): {nums[i]}")

        # Make decision
        if start_new > extend:
            current_sum = start_new
            temp_start = i
            print(f"  Decision: START NEW subarray (better to start fresh)")
            print(f"  New temp_start: {temp_start}")
        else:
            current_sum = extend
            print(f"  Decision: EXTEND current subarray")

        print(f"  Updated current_sum: {current_sum}")

        # Update global maximum
        if current_sum > max_sum:
            old_max = max_sum
            max_sum = current_sum
            start = temp_start
            end = i
            print(f"  ✓ NEW GLOBAL MAXIMUM! {old_max} → {max_sum}")
            print(f"  Best subarray so far: nums[{start}:{end+1}] = {nums[start:end+1]}")
        else:
            print(f"  Global max remains: {max_sum}")

    print("\n" + "=" * 70)
    print("FINAL RESULT:")
    print("=" * 70)
    print(f"Maximum sum: {max_sum}")
    print(f"Subarray: nums[{start}:{end+1}] = {nums[start:end+1]}")
    print(f"Indices: [{start}, {end}]")
    print("=" * 70)

    return max_sum


def maxSubArray_dp_explicit(nums: list[int]) -> int:
    """
    Explicit DP formulation (same as Kadane's, but shows DP table).

    Time: O(n)
    Space: O(n) - for DP array

    DP Definition:
    dp[i] = maximum sum of subarray ending at index i

    DP Recurrence:
    dp[i] = max(nums[i], dp[i-1] + nums[i])

    Base case:
    dp[0] = nums[0]

    Answer:
    max(dp[i]) for all i
    """
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]

    for i in range(1, n):
        # Either extend previous subarray or start new
        dp[i] = max(nums[i], dp[i-1] + nums[i])

    return max(dp)


# Test cases
if __name__ == "__main__":
    print("Testing Maximum Subarray (LC 53):")
    print("=" * 70)

    # Test 1: Example 1 from problem
    nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    result1 = maxSubArray(nums1)
    assert result1 == 6
    print("✓ Test 1: [-2,1,-3,4,-1,2,1,-5,4] → 6 (subarray [4,-1,2,1])")

    # Test 2: Single element
    nums2 = [1]
    result2 = maxSubArray(nums2)
    assert result2 == 1
    print("✓ Test 2: [1] → 1")

    # Test 3: All positive
    nums3 = [5, 4, -1, 7, 8]
    result3 = maxSubArray(nums3)
    assert result3 == 23
    print("✓ Test 3: [5,4,-1,7,8] → 23 (entire array)")

    # Test 4: All negative
    nums4 = [-3, -2, -5, -1, -4]
    result4 = maxSubArray(nums4)
    assert result4 == -1
    print("✓ Test 4: All negative → -1 (least negative element)")

    # Test 5: Mix with zero
    nums5 = [-2, 0, -1]
    result5 = maxSubArray(nums5)
    assert result5 == 0
    print("✓ Test 5: [-2,0,-1] → 0")

    # Test 6: Two elements
    nums6 = [-1, 2]
    result6 = maxSubArray(nums6)
    assert result6 == 2
    print("✓ Test 6: [-1,2] → 2")

    # Test 7: Alternating positive/negative
    nums7 = [1, -1, 1, -1, 1]
    result7 = maxSubArray(nums7)
    assert result7 == 1
    print("✓ Test 7: [1,-1,1,-1,1] → 1")

    # Test 8: Large negative then positive
    nums8 = [-100, 1, 2, 3]
    result8 = maxSubArray(nums8)
    assert result8 == 6
    print("✓ Test 8: [-100,1,2,3] → 6 (restart after large negative)")

    # Test 9: With indices tracking
    nums9 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    sum9, start9, end9 = maxSubArray_with_indices(nums9)
    assert sum9 == 6 and start9 == 3 and end9 == 6
    print(f"✓ Test 9: With indices → sum={sum9}, indices=[{start9},{end9}]")

    # Test 10: Divide and conquer approach
    nums10 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    result10 = maxSubArray_divide_conquer(nums10)
    assert result10 == 6
    print("✓ Test 10: Divide & Conquer → 6")

    # Test 11: Explicit DP
    nums11 = [5, 4, -1, 7, 8]
    result11 = maxSubArray_dp_explicit(nums11)
    assert result11 == 23
    print("✓ Test 11: Explicit DP → 23")

    # Test 12: Large array
    import random
    nums12 = [random.randint(-10, 10) for _ in range(1000)]
    result12_kadane = maxSubArray(nums12)
    result12_dc = maxSubArray_divide_conquer(nums12)
    assert result12_kadane == result12_dc
    print("✓ Test 12: Large array (1000 elements) - Kadane's matches D&C")

    # Test 13: All same positive
    nums13 = [5, 5, 5, 5]
    result13 = maxSubArray(nums13)
    assert result13 == 20
    print("✓ Test 13: All same positive → 20")

    # Test 14: All same negative
    nums14 = [-5, -5, -5]
    result14 = maxSubArray(nums14)
    assert result14 == -5
    print("✓ Test 14: All same negative → -5")

    # Test 15: Single large positive in middle
    nums15 = [-10, -5, 100, -5, -10]
    result15 = maxSubArray(nums15)
    assert result15 == 100
    print("✓ Test 15: Single large positive → 100")

    # Test 16: Best subarray at start
    nums16 = [5, 4, 3, -100, -200]
    result16 = maxSubArray(nums16)
    assert result16 == 12
    print("✓ Test 16: Best at start → 12")

    # Test 17: Best subarray at end
    nums17 = [-100, -200, 5, 4, 3]
    result17 = maxSubArray(nums17)
    assert result17 == 12
    print("✓ Test 17: Best at end → 12")

    # Detailed walkthrough
    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH")
    print("=" * 70)

    demo_nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    maxSubArray_verbose(demo_nums)

    print("\n" + "=" * 70)
    print("Complexity Analysis:")
    print("=" * 70)
    print("Kadane's Algorithm (Optimal):")
    print("  Time:  O(n) - single pass through array")
    print("  Space: O(1) - only two variables (max_sum, current_sum)")
    print("\nDivide and Conquer:")
    print("  Time:  O(n log n) - T(n) = 2T(n/2) + O(n)")
    print("  Space: O(log n) - recursion stack depth")
    print("\nExplicit DP:")
    print("  Time:  O(n) - fill DP array + find max")
    print("  Space: O(n) - DP array")
    print("\nOptimization: Kadane's is optimal in both time and space!")

    print("\n" + "=" * 70)
    print("Algorithm Deep Dive:")
    print("=" * 70)
    print("1. DP State Definition:")
    print("   dp[i] = maximum sum of subarray ending at index i")
    print("   NOT: maximum sum in nums[0:i+1]")
    print("   The subarray MUST end at position i")
    print("\n2. DP Recurrence:")
    print("   dp[i] = max(nums[i], dp[i-1] + nums[i])")
    print("   Two choices:")
    print("     a) Start new subarray: nums[i]")
    print("     b) Extend previous: dp[i-1] + nums[i]")
    print("\n3. When to Start Fresh:")
    print("   If dp[i-1] < 0, then dp[i-1] + nums[i] < nums[i]")
    print("   So we choose nums[i] (start fresh)")
    print("   Negative prefix can only hurt future sums!")
    print("\n4. Space Optimization:")
    print("   We only need dp[i-1] to calculate dp[i]")
    print("   Don't need entire array → use single variable")
    print("   This is the Kadane's algorithm optimization!")

    print("\n" + "=" * 70)
    print("Visual Example: [-2, 1, -3, 4, -1, 2, 1, -5, 4]")
    print("=" * 70)
    print("i    nums[i]  current_sum          Decision              max_sum")
    print("-" * 70)
    print("0      -2        -2              (initialize)             -2")
    print("1       1         1              start new (1 > -2+1)      1")
    print("2      -3        -2              extend (1-3 = -2)         1")
    print("3       4         4              start new (4 > -2+4)      4")
    print("4      -1         3              extend (4-1 = 3)          4")
    print("5       2         5              extend (3+2 = 5)          5")
    print("6       1         6              extend (5+1 = 6)          6 ← max!")
    print("7      -5         1              extend (6-5 = 1)          6")
    print("8       4         5              extend (1+4 = 5)          6")
    print("\nBest subarray: [4, -1, 2, 1] with sum = 6")

    print("\n" + "=" * 70)
    print("Key Intuitions:")
    print("=" * 70)
    print("• If current_sum becomes negative, discard it")
    print("  (negative prefix can only decrease future sums)")
    print("\n• At each position, we either:")
    print("  1. Extend current subarray (if it helps)")
    print("  2. Start fresh from current element (if previous sum is bad)")
    print("\n• We're finding max over ALL possible subarrays")
    print("  by tracking max ending at each position")
    print("\n• current_sum = local optimum (best ending here)")
    print("  max_sum = global optimum (best overall)")

    print("\n" + "=" * 70)
    print("Common Mistakes:")
    print("=" * 70)
    print("❌ Forgetting to handle all-negative arrays")
    print("   → Initialize max_sum = nums[0], not 0")
    print("\n❌ Resetting current_sum to 0 instead of nums[i]")
    print("   → Should start new from current element")
    print("\n❌ Using max_sum = 0 initialization")
    print("   → Fails when all numbers are negative")
    print("\n❌ Forgetting to update max_sum inside loop")
    print("   → Must track global max continuously")
    print("\n❌ Off-by-one errors in index tracking")
    print("   → temp_start should be i when starting fresh")

    print("\n" + "=" * 70)
    print("Interview Tips:")
    print("=" * 70)
    print("• Start by clarifying: 'Can the array be empty?' (Usually no)")
    print("• Ask: 'What if all numbers are negative?' (Return least negative)")
    print("• Mention the DP foundation even if using Kadane's")
    print("• Explain WHY we discard negative prefixes")
    print("• Walk through a small example clearly")
    print("• Discuss the O(n log n) divide-and-conquer follow-up")
    print("• Time: O(n), Space: O(1) - emphasize this is optimal!")

    print("\n" + "=" * 70)
    print("Follow-up Questions:")
    print("=" * 70)
    print("Q: What if we need the actual subarray, not just the sum?")
    print("A: Track start and end indices (see maxSubArray_with_indices)")
    print("\nQ: What about maximum product subarray?")
    print("A: Track both max and min (negative × negative = positive)")
    print("   See LC 152: Maximum Product Subarray")
    print("\nQ: What about circular array (last connects to first)?")
    print("A: max(kadane_max, total_sum - kadane_min)")
    print("   See LC 918: Maximum Sum Circular Subarray")
    print("\nQ: What if subarray must be length k exactly?")
    print("A: Use sliding window with fixed size k")
    print("\nQ: Can you do it in-place without modifying the array?")
    print("A: Yes! Kadane's already doesn't modify input")
    print("\nQ: How to find ALL subarrays with max sum?")
    print("A: Track all (start, end) pairs that achieve max_sum")
    print("\nQ: What about 2D maximum subarray (matrix)?")
    print("A: Use Kadane's on compressed columns")
    print("   See LC 363: Max Sum of Rectangle No Larger Than K")

    print("\n" + "=" * 70)
    print("Real-World Applications:")
    print("=" * 70)
    print("• Stock Trading: Maximum profit in continuous period")
    print("• Resource Allocation: Best time window for maximum throughput")
    print("• Signal Processing: Find strongest signal segment")
    print("• Biology: Maximum scoring DNA/protein sequence alignment")
    print("• Finance: Optimal investment period")
    print("• Sports Analytics: Best scoring streak")

    print("\n" + "=" * 70)
    print("Pattern Recognition:")
    print("=" * 70)
    print("Use Kadane's Algorithm when you see:")
    print("✓ 'Maximum/minimum sum of subarray'")
    print("✓ 'Contiguous elements'")
    print("✓ 'Best segment' or 'optimal window'")
    print("✓ DP problem where state is 'ending at position i'")
    print("✓ Need to decide: extend current or start new")

    print("\n" + "=" * 70)
    print("Extension to Other Problems:")
    print("=" * 70)
    print("Kadane's pattern applies to:")
    print("• LC 53: Maximum Subarray (this problem)")
    print("• LC 152: Maximum Product Subarray")
    print("• LC 918: Maximum Sum Circular Subarray")
    print("• LC 121: Best Time to Buy and Sell Stock")
    print("• LC 1343: Number of Sub-arrays of Size K")
    print("• LC 1477: Find Two Non-overlapping Subarrays")

    print("\n" + "=" * 70)
    print("Comparison: Approaches Summary")
    print("=" * 70)
    print("| Approach         | Time      | Space   | Difficulty |")
    print("|------------------|-----------|---------|------------|")
    print("| Brute Force      | O(n²)     | O(1)    | Easy       |")
    print("| Kadane's (DP)    | O(n)      | O(1)    | Medium     |")
    print("| Divide & Conquer | O(n log n)| O(log n)| Hard       |")
    print("| Explicit DP      | O(n)      | O(n)    | Medium     |")
    print("\nVerdict: Kadane's Algorithm is the optimal solution!")

    print("\n" + "=" * 70)
    print("Related Problems (Recommended Practice):")
    print("=" * 70)
    print("Easy:")
    print("  • LC 121: Best Time to Buy and Sell Stock")
    print("\nMedium:")
    print("  • LC 152: Maximum Product Subarray")
    print("  • LC 918: Maximum Sum Circular Subarray")
    print("  • LC 978: Longest Turbulent Subarray")
    print("  • LC 1191: K-Concatenation Maximum Sum")
    print("\nHard:")
    print("  • LC 363: Max Sum of Rectangle No Larger Than K")
    print("  • LC 1186: Maximum Subarray Sum with One Deletion")
    print("  • LC 1478: Allocate Mailboxes")

    print("\n" + "=" * 70)
    print("Pro Interview Strategy:")
    print("=" * 70)
    print("1. Clarify constraints (empty array? all negative?)")
    print("2. Discuss brute force O(n²) first")
    print("3. Transition to DP thinking:")
    print("   'What if I know the answer ending at i-1?'")
    print("4. Explain the recurrence relation")
    print("5. Show space optimization (DP array → two variables)")
    print("6. Walk through example with current_sum and max_sum")
    print("7. Discuss time/space complexity")
    print("8. Mention divide-and-conquer alternative if asked")
    print("9. Test edge cases: single element, all negative")
    print("10. Discuss follow-ups (indices, circular, product)")

    print("\n" + "=" * 70)
    print("All Tests Passed! 🎉")
    print("=" * 70)
