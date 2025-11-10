"""
LC 1 - Two Sum
Difficulty: Easy
Topics: Array, Hash Table
LeetCode 75: Yes (Fundamental hash table problem)
Interview Frequency: ⭐⭐⭐⭐⭐ Extremely High

Given an array of integers nums and an integer target, return indices of the two numbers
such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the
same element twice.

You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]

Constraints:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists.

Follow-up: Can you come up with an algorithm that is less than O(n²) time complexity?

Interview Context:
- Most famous hash table problem in coding interviews
- Tests understanding of complement lookup pattern
- Shows when hash tables reduce O(n²) to O(n)
- Often used as a warm-up question
- Foundation for 3Sum, 4Sum, and other multi-sum problems
- Asked at: Google, Amazon, Microsoft, Facebook, Apple, Bloomberg, etc.
"""


def two_sum_brute_force(nums, target):
    """
    Brute force approach - check all pairs.

    Time: O(n²) - nested loops check all pairs
    Space: O(1) - no extra data structures

    Approach:
    - Use two nested loops to check every pair
    - For each element, check if there's another element that sums to target
    - Return indices when found

    Why this is slow:
    - For every element, we scan the entire rest of the array
    - Redundant comparisons (we check each pair twice)
    - Can't exit early even if solution is near the start
    """
    n = len(nums)

    # Check all pairs (i, j) where i < j
    for i in range(n):
        for j in range(i + 1, n):
            # Check if this pair sums to target
            if nums[i] + nums[j] == target:
                return [i, j]

    # Should never reach here given problem guarantees
    return None


def two_sum_optimized(nums, target):
    """
    Optimized hash table approach - O(n) time!

    Time: O(n) - single pass through array
    Space: O(n) - hash table stores up to n elements

    Approach:
    1. Create a hash table to store {value → index}
    2. For each element, calculate its complement (target - element)
    3. Check if complement already exists in hash table
    4. If yes: found the pair! Return indices
    5. If no: add current element to hash table and continue

    Key insight:
    - We're looking for: nums[i] + nums[j] = target
    - Equivalently: nums[j] = target - nums[i]
    - Instead of searching for nums[j] in O(n), use hash table for O(1) lookup!

    Why hash table?
    - Need fast lookup: "Does complement exist?" → O(1) with hash table
    - Need to store index: Hash table maps value → index
    - One pass: As we scan, we build the hash table and check simultaneously
    """
    # Hash table: maps number → its index
    seen = {}

    # Scan through array once
    for i, num in enumerate(nums):
        # Calculate complement: what number do we need to reach target?
        complement = target - num

        # Check if we've seen the complement before
        if complement in seen:
            # Found it! Return indices (complement's index, current index)
            return [seen[complement], i]

        # Haven't found complement yet, store current number and its index
        seen[num] = i

    # Should never reach here given problem guarantees
    return None


def two_sum(nums, target):
    """
    Main solution - optimized hash table approach.
    This is the version you should present in an interview.
    """
    return two_sum_optimized(nums, target)


def two_sum_verbose(nums, target):
    """
    Verbose version with detailed step-by-step logging.

    This version shows exactly what's happening at each step,
    which is useful for:
    - Understanding the algorithm
    - Debugging
    - Explaining to interviewers
    """
    print("=" * 60)
    print(f"Two Sum Problem - Finding indices that sum to {target}")
    print("=" * 60)
    print(f"Input array: {nums}")
    print(f"Target: {target}")
    print("\nUsing hash table approach (O(n) time):")
    print("-" * 60)

    seen = {}
    print(f"Initial hash table: {seen}")
    print()

    for i, num in enumerate(nums):
        complement = target - num

        print(f"Step {i + 1}:")
        print(f"  Current index: {i}")
        print(f"  Current number: {num}")
        print(f"  Complement needed: {complement} (because {target} - {num} = {complement})")

        if complement in seen:
            complement_index = seen[complement]
            print(f"  ✓ FOUND! Complement {complement} exists at index {complement_index}")
            print(f"  Verification: nums[{complement_index}] + nums[{i}] = {nums[complement_index]} + {num} = {nums[complement_index] + num}")
            print(f"  Solution: [{complement_index}, {i}]")
            print("=" * 60)
            return [complement_index, i]
        else:
            print(f"  Complement {complement} not in hash table yet")
            print(f"  Adding {num} → {i} to hash table")
            seen[num] = i
            print(f"  Updated hash table: {seen}")

        print()

    print("No solution found (should not happen given problem constraints)")
    print("=" * 60)
    return None


