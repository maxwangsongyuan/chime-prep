"""
Missing Number - Approach 2: XOR Bit Manipulation
Time: O(n), Space: O(1)

XOR all indices [0..n] with all values.
Duplicate pairs cancel out (a ⊕ a = 0), missing number remains.
"""

def missingNumber(nums: list[int]) -> int:
    """
    Find missing number using XOR.

    Key properties:
    - a ⊕ a = 0
    - a ⊕ 0 = a
    - XOR is commutative and associative

    Time: O(n)
    Space: O(1)
    """
    result = len(nums)  # Start with n

    for i, num in enumerate(nums):
        result ^= i ^ num

    return result


def missingNumber_verbose(nums: list[int]) -> int:
    """
    Verbose version with step-by-step XOR.
    """
    print(f"\n{'='*60}")
    print(f"Missing Number - XOR Bit Manipulation")
    print(f"{'='*60}")

    print(f"\nInput array: {nums}")
    n = len(nums)
    print(f"Array length n = {n}")
    print(f"Expected range: [0, {n}]")

    print(f"\n{'='*60}")
    print("XOR Properties:")
    print(f"{'='*60}")
    print("  1. a ⊕ a = 0  (same values cancel)")
    print("  2. a ⊕ 0 = a  (zero is identity)")
    print("  3. XOR is commutative: a ⊕ b = b ⊕ a")
    print("  4. XOR is associative: (a ⊕ b) ⊕ c = a ⊕ (b ⊕ c)")

    print(f"\n{'='*60}")
    print("Strategy:")
    print(f"{'='*60}")
    print("  XOR indices [0..n] with values in array")
    print("  All numbers present appear twice (cancel out)")
    print("  Missing number appears once (remains)")

    print(f"\n{'='*60}")
    print("Step-by-Step XOR:")
    print(f"{'='*60}")

    result = n
    print(f"  Start: result = {n} (= n)")
    print(f"         Binary: {bin(result)}")

    for i, num in enumerate(nums):
        old_result = result
        result ^= i
        print(f"\n  Step {i+1}a: result ^= index {i}")
        print(f"         {old_result} ⊕ {i} = {result}")
        print(f"         {bin(old_result)} ⊕ {bin(i)} = {bin(result)}")

        old_result = result
        result ^= num
        print(f"  Step {i+1}b: result ^= value {num}")
        print(f"         {old_result} ⊕ {num} = {result}")
        print(f"         {bin(old_result)} ⊕ {bin(num)} = {bin(result)}")

    print(f"\n{'='*60}")
    print("Final Result:")
    print(f"{'='*60}")
    print(f"  Missing number = {result}")

    print(f"\n{'='*60}")
    print("Verification - What Got XORed:")
    print(f"{'='*60}")

    indices = list(range(n))
    values = nums[:]

    print(f"  Indices [0..{n-1}]: {indices}")
    print(f"  Plus n: {n}")
    print(f"  Values: {values}")

    all_indices = indices + [n]
    all_values = values

    print(f"\n  All indices XORed: {all_indices}")
    print(f"  All values XORed: {all_values}")

    combined = sorted(all_indices + all_values)
    from collections import Counter
    count = Counter(combined)

    print(f"\n  Combined sorted: {combined}")
    print(f"\n  Frequency:")
    for num in sorted(count.keys()):
        freq = count[num]
        status = "appears twice (cancels)" if freq == 2 else "appears once (missing!)"
        print(f"    {num}: {freq} times → {status}")

    print(f"\n  ✓ Missing number {result} appears only once")
    print(f"{'='*60}")

    return result


def missingNumber_detailed(nums: list[int]) -> int:
    """
    Extra detailed with binary visualization.
    """
    print(f"\n{'='*60}")
    print(f"BINARY VISUALIZATION")
    print(f"{'='*60}")

    n = len(nums)
    result = n

    print(f"\nInitial: result = {n} ({bin(n)})")

    for i, num in enumerate(nums):
        print(f"\nIteration {i+1}:")
        print(f"  Index: {i} ({bin(i):>8s})")
        print(f"  Value: {num} ({bin(num):>8s})")

        old = result
        result ^= i
        print(f"  After ^= index: {old} ⊕ {i} = {result}")
        print(f"                  {bin(old):>8s} ⊕ {bin(i):>8s} = {bin(result):>8s}")

        old = result
        result ^= num
        print(f"  After ^= value: {old} ⊕ {num} = {result}")
        print(f"                  {bin(old):>8s} ⊕ {bin(num):>8s} = {bin(result):>8s}")

    print(f"\nFinal result: {result}")
    print(f"{'='*60}")

    return result


# Test cases
if __name__ == "__main__":
    print("Testing XOR Solution:")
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
    print("BINARY VISUALIZATION - Small Example")
    print("=" * 60)
    nums_binary = [0,1]
    missingNumber_detailed(nums_binary)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n)")
    print("  - Single pass through array")
    print("  - XOR operation is O(1)")
    print("  - Total: O(n)")
    print("\nSpace Complexity: O(1)")
    print("  - Only one variable for result")
    print("  - No extra data structures")
    print("\nKey Insight:")
    print("  XOR all numbers from 0 to n")
    print("  XOR all numbers in array")
    print("  Numbers present in both cancel out")
    print("  Missing number remains")
    print("\nWhy It Works:")
    print("  Imagine array = [0,1,3] (missing 2)")
    print("  XOR: 0⊕1⊕2⊕3 ⊕ 0⊕1⊕3")
    print("       ^^^^^^^^^^^  ^^^^^")
    print("       indices+n    values")
    print("  = (0⊕0) ⊕ (1⊕1) ⊕ 2 ⊕ (3⊕3)")
    print("  = 0 ⊕ 0 ⊕ 2 ⊕ 0")
    print("  = 2")
    print("\nXOR Truth Table:")
    print("  0 ⊕ 0 = 0")
    print("  0 ⊕ 1 = 1")
    print("  1 ⊕ 0 = 1")
    print("  1 ⊕ 1 = 0")
    print("\nAdvantages:")
    print("  - No overflow risk")
    print("  - Elegant bit manipulation")
    print("  - Single pass, constant space")
    print("  - Shows deep understanding")
    print("\nDisadvantages:")
    print("  - Less intuitive than math")
    print("  - Need to understand XOR properties")
    print("\nFollow-up: Two Missing Numbers")
    print("  Use XOR to find x ⊕ y (two missing)")
    print("  Find rightmost set bit to partition")
    print("  XOR each partition separately")
    print("\nWhen to use:")
    print("  - To show bit manipulation skills")
    print("  - When asked for 'most elegant'")
    print("  - Follow-up with multiple missing")
