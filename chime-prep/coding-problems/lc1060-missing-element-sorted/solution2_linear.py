"""
Missing Element in Sorted Array - Approach 2: Linear Scan
Time: O(n), Space: O(1)

Simple linear scan to find kth missing number.
"""

def missingElement(nums: list[int], k: int) -> int:
    """
    Find kth missing number using linear scan.

    Time: O(n)
    Space: O(1)
    """
    n = len(nums)

    # Scan through array to find where kth missing falls
    for i in range(n - 1):
        # Count missing between nums[i] and nums[i+1]
        gap = nums[i + 1] - nums[i] - 1

        if gap >= k:
            # kth missing is in this gap
            return nums[i] + k

        # Reduce k by the gap
        k -= gap

    # kth missing is after the last element
    return nums[-1] + k


def missingElement_verbose(nums: list[int], k: int) -> int:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Finding {k}th missing number in {nums} (Linear)")
    print(f"{'='*60}")

    n = len(nums)
    original_k = k

    print(f"\nScanning array:")
    print(f"{'='*60}")

    for i in range(n - 1):
        current, next_val = nums[i], nums[i + 1]
        gap = next_val - current - 1

        print(f"\nIndex {i}:")
        print(f"  Current: {current}, Next: {next_val}")
        print(f"  Gap: {next_val} - {current} - 1 = {gap}")
        print(f"  k remaining: {k}")

        if gap > 0:
            missing_in_gap = list(range(current + 1, next_val))
            print(f"  Missing in gap: {missing_in_gap}")

        if gap >= k:
            result = current + k
            print(f"\n{k} <= {gap}, so {k}th missing is in this gap")
            print(f"  Result: {current} + {k} = {result}")
            print(f"\nVerification:")
            print(f"  Original k: {original_k}")
            print(f"  Found at: nums[{i}] + {k}")
            print(f"{'='*60}")
            return result

        if gap > 0:
            print(f"  Reduce k: {k} - {gap} = {k - gap}")

        k -= gap

    # kth missing is after the last element
    result = nums[-1] + k
    print(f"\n{k} missing numbers remain after array")
    print(f"  Result: {nums[-1]} + {k} = {result}")

    print(f"\nVerification:")
    print(f"  Original k: {original_k}")
    print(f"  Missing after last element: {k}")
    print(f"{'='*60}")
    return result


def missingElement_detailed(nums: list[int], k: int) -> int:
    """
    Extra detailed version showing all missing numbers.
    """
    print(f"\n{'='*60}")
    print(f"EXTRA DETAILED: Finding {k}th missing")
    print(f"Input: nums = {nums}, k = {k}")
    print(f"{'='*60}")

    # Generate all missing numbers
    all_missing = []

    print(f"\nGenerating all missing numbers:")
    for i in range(len(nums) - 1):
        start, end = nums[i], nums[i + 1]
        gap_missing = list(range(start + 1, end))
        if gap_missing:
            print(f"  Between {start} and {end}: {gap_missing}")
            all_missing.extend(gap_missing)

    print(f"\nMissing within array range: {all_missing}")

    if len(all_missing) >= k:
        result = all_missing[k - 1]
        print(f"\n{k}th missing (1-indexed): {result}")
    else:
        remaining = k - len(all_missing)
        result = nums[-1] + remaining
        print(f"\nNeed {remaining} more beyond array")
        print(f"Result: {nums[-1]} + {remaining} = {result}")

    print(f"{'='*60}")
    return result


# Test cases
if __name__ == "__main__":
    print("Testing Linear Scan Solution:")
    print("=" * 60)

    # Test 1: Basic cases
    assert missingElement([4,7,9,10], 1) == 5
    assert missingElement([4,7,9,10], 3) == 8
    print("✓ Test 1: Basic cases")

    # Test 2: Missing beyond array
    assert missingElement([1,2,4], 3) == 6
    print("✓ Test 2: Missing beyond array")

    # Test 3: Large gaps
    assert missingElement([1,10,100], 50) == 60
    print("✓ Test 3: Large gaps")

    # Test 4: Consecutive array
    assert missingElement([1,2,3,4], 1) == 5
    print("✓ Test 4: Consecutive array")

    # Test 5: Single gap
    assert missingElement([5,10], 2) == 7
    print("✓ Test 5: Single gap")

    # Detailed walkthroughs
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Test 1")
    print("=" * 60)
    missingElement_verbose([4,7,9,10], 1)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Test 2")
    print("=" * 60)
    missingElement_verbose([4,7,9,10], 3)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Beyond Array")
    print("=" * 60)
    missingElement_verbose([1,2,4], 3)

    print("\n" + "=" * 60)
    print("EXTRA DETAILED - All Missing Numbers")
    print("=" * 60)
    missingElement_detailed([4,7,9,10], 1)
    missingElement_detailed([4,7,9,10], 3)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n)")
    print("  - Scan through array once: O(n)")
    print("  - Each iteration: O(1) calculation")
    print("\nSpace Complexity: O(1)")
    print("  - Only using constant extra space")
    print("  - k is modified in place")
    print("\nKey Logic:")
    print("  - For each pair (nums[i], nums[i+1]):")
    print("    - Gap = nums[i+1] - nums[i] - 1")
    print("    - If gap >= k: result is nums[i] + k")
    print("    - Otherwise: reduce k by gap, continue")
    print("  - If k > 0 after loop: result is nums[-1] + k")
    print("\nAdvantages:")
    print("  - Simpler logic than binary search")
    print("  - Easier to code under pressure")
    print("  - Natural progression through array")
    print("\nDisadvantages:")
    print("  - O(n) instead of O(log n)")
    print("  - Not optimal for large arrays")
    print("\nWhen to use:")
    print("  - Small arrays (n < 100)")
    print("  - When clarity is more important than speed")
    print("  - As a starting solution before optimizing")
    print("  - Good for explaining the problem")