def two_sum_with_duplicates_explanation(nums, target):
    """
    Special version that explains how duplicates are handled.

    Common interview question: "What if there are duplicate values?"

    Answer: The hash table approach handles duplicates correctly!
    - If duplicate can't be used: we add it AFTER checking, so we won't find itself
    - If duplicate must be used: second occurrence will find first occurrence in hash table
    """
    print("=" * 60)
    print("Explaining Duplicate Handling")
    print("=" * 60)
    print(f"Input: {nums}, target: {target}")
    print()

    seen = {}

    for i, num in enumerate(nums):
        complement = target - num
        print(f"Step {i + 1}: num={num}, complement={complement}")

        if complement in seen:
            print(f"  Found complement {complement} at index {seen[complement]}")
            if seen[complement] == i:
                print(f"  Note: This is the SAME element (can't use same element twice)")
            else:
                print(f"  This is a DIFFERENT element ✓")
            print(f"  Solution: [{seen[complement]}, {i}]")
            return [seen[complement], i]
        else:
            print(f"  Complement not found, adding {num} → {i}")
            seen[num] = i
            print(f"  Hash table: {seen}")

        print()

    return None


# Test cases
if __name__ == "__main__":
    print("Testing Two Sum Solutions:")
    print("=" * 60)

    # Test 1: Standard case from example
    nums1 = [2, 7, 11, 15]
    target1 = 9
    result1 = two_sum(nums1, target1)
    assert result1 == [0, 1]
    print(f"✓ Test 1: {nums1}, target={target1} → {result1}")

    # Test 2: Solution in middle
    nums2 = [3, 2, 4]
    target2 = 6
    result2 = two_sum(nums2, target2)
    assert result2 == [1, 2]
    print(f"✓ Test 2: {nums2}, target={target2} → {result2}")

    # Test 3: Duplicate values (need to use both)
    nums3 = [3, 3]
    target3 = 6
    result3 = two_sum(nums3, target3)
    assert result3 == [0, 1]
    print(f"✓ Test 3: {nums3}, target={target3} → {result3}")

    # Test 4: Negative numbers
    nums4 = [-1, -2, -3, -4, -5]
    target4 = -8
    result4 = two_sum(nums4, target4)
    assert result4 == [2, 4]  # -3 + -5 = -8
    print(f"✓ Test 4: {nums4}, target={target4} → {result4}")

    # Test 5: Mixed positive and negative
    nums5 = [-3, 4, 3, 90]
    target5 = 0
    result5 = two_sum(nums5, target5)
    assert result5 == [0, 2]  # -3 + 3 = 0
    print(f"✓ Test 5: {nums5}, target={target5} → {result5}")

    # Test 6: Large numbers
    nums6 = [1000000, 2000000, 3000000]
    target6 = 5000000
    result6 = two_sum(nums6, target6)
    assert result6 == [1, 2]
    print(f"✓ Test 6: {nums6}, target={target6} → {result6}")

    # Test 7: Zero in array
    nums7 = [0, 4, 3, 0]
    target7 = 0
    result7 = two_sum(nums7, target7)
    assert result7 == [0, 3]  # 0 + 0 = 0
    print(f"✓ Test 7: {nums7}, target={target7} → {result7}")

    # Test 8: Solution at start
    nums8 = [5, 75, 25]
    target8 = 80
    result8 = two_sum(nums8, target8)
    assert result8 == [0, 1]
    print(f"✓ Test 8: {nums8}, target={target8} → {result8}")

    # Test 9: Solution at end
    nums9 = [1, 2, 3, 4, 5]
    target9 = 9
    result9 = two_sum(nums9, target9)
    assert result9 == [3, 4]  # 4 + 5 = 9
    print(f"✓ Test 9: {nums9}, target={target9} → {result9}")

    # Test 10: Two elements only
    nums10 = [10, 20]
    target10 = 30
    result10 = two_sum(nums10, target10)
    assert result10 == [0, 1]
    print(f"✓ Test 10: {nums10}, target={target10} → {result10}")

    # Test 11: Duplicate values in array (but not the solution)
    nums11 = [3, 3, 2, 4]
    target11 = 6
    result11 = two_sum(nums11, target11)
    # Could be [0, 1] or [2, 3] depending on which pair found first
    assert result11 == [0, 1] or result11 == [2, 3]
    print(f"✓ Test 11: {nums11}, target={target11} → {result11}")

    # Test 12: Compare brute force vs optimized
    nums12 = [2, 7, 11, 15]
    target12 = 9
    result_brute = two_sum_brute_force(nums12, target12)
    result_optimized = two_sum_optimized(nums12, target12)
    assert result_brute == result_optimized == [0, 1]
    print(f"✓ Test 12: Brute force and optimized agree: {result_brute}")

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 1")
    print("=" * 60)

    nums_demo = [2, 7, 11, 15]
    target_demo = 9
    two_sum_verbose(nums_demo, target_demo)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 2 (with duplicates)")
    print("=" * 60)

    nums_demo2 = [3, 3]
    target_demo2 = 6
    two_sum_verbose(nums_demo2, target_demo2)

    print("\n" + "=" * 60)
    print("EXPLAINING DUPLICATE HANDLING")
    print("=" * 60)

    nums_dup = [3, 2, 3]
    target_dup = 6
    two_sum_with_duplicates_explanation(nums_dup, target_dup)

    print("\n" + "=" * 60)
    print("Complexity Analysis")
    print("=" * 60)

    print("\n1. BRUTE FORCE APPROACH:")
    print("   Time Complexity: O(n²)")
    print("   - Outer loop: n iterations")
    print("   - Inner loop: n-1, n-2, ..., 1 iterations")
    print("   - Total: n(n-1)/2 = O(n²) comparisons")
    print()
    print("   Space Complexity: O(1)")
    print("   - Only use two loop variables")
    print("   - No extra data structures")
    print()
    print("   Why it's slow:")
    print("   - For array of 10,000 elements: ~50 million comparisons!")
    print("   - Can't exit early")
    print("   - Redundant work checking same pairs")

    print("\n2. OPTIMIZED HASH TABLE APPROACH:")
    print("   Time Complexity: O(n)")
    print("   - Single pass through array: n iterations")
    print("   - Each hash table lookup: O(1) average")
    print("   - Each hash table insert: O(1) average")
    print("   - Total: O(n) × O(1) = O(n)")
    print()
    print("   Space Complexity: O(n)")
    print("   - Hash table stores up to n elements")
    print("   - In worst case, solution is last pair → hash table has n-1 entries")
    print()
    print("   Why it's fast:")
    print("   - For array of 10,000 elements: only ~10,000 operations!")
    print("   - Hash table gives O(1) lookup instead of O(n) scanning")
    print("   - Can exit as soon as solution found")
    print()
    print("   Trade-off:")
    print("   - Trade space (O(n) hash table) for time (O(n) vs O(n²))")
    print("   - This is almost always worth it!")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights")
    print("=" * 60)

    print("\n1. The Complement Pattern:")
    print("   - Instead of asking 'Does nums[j] exist such that nums[i] + nums[j] = target?'")
    print("   - Rephrase as: 'Does (target - nums[i]) exist in the array?'")
    print("   - This transforms search into a lookup problem")
    print("   - Hash table gives O(1) lookup → huge speedup!")

    print("\n2. One-Pass Algorithm:")
    print("   - Don't need to build entire hash table first")
    print("   - As we scan, check if complement exists in what we've seen so far")
    print("   - Then add current element to hash table")
    print("   - This prevents finding same element twice")

    print("\n3. Index Tracking:")
    print("   - Hash table maps: value → index")
    print("   - When we find complement, hash table tells us WHERE it is")
    print("   - Return indices, not values (problem requirement)")

    print("\n4. Handling Duplicates:")
    print("   - Hash table will overwrite duplicate values")
    print("   - But this is OK! We check BEFORE adding")
    print("   - If we need to use duplicate: second occurrence finds first")
    print("   - If we don't need duplicate: later index overwrites earlier")

    print("\n" + "=" * 60)
    print("Common Mistakes")
    print("=" * 60)

    print("\n❌ Mistake 1: Returning values instead of indices")
    print("   # Wrong:")
    print("   return [nums[i], nums[j]]")
    print()
    print("   # Correct:")
    print("   return [i, j]")

    print("\n❌ Mistake 2: Using same element twice")
    print("   # Wrong: might return [0, 0] if nums[0] * 2 == target")
    print("   for i in range(len(nums)):")
    print("       if target - nums[i] in seen:")
    print("           return [seen[target - nums[i]], i]")
    print("       seen[nums[i]] = i  # Add AFTER checking")

    print("\n❌ Mistake 3: Checking before we've built the hash table")
    print("   # Wrong: Build hash table first, then search")
    print("   seen = {num: i for i, num in enumerate(nums)}")
    print("   for i, num in enumerate(nums):")
    print("       if target - num in seen:")
    print("           return [i, seen[target - num]]")
    print()
    print("   # Problem: Might return same index twice!")

    print("\n❌ Mistake 4: Not considering negative numbers or zero")
    print("   # Common oversight: assuming all numbers are positive")
    print("   # The algorithm works for ANY integers (negative, zero, positive)")

    print("\n❌ Mistake 5: Trying to optimize space to O(1)")
    print("   # Can't do better than O(n) space for O(n) time")
    print("   # Sorting + two pointers is O(n log n) time, O(1) space")
    print("   # But that's slower than hash table approach!")

    print("\n" + "=" * 60)
    print("Interview Tips")
    print("=" * 60)

    print("\n1. Start with Brute Force:")
    print("   • Show you understand the problem")
    print("   • Explain O(n²) nested loops")
    print("   • Then immediately say 'We can do better with a hash table'")

    print("\n2. Explain the Complement Insight:")
    print("   • 'Instead of searching for the second number, I'll look for target - current'")
    print("   • 'Hash table gives me O(1) lookup instead of O(n) search'")
    print("   • This shows you understand WHY hash tables help")

    print("\n3. Walk Through an Example:")
    print("   • Draw the hash table as you build it")
    print("   • Show what you check and what you add at each step")
    print("   • Demonstrate on [2, 7, 11, 15] with target 9")

    print("\n4. Discuss Trade-offs:")
    print("   • 'I'm trading O(n) extra space for O(n) time instead of O(n²)'")
    print("   • 'Hash table lookup is O(1) average, O(n) worst case'")
    print("   • 'In practice, hash collisions are rare with good hash function'")

    print("\n5. Handle Edge Cases:")
    print("   • Mention: duplicates, negative numbers, zero")
    print("   • Explain why the algorithm handles them correctly")
    print("   • State assumptions: 'Problem guarantees exactly one solution'")

    print("\n6. Code Cleanly:")
    print("   • Use meaningful variable names (complement, seen, target)")
    print("   • Add comments for key steps")
    print("   • Check if complement exists BEFORE adding to hash table")

    print("\n" + "=" * 60)
    print("Follow-up Questions")
    print("=" * 60)

    print("\nQ1: What if there are multiple solutions?")
    print("A: Return any valid pair. Hash table approach returns first found.")
    print("   To find all: continue scanning and collect all valid pairs → O(n²) worst case")

    print("\nQ2: What if the array is sorted?")
    print("A: Can use two pointers (left/right) instead of hash table:")
    print("   - Start at both ends")
    print("   - If sum < target: move left pointer right")
    print("   - If sum > target: move right pointer left")
    print("   - Still O(n) time but O(1) space!")

    print("\nQ3: What if we can't use extra space?")
    print("A: If array can be modified (sort it), use two pointers → O(1) space")
    print("   But: O(n log n) time for sorting (slower than hash table)")
    print("   Also: loses original indices (need to track separately)")

    print("\nQ4: How would you do Three Sum?")
    print("A: Fix one element, find Two Sum for remaining with target = -fixed_element")
    print("   - Sort array first")
    print("   - For each element, use two pointers on rest")
    print("   - O(n²) time, O(1) space (excluding output)")

    print("\nQ5: What about Four Sum? K Sum?")
    print("A: Can generalize to K Sum problem:")
    print("   - Fix k-2 elements")
    print("   - Use Two Sum on remaining")
    print("   - Time: O(n^(k-1))")

    print("\nQ6: What if numbers are very large?")
    print("A: Hash table still works! Python handles big integers automatically.")
    print("   Potential concern: target - num might overflow in other languages")
    print("   Solution: check for overflow or use long/BigInteger")

    print("\nQ7: Can you do this without hash table?")
    print("A: Yes, but slower:")
    print("   - Brute force: O(n²) time, O(1) space")
    print("   - Sort + two pointers: O(n log n) time, O(1) space")
    print("   Hash table is optimal: O(n) time, O(n) space")

    print("\n" + "=" * 60)
    print("Why This Problem is Important")
    print("=" * 60)

    print("\n1. Demonstrates Hash Table Power:")
    print("   • Most direct example of O(n²) → O(n) optimization")
    print("   • Shows complement/target pattern")
    print("   • Foundation for understanding hash table benefits")

    print("\n2. Foundation for Other Problems:")
    print("   • 3Sum, 4Sum, K Sum")
    print("   • Two Sum II (sorted array)")
    print("   • Two Sum III (data structure design)")
    print("   • Two Sum IV (binary search tree)")
    print("   • Subarray sum patterns")

    print("\n3. Tests Multiple Skills:")
    print("   • Hash table usage")
    print("   • Time-space trade-offs")
    print("   • Edge case handling")
    print("   • Code clarity and communication")

    print("\n4. Common in Real Interviews:")
    print("   • Used as warm-up or screening question")
    print("   • Tests if candidate knows basic data structures")
    print("   • Often followed by harder variations")
    print("   • Asked at nearly every major tech company")

    print("\n" + "=" * 60)
    print("Related LeetCode Problems")
    print("=" * 60)

    print("\n• LC 167: Two Sum II - Input Array Is Sorted (Easy)")
    print("  → Use two pointers instead of hash table")

    print("\n• LC 170: Two Sum III - Data Structure Design (Easy)")
    print("  → Design a data structure supporting add() and find()")

    print("\n• LC 653: Two Sum IV - Input is a BST (Easy)")
    print("  → Find pair in binary search tree")

    print("\n• LC 15: 3Sum (Medium)")
    print("  → Find all unique triplets that sum to zero")

    print("\n• LC 18: 4Sum (Medium)")
    print("  → Find all unique quadruplets that sum to target")

    print("\n• LC 454: 4Sum II (Medium)")
    print("  → Four arrays, count tuples with sum = 0")

    print("\n• LC 560: Subarray Sum Equals K (Medium)")
    print("  → Count subarrays with given sum (prefix sum + hash table)")

    print("\n• LC 1: Two Sum (Easy) ← YOU ARE HERE")
    print("  → The original and most fundamental!")

    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)

    print("\nTwo Sum is THE fundamental hash table problem because:")
    print("  ✓ Shows complement/target pattern clearly")
    print("  ✓ Demonstrates O(n²) → O(n) optimization")
    print("  ✓ Teaches one-pass algorithm technique")
    print("  ✓ Foundation for many other problems")
    print("  ✓ Tests understanding of hash table benefits")
    print("  ✓ Simple to understand, powerful to master")

    print("\nKey takeaway:")
    print("  When you need to find pairs/complements, think hash table!")
    print("  Trade O(n) space for O(n) time → almost always worth it")

    print("\n" + "=" * 60)
    print("All tests passed! ✓")
    print("=" * 60)
