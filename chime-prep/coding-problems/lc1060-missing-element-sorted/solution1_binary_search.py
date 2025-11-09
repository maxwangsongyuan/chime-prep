"""
Missing Element in Sorted Array - Approach 1: Binary Search
Time: O(log n), Space: O(1)

Find kth missing number using binary search.
"""

def missingElement(nums: list[int], k: int) -> int:
    """
    Find kth missing number using binary search.

    Time: O(log n)
    Space: O(1)
    """
    def missing_count(idx: int) -> int:
        """Count of missing numbers up to index idx."""
        return (nums[idx] - nums[0]) - idx

    n = len(nums)

    # If kth missing is after the last element
    if missing_count(n - 1) < k:
        return nums[-1] + (k - missing_count(n - 1))

    # Binary search for rightmost index where missing_count < k
    left, right = 0, n - 1

    while left < right:
        mid = left + (right - left) // 2

        if missing_count(mid) < k:
            left = mid + 1
        else:
            right = mid

    # At this point, left is the first index where missing_count >= k
    # So the answer is nums[left-1] + (k - missing_count(left-1))
    return nums[left - 1] + (k - missing_count(left - 1))


def missingElement_verbose(nums: list[int], k: int) -> int:
    """
    Verbose version with detailed logging.
    """
    print(f"\n{'='*60}")
    print(f"Finding {k}th missing number in {nums}")
    print(f"{'='*60}")

    def missing_count(idx: int) -> int:
        """Count of missing numbers up to index idx."""
        count = (nums[idx] - nums[0]) - idx
        print(f"  missing_count({idx}): ({nums[idx]} - {nums[0]}) - {idx} = {count}")
        return count

    n = len(nums)

    print(f"\nArray analysis:")
    print(f"  Length: {n}")
    print(f"  First: {nums[0]}, Last: {nums[-1]}")
    print(f"  Range span: {nums[-1] - nums[0]}")
    print(f"  Expected span: {n - 1}")
    print(f"  Total missing in range: {(nums[-1] - nums[0]) - (n - 1)}")

    # Check if kth missing is after the last element
    print(f"\nChecking if {k}th missing is beyond array:")
    total_missing = missing_count(n - 1)

    if total_missing < k:
        remaining = k - total_missing
        result = nums[-1] + remaining
        print(f"  Missing up to last element: {total_missing}")
        print(f"  {k}th missing is beyond array")
        print(f"  Remaining: {k} - {total_missing} = {remaining}")
        print(f"  Result: {nums[-1]} + {remaining} = {result}")
        print(f"{'='*60}")
        return result

    # Binary search
    print(f"\n{k}th missing is within array range")
    print(f"\nBinary Search:")
    print(f"{'='*60}")

    left, right = 0, n - 1
    step = 1

    while left < right:
        mid = left + (right - left) // 2
        missing_mid = missing_count(mid)

        print(f"\nStep {step}:")
        print(f"  Range: [{left}, {right}]")
        print(f"  Mid: {mid}, nums[mid] = {nums[mid]}")
        print(f"  Missing up to mid: {missing_mid}")

        if missing_mid < k:
            print(f"  {missing_mid} < {k} → move left to {mid + 1}")
            left = mid + 1
        else:
            print(f"  {missing_mid} >= {k} → move right to {mid}")
            right = mid

        step += 1

    print(f"\nBinary search complete:")
    print(f"  Left = {left} (first index where missing_count >= k)")
    print(f"  nums[{left}] = {nums[left]}")

    # Calculate result
    prev_idx = left - 1
    missing_at_prev = missing_count(prev_idx)
    remaining = k - missing_at_prev
    result = nums[prev_idx] + remaining

    print(f"\nCalculating result:")
    print(f"  Previous index: {prev_idx}, nums[{prev_idx}] = {nums[prev_idx]}")
    print(f"  Missing up to prev: {missing_at_prev}")
    print(f"  Remaining: {k} - {missing_at_prev} = {remaining}")
    print(f"  Result: {nums[prev_idx]} + {remaining} = {result}")

    # Verify
    print(f"\nVerification:")
    all_missing = []
    for i in range(len(nums) - 1):
        start, end = nums[i], nums[i + 1]
        for num in range(start + 1, end):
            all_missing.append(num)

    # Add missing after last element if needed
    if len(all_missing) < k:
        for i in range(1, k - len(all_missing) + 1):
            all_missing.append(nums[-1] + i)

    print(f"  First 10 missing numbers: {all_missing[:10]}")
    if k <= len(all_missing):
        print(f"  {k}th missing number: {all_missing[k-1]}")
        print(f"  ✓ Matches result: {all_missing[k-1] == result}")

    print(f"{'='*60}")
    return result


# Test cases
if __name__ == "__main__":
    print("Testing Binary Search Solution:")
    print("=" * 60)

    # Test 1: Basic cases
    assert missingElement([4,7,9,10], 1) == 5
    assert missingElement([4,7,9,10], 3) == 8
    print("✓ Test 1: Basic cases")

    # Test 2: Missing at different positions
    assert missingElement([1,2,4], 3) == 6
    print("✓ Test 2: Missing beyond array")

    # Test 3: Large gaps
    assert missingElement([1,10,100], 50) == 60
    print("✓ Test 3: Large gaps")

    # Test 4: No gaps initially
    assert missingElement([1,2,3,4], 1) == 5
    print("✓ Test 4: Consecutive array")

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
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(log n)")
    print("  - Binary search: O(log n)")
    print("  - Each iteration: O(1) calculation")
    print("\nSpace Complexity: O(1)")
    print("  - Only using constant extra space")
    print("\nKey Formula:")
    print("  - Missing count at index i: (nums[i] - nums[0]) - i")
    print("  - Why? If no missing, nums[i] = nums[0] + i")
    print("  - Actual distance: nums[i] - nums[0]")
    print("  - Expected distance: i")
    print("  - Difference = missing count")
    print("\nBinary Search Strategy:")
    print("  - Find rightmost index where missing_count < k")
    print("  - This is the last index BEFORE the kth missing")
    print("  - Then: result = nums[idx] + (k - missing_at_idx)")
    print("\nWhen to use:")
    print("  - Optimal solution for sorted array")
    print("  - Shows binary search skills")
    print("  - Good for large arrays")
