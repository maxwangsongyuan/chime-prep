"""
Missing Number - Approach 1: Math Formula
Time: O(n), Space: O(1)

Use Gauss formula: sum(0..n) = n*(n+1)/2
Missing = expected_sum - actual_sum
"""

def missingNumber(nums: list[int]) -> int:
    """
    Find missing number using sum formula.

    Time: O(n)
    Space: O(1)
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


def missingNumber_verbose(nums: list[int]) -> int:
    """
    Verbose version with detailed calculation.
    """
    print(f"\n{'='*60}")
    print(f"Missing Number - Math Formula")
    print(f"{'='*60}")

    print(f"\nInput array: {nums}")
    n = len(nums)
    print(f"Array length n = {n}")
    print(f"Expected range: [0, {n}]")

    print(f"\n{'='*60}")
    print("Calculating Expected Sum:")
    print(f"{'='*60}")
    print(f"Formula: sum(0..n) = n * (n + 1) / 2")
    print(f"  n = {n}")
    print(f"  n * (n + 1) / 2 = {n} * {n + 1} / 2 = {n * (n + 1) // 2}")

    expected_sum = n * (n + 1) // 2
    print(f"\nExpected sum = {expected_sum}")

    print(f"\n{'='*60}")
    print("Calculating Actual Sum:")
    print(f"{'='*60}")

    actual_sum = 0
    for i, num in enumerate(nums):
        actual_sum += num
        print(f"  Step {i+1}: {actual_sum - num} + {num} = {actual_sum}")

    print(f"\nActual sum = {actual_sum}")

    missing = expected_sum - actual_sum

    print(f"\n{'='*60}")
    print("Finding Missing Number:")
    print(f"{'='*60}")
    print(f"Missing = Expected - Actual")
    print(f"        = {expected_sum} - {actual_sum}")
    print(f"        = {missing}")

    print(f"\n{'='*60}")
    print("Verification:")
    print(f"{'='*60}")
    sorted_nums = sorted(nums + [missing])
    print(f"Complete range: {sorted_nums}")
    print(f"✓ All numbers from 0 to {n} present")
    print(f"{'='*60}")

    return missing


# Test cases
if __name__ == "__main__":
    print("Testing Math Formula Solution:")
    print("=" * 60)

    # Test 1: Example case
    nums1 = [3,0,1]
    assert missingNumber(nums1) == 2
    print("✓ Test 1: [3,0,1] → 2")

    # Test 2: Missing 2
    nums2 = [0,1]
    assert missingNumber(nums2) == 2
    print("✓ Test 2: [0,1] → 2")

    # Test 3: Missing 8
    nums3 = [9,6,4,2,3,5,7,0,1]
    assert missingNumber(nums3) == 8
    print("✓ Test 3: [9,6,4,2,3,5,7,0,1] → 8")

    # Test 4: Missing 0
    nums4 = [1]
    assert missingNumber(nums4) == 0
    print("✓ Test 4: [1] → 0")

    # Test 5: Missing last number
    nums5 = [0,1,2,3,4,5,6,7,8]
    assert missingNumber(nums5) == 9
    print("✓ Test 5: [0,1,2,3,4,5,6,7,8] → 9")

    # Test 6: n=1, missing 1
    nums6 = [0]
    assert missingNumber(nums6) == 1
    print("✓ Test 6: [0] → 1")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 1")
    print("=" * 60)
    nums_verbose = [3,0,1]
    missingNumber_verbose(nums_verbose)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Example 2")
    print("=" * 60)
    nums_verbose2 = [9,6,4,2,3,5,7,0,1]
    missingNumber_verbose(nums_verbose2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n)")
    print("  - Calculate expected sum: O(1)")
    print("  - Sum array elements: O(n)")
    print("  - Subtract: O(1)")
    print("  - Total: O(n)")
    print("\nSpace Complexity: O(1)")
    print("  - Only storing a few variables")
    print("  - No extra data structures")
    print("\nKey Formula:")
    print("  Gauss Formula: sum(0..n) = n * (n + 1) / 2")
    print("  Examples:")
    print("    sum(0..3) = 0+1+2+3 = 6 = 3*4/2")
    print("    sum(0..5) = 0+1+2+3+4+5 = 15 = 5*6/2")
    print("    sum(0..10) = 0+1+...+10 = 55 = 10*11/2")
    print("\nDerivation:")
    print("  S = 0 + 1 + 2 + ... + n")
    print("  S = n + (n-1) + (n-2) + ... + 0  (reverse)")
    print("  2S = n + n + n + ... + n  (n+1 terms)")
    print("  2S = n * (n + 1)")
    print("  S = n * (n + 1) / 2")
    print("\nAdvantages:")
    print("  - Simple and intuitive")
    print("  - One-liner solution")
    print("  - Easy to explain")
    print("\nDisadvantages:")
    print("  - Potential integer overflow for very large n")
    print("  - Need to handle sum carefully")
    print("\nPotential Overflow:")
    print("  - For n = 10^4: sum ≈ 5 * 10^7 (safe in Python)")
    print("  - Python integers have arbitrary precision")
    print("  - In Java/C++, use long type for large n")
    print("\nWhen to use:")
    print("  - As first solution in interviews")
    print("  - When simplicity is valued")
    print("  - When overflow is not a concern")
