"""
LC 560 - Subarray Sum Equals K
Difficulty: Medium
Topics: Array, Hash Map, Prefix Sum
LeetCode 75: No (but extremely common in interviews)

Given an array of integers nums and an integer k, return the total number of
continuous subarrays whose sum equals to k.

Example 1:
Input: nums = [1,1,1], k = 2
Output: 2
Explanation: [1,1] and [1,1] are two subarrays with sum = 2

Example 2:
Input: nums = [1,2,3], k = 3
Output: 2
Explanation: [1,2] and [3] are two subarrays with sum = 3

Example 3:
Input: nums = [1,-1,1,-1], k = 0
Output: 4
Explanation: [1,-1], [-1,1], [1,-1,1,-1], and [-1,1,-1] sum to 0

Constraints:
- 1 <= nums.length <= 2 * 10^4
- -1000 <= nums[i] <= 1000
- -10^7 <= k <= 10^7

Interview Context:
- One of THE most common prefix sum interview questions
- Tests understanding of prefix sum + hash map optimization
- Classic example of space-time tradeoff
- Often asked at FAANG companies (Google, Amazon, Microsoft)
- Related to Two Sum but with continuous subarrays
- Foundation for many other subarray sum problems
"""


def subarraySum(nums, k):
    """
    Approach: Prefix Sum + Hash Map (Optimal)

    Time: O(n) - single pass through array
    Space: O(n) - hash map stores up to n prefix sums

    Key Insight:
    If prefix[j] - prefix[i] = k, then subarray nums[i+1..j] sums to k.
    Rearranging: prefix[i] = prefix[j] - k

    So for each position j:
    - Calculate current prefix sum
    - Check if (current_sum - k) exists in hash map
    - If yes, those positions i create valid subarrays ending at j

    Why Hash Map?
    - Stores prefix_sum -> count of occurrences
    - O(1) lookup: "How many times have we seen (current_sum - k)?"
    - Each occurrence represents a valid subarray

    Example walkthrough: nums = [1,2,3], k = 3

    Initialize: prefix_count = {0: 1}, current_sum = 0, count = 0

    i=0, num=1:
      current_sum = 1
      current_sum - k = 1 - 3 = -2 (not in map)
      prefix_count = {0: 1, 1: 1}

    i=1, num=2:
      current_sum = 3
      current_sum - k = 3 - 3 = 0 (exists! count = 1)
      Found subarray: nums[0..1] = [1,2] with sum 3
      prefix_count = {0: 1, 1: 1, 3: 1}

    i=2, num=3:
      current_sum = 6
      current_sum - k = 6 - 3 = 3 (exists! count = 2)
      Found subarray: nums[2..2] = [3] with sum 3
      prefix_count = {0: 1, 1: 1, 3: 1, 6: 1}

    Result: count = 2
    """
    # Hash map: prefix_sum -> count of occurrences
    prefix_count = {0: 1}  # Base case: empty prefix with sum 0

    current_sum = 0  # Running prefix sum
    count = 0  # Number of valid subarrays

    for num in nums:
        # Update current prefix sum
        current_sum += num

        # Check if (current_sum - k) exists in map
        # If yes, it means there are subarrays ending at current position with sum k
        if current_sum - k in prefix_count:
            count += prefix_count[current_sum - k]

        # Add current prefix sum to map
        prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1

    return count


def subarraySum_brute_force(nums, k):
    """
    Approach: Brute Force (Check all subarrays)

    Time: O(n²) - nested loops
    Space: O(1) - no extra space

    For each starting position i:
    - Calculate sum of subarrays starting at i
    - Check if sum equals k

    This works but is too slow for large inputs.
    Shows why prefix sum optimization is needed.
    """
    n = len(nums)
    count = 0

    # Try each starting position
    for i in range(n):
        current_sum = 0
        # Try each ending position from i
        for j in range(i, n):
            current_sum += nums[j]
            if current_sum == k:
                count += 1

    return count


def subarraySum_prefix_array(nums, k):
    """
    Approach: Explicit Prefix Array (Less Optimal)

    Time: O(n²) - still need nested loop to check all pairs
    Space: O(n) - prefix array

    Build prefix sum array, then check all pairs (i, j).
    This is better than brute force but worse than hash map approach.

    Shows the evolution: brute force -> prefix array -> hash map optimization
    """
    n = len(nums)

    # Build prefix sum array
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]

    count = 0

    # Check all pairs (i, j) where i < j
    for i in range(n):
        for j in range(i + 1, n + 1):
            # Sum of subarray nums[i..j-1]
            if prefix[j] - prefix[i] == k:
                count += 1

    return count


