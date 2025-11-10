"""
LC 15 - 3Sum
Difficulty: Medium
Topics: Array, Two Pointers, Sorting
LeetCode 75: Yes (Most common two-pointers problem)

Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

Example 1:
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation:
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].

Example 2:
Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.

Example 3:
Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.

Constraints:
- 3 <= nums.length <= 3000
- -10^5 <= nums[i] <= 10^5

Interview Context:
- THE most common two-pointers interview question
- Tests understanding of sorting + two pointers
- Demonstrates duplicate handling
- Shows O(n²) optimization from O(n³) brute force
- Common at FAANG companies (Google, Amazon, Facebook)
- Often followed by 3Sum Closest, 4Sum variations
"""


def threeSum(nums):
    """
    Optimal two-pointers solution - O(n²) time, O(1) space.

    Time: O(n²) - O(n log n) for sort + O(n²) for two loops
    Space: O(1) - excluding output array

    Approach:
    1. Sort array to enable two pointers
    2. Fix first element, use two pointers for remaining two
    3. Skip duplicates at all levels to avoid duplicate triplets
    4. Move pointers based on sum comparison

    Key insight: Sorting allows us to use two pointers and skip duplicates efficiently!
    """
    nums.sort()  # O(n log n)
    result = []

    # Fix first element
    for i in range(len(nums) - 2):
        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        # Optimization: if smallest element > 0, no solution possible
        if nums[i] > 0:
            break

        # Two pointers for remaining elements
        left, right = i + 1, len(nums) - 1
        target = -nums[i]  # We want nums[left] + nums[right] = -nums[i]

        while left < right:
            current_sum = nums[left] + nums[right]

            if current_sum == target:
                result.append([nums[i], nums[left], nums[right]])

                # Skip duplicates for left pointer
                while left < right and nums[left] == nums[left + 1]:
                    left += 1

                # Skip duplicates for right pointer
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1

                # Move both pointers
                left += 1
                right -= 1

            elif current_sum < target:
                left += 1  # Need larger sum
            else:
                right -= 1  # Need smaller sum

    return result


def threeSum_verbose(nums):
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 70)
    print("3Sum - Detailed Walkthrough")
    print("=" * 70)
    print(f"Input array: {nums}")

    # Sort array
    nums.sort()
    print(f"After sorting: {nums}")
    print()

    result = []

    # Fix first element
    for i in range(len(nums) - 2):
        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:
            print(f"Skipping duplicate first element: {nums[i]}")
            continue

        # Optimization: early termination
        if nums[i] > 0:
            print(f"First element {nums[i]} > 0, no more solutions possible")
            break

        print(f"\nFixed first element: nums[{i}] = {nums[i]}")
        print(f"Target for two pointers: {-nums[i]}")
        print(f"Searching in subarray: {nums[i+1:]}")

        # Two pointers
        left, right = i + 1, len(nums) - 1

        while left < right:
            current_sum = nums[left] + nums[right]

            print(f"  Left={left} ({nums[left]}), Right={right} ({nums[right]}), Sum={current_sum}", end="")

            if current_sum == -nums[i]:
                triplet = [nums[i], nums[left], nums[right]]
                result.append(triplet)
                print(f" ✓ Found triplet: {triplet}")

                # Skip duplicates
                original_left = nums[left]
                while left < right and nums[left] == original_left:
                    left += 1
                    if left <= right:
                        print(f"    Skipping duplicate left: {original_left}")

                original_right = nums[right]
                while left < right and nums[right] == original_right:
                    right -= 1
                    if left <= right:
                        print(f"    Skipping duplicate right: {original_right}")

            elif current_sum < -nums[i]:
                print(" → Sum too small, move left++")
                left += 1
            else:
                print(" → Sum too large, move right--")
                right -= 1

    print("\n" + "=" * 70)
    print(f"Final result: {result}")
    print("=" * 70)

    return result