def subarraySum_verbose(nums, k):
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 70)
    print("Finding Subarrays with Sum Equal to K - Detailed Walkthrough")
    print("=" * 70)
    print(f"Input array: {nums}")
    print(f"Target sum k: {k}")
    print()

    prefix_count = {0: 1}
    current_sum = 0
    count = 0
    found_subarrays = []  # Track found subarrays for demonstration

    print("Processing each element:")
    print("-" * 70)

    for i, num in enumerate(nums):
        current_sum += num
        target = current_sum - k

        print(f"\nStep {i + 1}: Processing nums[{i}] = {num}")
        print(f"  Current prefix sum: {current_sum}")
        print(f"  Looking for: current_sum - k = {current_sum} - {k} = {target}")

        if target in prefix_count:
            occurrences = prefix_count[target]
            print(f"  ✓ Found {occurrences} occurrence(s) of prefix sum {target}")
            print(f"  → Adding {occurrences} subarray(s) ending at index {i}")
            count += occurrences

            # Track found subarrays for demonstration
            if occurrences > 0:
                # Find starting indices (this is for demo only, not needed in actual solution)
                for j in range(i + 1):
                    subarray_sum = sum(nums[j:i+1])
                    if subarray_sum == k:
                        found_subarrays.append((j, i, nums[j:i+1]))
                        print(f"     Subarray nums[{j}..{i}] = {nums[j:i+1]} with sum {subarray_sum}")
        else:
            print(f"  ✗ Prefix sum {target} not found in map")

        # Update hash map
        prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1
        print(f"  Updated map: {dict(sorted(prefix_count.items()))}")
        print(f"  Total count so far: {count}")

    print("\n" + "=" * 70)
    print(f"Final Result: {count} subarray(s) with sum = {k}")
    print("=" * 70)

    if found_subarrays:
        print("\nAll found subarrays:")
        for start, end, subarray in found_subarrays:
            print(f"  nums[{start}..{end}] = {subarray} → sum = {sum(subarray)}")

    return count