def threeSum_brute_force(nums):
    """
    Brute force approach - O(n³) time.

    Time: O(n³) - three nested loops
    Space: O(n) - for storing unique triplets in set

    This is too slow for large inputs but helps understand the problem.
    """
    result = set()  # Use set to avoid duplicates
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    # Sort triplet to ensure uniqueness
                    triplet = tuple(sorted([nums[i], nums[j], nums[k]]))
                    result.add(triplet)

    return [list(t) for t in result]


def threeSum_hashmap(nums):
    """
    Hash map approach - O(n²) time, O(n) space.

    Time: O(n²) - two nested loops
    Space: O(n) - for hash map

    Alternative approach using hash map instead of two pointers.
    Less space-efficient but doesn't require sorting.
    """
    result = []
    nums.sort()  # Still need to sort for duplicate handling

    for i in range(len(nums) - 2):
        # Skip duplicate first elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        seen = set()
        target = -nums[i]

        for j in range(i + 1, len(nums)):
            complement = target - nums[j]

            if complement in seen:
                result.append([nums[i], complement, nums[j]])

                # Skip duplicates for second element
                while j + 1 < len(nums) and nums[j] == nums[j + 1]:
                    j += 1

            seen.add(nums[j])

    return result


# Test cases
if __name__ == "__main__":
    print("Testing 3Sum Solution:")
    print("=" * 70)

    # Test 1: Standard case
    nums1 = [-1, 0, 1, 2, -1, -4]
    result1 = threeSum(nums1)
    expected1 = [[-1, -1, 2], [-1, 0, 1]]
    assert sorted(result1) == sorted(expected1)
    print(f"✓ Test 1: {nums1}")
    print(f"  Result: {result1}")

    # Test 2: No solution
    nums2 = [0, 1, 1]
    result2 = threeSum(nums2)
    assert result2 == []
    print(f"✓ Test 2: {nums2} → No triplets")

    # Test 3: All zeros
    nums3 = [0, 0, 0]
    result3 = threeSum(nums3)
    assert result3 == [[0, 0, 0]]
    print(f"✓ Test 3: {nums3} → [[0,0,0]]")

    # Test 4: Multiple solutions
    nums4 = [-2, 0, 1, 1, 2]
    result4 = threeSum(nums4)
    expected4 = [[-2, 0, 2], [-2, 1, 1]]
    assert sorted(result4) == sorted(expected4)
    print(f"✓ Test 4: {nums4} → {result4}")

    # Test 5: All negative
    nums5 = [-4, -1, -1, 0, 1, 2]
    result5 = threeSum(nums5)
    expected5 = [[-1, -1, 2], [-1, 0, 1]]
    assert sorted(result5) == sorted(expected5)
    print(f"✓ Test 5: {nums5} → {result5}")

    # Test 6: Large duplicates
    nums6 = [-1, -1, -1, 0, 1, 1, 1]
    result6 = threeSum(nums6)
    expected6 = [[-1, 0, 1]]
    assert sorted(result6) == sorted(expected6)
    print(f"✓ Test 6: {nums6} → {result6}")

    # Test 7: Minimum size
    nums7 = [0, 0, 0]
    result7 = threeSum(nums7)
    assert result7 == [[0, 0, 0]]
    print(f"✓ Test 7: Minimum size → [[0,0,0]]")

    # Test 8: Negative target
    nums8 = [-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6]
    result8 = threeSum(nums8)
    # Should have multiple valid triplets
    assert len(result8) > 0
    print(f"✓ Test 8: Complex array → {len(result8)} triplets")

    # Test 9: Single negative
    nums9 = [-1, 0, 1]
    result9 = threeSum(nums9)
    assert result9 == [[-1, 0, 1]]
    print(f"✓ Test 9: {nums9} → [[-1,0,1]]")

    # Test 10: All positive (no solution)
    nums10 = [1, 2, 3, 4, 5]
    result10 = threeSum(nums10)
    assert result10 == []
    print(f"✓ Test 10: All positive → No triplets")

    # Test 11: All negative (no solution)
    nums11 = [-5, -4, -3, -2, -1]
    result11 = threeSum(nums11)
    assert result11 == []
    print(f"✓ Test 11: All negative → No triplets")

    # Detailed walkthrough
    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH")
    print("=" * 70)

    nums_demo = [-1, 0, 1, 2, -1, -4]
    threeSum_verbose(nums_demo)

    # Compare approaches
    print("\n" + "=" * 70)
    print("COMPARING DIFFERENT APPROACHES")
    print("=" * 70)

    test_array = [-1, 0, 1, 2, -1, -4]

    import time

    # Brute force
    start = time.time()
    result_bf = threeSum_brute_force(test_array.copy())
    time_bf = time.time() - start
    print(f"Brute Force: {sorted(result_bf)} in {time_bf*1000:.4f}ms")

    # Hash map
    start = time.time()
    result_hm = threeSum_hashmap(test_array.copy())
    time_hm = time.time() - start
    print(f"Hash Map:    {sorted(result_hm)} in {time_hm*1000:.4f}ms")

    # Two pointers (optimal)
    start = time.time()
    result_tp = threeSum(test_array.copy())
    time_tp = time.time() - start
    print(f"Two Pointers: {sorted(result_tp)} in {time_tp*1000:.4f}ms")

    print("\n" + "=" * 70)
    print("Complexity Analysis:")
    print("=" * 70)
    print("Brute Force:")
    print("  Time:  O(n³) - three nested loops")
    print("  Space: O(n) - set to store unique triplets")
    print("  Issue: Too slow for n > 100")
    print()
    print("Hash Map:")
    print("  Time:  O(n²) - two nested loops")
    print("  Space: O(n) - hash map for complements")
    print("  Issue: Extra space required")
    print()
    print("Two Pointers (OPTIMAL):")
    print("  Time:  O(n²) - O(n log n) sort + O(n²) two loops")
    print("  Space: O(1) - excluding output array")
    print("  Benefit: Best space complexity, elegant duplicate handling")

    print("\n" + "=" * 70)
    print("Key Algorithm Insights:")
    print("=" * 70)
    print("1. Why Sort First?")
    print("   - Enables two-pointers technique (move based on sum)")
    print("   - Makes duplicate skipping trivial (consecutive duplicates)")
    print("   - Allows early termination (if nums[i] > 0)")
    print()
    print("2. Why O(n²) not O(n³)?")
    print("   - Outer loop: O(n) iterations")
    print("   - Inner two pointers: O(n) per iteration")
    print("   - Each pointer moves at most n times total")
    print("   - Total: O(n) × O(n) = O(n²)")
    print()
    print("3. Handling Duplicates:")
    print("   - Skip duplicate first elements: if nums[i] == nums[i-1]")
    print("   - Skip duplicate left: while nums[left] == nums[left+1]")
    print("   - Skip duplicate right: while nums[right] == nums[right-1]")
    print("   - This ensures unique triplets in result")
    print()
    print("4. Two Pointers Logic:")
    print("   - If sum < 0: need larger sum → left++")
    print("   - If sum > 0: need smaller sum → right--")
    print("   - If sum == 0: found triplet, skip duplicates, move both")
    print()
    print("5. Early Termination:")
    print("   - If nums[i] > 0 (first element), no solution possible")
    print("   - All remaining elements are positive")
    print("   - Sum of three positive numbers can't be 0")

    print("\n" + "=" * 70)
    print("Common Mistakes:")
    print("=" * 70)
    print("❌ Not sorting first → can't use two pointers")
    print("✓ Always sort: nums.sort()")
    print()
    print("❌ Forgetting to skip duplicates → duplicate triplets in result")
    print("✓ Skip at all three levels: i, left, right")
    print()
    print("❌ Using < instead of <= for duplicate check")
    print("✓ Use <= to ensure we process the element before skipping")
    print()
    print("❌ Moving only one pointer after finding match")
    print("✓ Move both left++ and right-- after skipping duplicates")
    print()
    print("❌ Not checking i > 0 before nums[i] == nums[i-1]")
    print("✓ Check i > 0 to avoid index out of bounds")
    print()
    print("❌ Forgetting early termination optimization")
    print("✓ If nums[i] > 0, break (no more solutions)")

    print("\n" + "=" * 70)
    print("Interview Tips:")
    print("=" * 70)
    print("• Start by explaining brute force O(n³) approach")
    print("• Mention sorting enables two pointers optimization")
    print("• Walk through duplicate handling clearly")
    print("• Explain why it's O(n²) not O(n³)")
    print("• Draw array and pointer movements")
    print("• Test with edge cases: all zeros, no solution, duplicates")
    print("• Discuss trade-offs: sorting cost vs. two pointers benefit")
    print("• Mention space optimization: O(1) excluding output")

    print("\n" + "=" * 70)
    print("Follow-up Questions:")
    print("=" * 70)
    print("Q: What if we can't sort the array?")
    print("A: Use hash map approach (O(n²) time, O(n) space)")
    print()
    print("Q: How would you solve 3Sum Closest?")
    print("A: Same approach, track closest sum instead of exact match")
    print()
    print("Q: How about 4Sum?")
    print("A: Add one more outer loop, use same two-pointers for last two")
    print("   Time: O(n³), Space: O(1)")
    print()
    print("Q: Can you optimize further?")
    print("A: O(n²) is optimal for comparison-based approach")
    print("   Could use hash map to avoid sorting but same time complexity")
    print()
    print("Q: How to handle duplicates without sorting?")
    print("A: Use set to store unique triplets (as tuples)")
    print("   Less efficient but works without sorting")

    print("\n" + "=" * 70)
    print("Related LeetCode Problems:")
    print("=" * 70)
    print("• LC 1: Two Sum (hash map, easier)")
    print("• LC 167: Two Sum II - Input Array Is Sorted (two pointers)")
    print("• LC 16: 3Sum Closest (similar approach)")
    print("• LC 18: 4Sum (extend to k-sum)")
    print("• LC 259: 3Sum Smaller (count triplets < target)")
    print("• LC 454: 4Sum II (hash map variation)")

    print("\n" + "=" * 70)
    print("Pattern Recognition:")
    print("=" * 70)
    print("3Sum is a template for many problems:")
    print("1. Fix one or more elements")
    print("2. Use two pointers for remaining elements")
    print("3. Sort to enable pointer movement logic")
    print("4. Skip duplicates systematically")
    print()
    print("This pattern extends to:")
    print("- k-Sum problems (k elements that sum to target)")
    print("- Closest sum problems")
    print("- Counting problems (how many triplets satisfy condition)")
    print("- Range problems (triplets in a range)")

    print("\n" + "=" * 70)
    print("Why This Problem Matters:")
    print("=" * 70)
    print("✓ Tests understanding of two-pointers technique")
    print("✓ Demonstrates optimization from O(n³) to O(n²)")
    print("✓ Shows systematic duplicate handling")
    print("✓ Combines sorting with two pointers")
    print("✓ Very common in interviews (especially FAANG)")
    print("✓ Template for many similar problems")
    print("✓ Tests edge case thinking")

    print("\n" + "=" * 70)
    print("Visual Example:")
    print("=" * 70)
    print("Array: [-1, 0, 1, 2, -1, -4]")
    print("After sort: [-4, -1, -1, 0, 1, 2]")
    print()
    print("Fix i=1 (nums[i]=-1):")
    print("[-4, -1, -1, 0, 1, 2]")
    print("      ^   L        R")
    print()
    print("Target for two pointers: -(-1) = 1")
    print()
    print("Step 1: L=2, R=5, sum=-1+2=1 ✓ Found [-1,-1,2]")
    print("Step 2: Skip duplicates, move both pointers")
    print("Step 3: L=3, R=4, sum=0+1=1 ✓ Found [-1,0,1]")
    print()
    print("Result: [[-1,-1,2], [-1,0,1]]")