# Test cases
if __name__ == "__main__":
    print("Testing Subarray Sum Equals K:")
    print("=" * 70)

    # Test 1: Example 1
    nums1 = [1, 1, 1]
    k1 = 2
    result1 = subarraySum(nums1, k1)
    assert result1 == 2
    print(f"✓ Test 1: nums={nums1}, k={k1} → {result1} subarrays")

    # Test 2: Example 2
    nums2 = [1, 2, 3]
    k2 = 3
    result2 = subarraySum(nums2, k2)
    assert result2 == 2
    print(f"✓ Test 2: nums={nums2}, k={k2} → {result2} subarrays")

    # Test 3: Example 3 (with negatives)
    nums3 = [1, -1, 1, -1]
    k3 = 0
    result3 = subarraySum(nums3, k3)
    assert result3 == 4
    print(f"✓ Test 3: nums={nums3}, k={k3} → {result3} subarrays")

    # Test 4: Single element equal to k
    nums4 = [5]
    k4 = 5
    result4 = subarraySum(nums4, k4)
    assert result4 == 1
    print(f"✓ Test 4: nums={nums4}, k={k4} → {result4} subarray")

    # Test 5: Single element not equal to k
    nums5 = [3]
    k5 = 5
    result5 = subarraySum(nums5, k5)
    assert result5 == 0
    print(f"✓ Test 5: nums={nums5}, k={k5} → {result5} subarrays")

    # Test 6: All elements sum to k
    nums6 = [1, 2, 3, 4]
    k6 = 10
    result6 = subarraySum(nums6, k6)
    assert result6 == 1
    print(f"✓ Test 6: nums={nums6}, k={k6} → {result6} subarray")

    # Test 7: No subarrays sum to k
    nums7 = [1, 2, 3]
    k7 = 10
    result7 = subarraySum(nums7, k7)
    assert result7 == 0
    print(f"✓ Test 7: nums={nums7}, k={k7} → {result7} subarrays")

    # Test 8: k = 0 with zeros
    nums8 = [0, 0, 0]
    k8 = 0
    result8 = subarraySum(nums8, k8)
    assert result8 == 6  # [0], [0], [0], [0,0], [0,0], [0,0,0]
    print(f"✓ Test 8: nums={nums8}, k={k8} → {result8} subarrays")

    # Test 9: Negative numbers
    nums9 = [-1, -1, 1]
    k9 = 0
    result9 = subarraySum(nums9, k9)
    assert result9 == 1  # [-1, -1, 1, 1]
    print(f"✓ Test 9: nums={nums9}, k={k9} → {result9} subarray")

    # Test 10: Large positive k
    nums10 = [1, 2, 3, 4, 5]
    k10 = 15
    result10 = subarraySum(nums10, k10)
    assert result10 == 1  # [1,2,3,4,5]
    print(f"✓ Test 10: nums={nums10}, k={k10} → {result10} subarray")

    # Test 11: Duplicates in array
    nums11 = [3, 4, 7, 2, -3, 1, 4, 2]
    k11 = 7
    result11 = subarraySum(nums11, k11)
    assert result11 == 4  # [7], [3,4], [7,2,-3,1], [2,-3,1,4,2,1]
    print(f"✓ Test 11: nums={nums11}, k={k11} → {result11} subarrays")

    # Test 12: Verify brute force matches optimized
    nums12 = [1, 2, 3, -2, 1]
    k12 = 3
    result_optimal = subarraySum(nums12, k12)
    result_brute = subarraySum_brute_force(nums12, k12)
    result_prefix = subarraySum_prefix_array(nums12, k12)
    assert result_optimal == result_brute == result_prefix
    print(f"✓ Test 12: All approaches match → {result_optimal} subarrays")

    # Detailed walkthrough
    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - Example 1")
    print("=" * 70)
    subarraySum_verbose([1, 1, 1], 2)

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - Example 2")
    print("=" * 70)
    subarraySum_verbose([1, 2, 3], 3)

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - With Negatives")
    print("=" * 70)
    subarraySum_verbose([1, -1, 1, -1], 0)

    print("\n" + "=" * 70)
    print("Complexity Analysis:")
    print("=" * 70)
    print("\n1. Optimal Solution (Prefix Sum + Hash Map):")
    print("   Time Complexity: O(n)")
    print("     - Single pass through array")
    print("     - Hash map operations (insert, lookup) are O(1)")
    print("     - Total: O(n)")
    print("   Space Complexity: O(n)")
    print("     - Hash map can store up to n different prefix sums")
    print("     - Worst case: all prefix sums are unique")

    print("\n2. Brute Force:")
    print("   Time Complexity: O(n²)")
    print("     - Outer loop: n iterations")
    print("     - Inner loop: average n/2 iterations")
    print("     - Total: O(n²)")
    print("   Space Complexity: O(1)")
    print("     - Only uses a few variables")

    print("\n3. Prefix Array (without hash map):")
    print("   Time Complexity: O(n²)")
    print("     - Build prefix array: O(n)")
    print("     - Check all pairs: O(n²)")
    print("     - Total: O(n²)")
    print("   Space Complexity: O(n)")
    print("     - Prefix array of size n")

    print("\n" + "=" * 70)
    print("Key Algorithm Insights:")
    print("=" * 70)
    print("\n1. Why Prefix Sum?")
    print("   - Need to calculate sum of subarray nums[i..j] efficiently")
    print("   - Prefix sum allows O(1) range sum calculation")
    print("   - sum(nums[i..j]) = prefix[j+1] - prefix[i]")

    print("\n2. Why Hash Map?")
    print("   - Instead of checking all pairs (i, j), we optimize lookups")
    print("   - For each j, we ask: 'How many i satisfy prefix[j] - prefix[i] = k?'")
    print("   - Rearrange: 'How many i have prefix[i] = prefix[j] - k?'")
    print("   - Hash map answers this in O(1) time")

    print("\n3. Why {0: 1} initialization?")
    print("   - Represents the empty prefix (before any elements)")
    print("   - Allows subarrays starting from index 0 to be counted")
    print("   - Example: nums=[3], k=3 → current_sum=3, need prefix_sum=0")

    print("\n4. Why count occurrences, not just presence?")
    print("   - Same prefix sum can occur multiple times")
    print("   - Example: nums=[1,2,-1,3], k=3")
    print("   - prefix_sum=3 occurs twice (after index 1 and index 3)")
    print("   - Each occurrence creates a valid subarray")

    print("\n5. Mathematical Foundation:")
    print("   - If prefix[j] - prefix[i] = k")
    print("   - Then: (nums[0]+...+nums[j]) - (nums[0]+...+nums[i-1]) = k")
    print("   - Simplifies to: nums[i]+...+nums[j] = k")
    print("   - This is exactly what we're looking for!")

    print("\n" + "=" * 70)
    print("Visual Example: nums = [3, 4, 7, -2, 1], k = 7")
    print("=" * 70)
    print("\nBuilding prefix sums and checking for target:")
    print()
    print("Index:        0   1   2   3   4")
    print("nums:        [3,  4,  7, -2,  1]")
    print("prefix_sum:   3   7  14  12  13")
    print()
    print("At each step, looking for (current_sum - k):")
    print()
    print("i=0: current_sum=3,  looking for 3-7=-4   (not found)")
    print("     map = {0:1, 3:1}")
    print()
    print("i=1: current_sum=7,  looking for 7-7=0    (found! count=1)")
    print("     → Found subarray nums[0..1] = [3,4]")
    print("     map = {0:1, 3:1, 7:1}")
    print()
    print("i=2: current_sum=14, looking for 14-7=7   (found! count=2)")
    print("     → Found subarray nums[2..2] = [7]")
    print("     map = {0:1, 3:1, 7:1, 14:1}")
    print()
    print("i=3: current_sum=12, looking for 12-7=5   (not found)")
    print("     map = {0:1, 3:1, 7:1, 14:1, 12:1}")
    print()
    print("i=4: current_sum=13, looking for 13-7=6   (not found)")
    print("     map = {0:1, 3:1, 7:1, 14:1, 12:1, 13:1}")
    print()
    print("Result: 2 subarrays found → [3,4] and [7]")

    print("\n" + "=" * 70)
    print("Common Mistakes:")
    print("=" * 70)
    print("\n❌ Forgetting to initialize with {0: 1}")
    print("   → Misses subarrays starting from index 0")
    print("✓ Always start with prefix_count = {0: 1}")

    print("\n❌ Using prefix_count[current_sum - k] directly without checking")
    print("   → KeyError if key doesn't exist")
    print("✓ Check 'if current_sum - k in prefix_count' first")

    print("\n❌ Updating hash map before checking for target")
    print("   → Can count the same subarray twice")
    print("✓ Check first, then update")

    print("\n❌ Storing index instead of count")
    print("   → Misses duplicate prefix sums")
    print("✓ Store count: prefix_count[sum] += 1")

    print("\n❌ Trying to track actual subarrays")
    print("   → Unnecessary complexity and space")
    print("✓ Only count them, don't store them")

    print("\n" + "=" * 70)
    print("Interview Tips:")
    print("=" * 70)
    print("\n• Clarify: 'Can the array contain negative numbers?' (Yes!)")
    print("• Mention brute force O(n²) first to show you understand the problem")
    print("• Explain the prefix sum concept clearly")
    print("• Walk through the hash map optimization logic")
    print("• Draw a simple example on the whiteboard")
    print("• Discuss why we need {0: 1} initialization")
    print("• Test with edge cases: single element, all zeros, negatives")
    print("• Time: O(n), Space: O(n) - excellent tradeoff")

    print("\n" + "=" * 70)
    print("Follow-up Questions:")
    print("=" * 70)

    print("\nQ1: Can you find the longest subarray with sum k?")
    print("A: Store prefix_sum -> first_index instead of count.")
    print("   When we find current_sum - k, calculate length.")
    print("   Time: O(n), Space: O(n)")

    print("\nQ2: What if we need subarrays divisible by k?")
    print("A: Store remainders (current_sum % k) instead of sums.")
    print("   Handle negative remainders: remainder = (sum % k + k) % k")
    print("   Same O(n) solution!")

    print("\nQ3: Can you do this with O(1) space?")
    print("A: No. Hash map is essential for O(n) time.")
    print("   Without it, we're back to O(n²) with nested loops.")

    print("\nQ4: What if array is sorted?")
    print("A: If all positive, can use sliding window.")
    print("   But with negatives, still need hash map approach.")

    print("\nQ5: How would you handle 2D arrays?")
    print("A: Fix top and bottom rows, reduce to 1D problem.")
    print("   Apply this algorithm on column sums.")
    print("   Time: O(m²n) for m×n matrix")

    print("\n" + "=" * 70)
    print("Related LeetCode Problems:")
    print("=" * 70)
    print("\n• LC 525: Contiguous Array (0s and 1s, same concept)")
    print("• LC 523: Continuous Subarray Sum (divisible by k)")
    print("• LC 974: Subarray Sums Divisible by K (count variant)")
    print("• LC 930: Binary Subarrays With Sum (binary array)")
    print("• LC 437: Path Sum III (tree version)")
    print("• LC 1248: Count Nice Subarrays (odd numbers)")
    print("• LC 713: Subarray Product Less Than K (sliding window)")

    print("\n" + "=" * 70)
    print("Why This Problem is Important:")
    print("=" * 70)
    print("\n✓ Demonstrates prefix sum + hash map pattern perfectly")
    print("✓ Foundation for many subarray problems")
    print("✓ Shows space-time tradeoff (O(n) space for O(n) time)")
    print("✓ Tests understanding of hash maps for optimization")
    print("✓ Common in top tech company interviews")
    print("✓ Extends to many variants (2D, divisible, product, etc.)")
    print("✓ Great example of 'storing what you've seen' technique")

    print("\n" + "=" * 70)
    print("Key Takeaways:")
    print("=" * 70)
    print("\n1. Prefix sum reduces range query from O(n) to O(1)")
    print("2. Hash map stores 'what we've seen' for O(1) lookup")
    print("3. Together: O(n²) brute force → O(n) optimal")
    print("4. Pattern applies to many subarray sum problems")
    print("5. Initialize {0: 1} to handle subarrays from start")
    print("6. Count occurrences, not just presence")
    print("7. Always check before updating hash map")

    print("\n" + "=" * 70)
    print("All tests passed! 🎉")
    print("=" * 70)
