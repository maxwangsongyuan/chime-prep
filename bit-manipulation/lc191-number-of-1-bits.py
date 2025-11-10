"""
LC 191 - Number of 1 Bits (Hamming Weight)
Difficulty: Easy
Topics: Bit Manipulation
LeetCode 75: No (But fundamental for bit manipulation)
LeetCode Interview: Yes (Very common)

Write a function that takes the binary representation of a positive integer and returns
the number of set bits it has (also known as the Hamming weight).

Example 1:
Input: n = 11
Output: 3
Explanation: The input binary string 1011 has a total of three set bits.

Example 2:
Input: n = 128
Output: 1
Explanation: The input binary string 10000000 has a total of one set bit.

Example 3:
Input: n = 2147483645
Output: 30
Explanation: The input binary string 1111111111111111111111111111101 has 30 set bits.

Constraints:
- 1 <= n <= 2^31 - 1

Follow-up: If this function is called many times, how would you optimize it?

Interview Context:
- Most common bit manipulation problem in interviews
- Tests understanding of Brian Kernighan's algorithm
- Gateway to more complex bit manipulation problems
- Often asked at: Google, Facebook, Microsoft, Amazon, Apple
- Expected to know multiple solutions and optimize
"""


def hammingWeight(n: int) -> int:
    """
    Count set bits using Brian Kernighan's algorithm - OPTIMAL!

    Time: O(k) where k = number of set bits (NOT O(32) or O(log n))
    Space: O(1)

    Approach:
    Use n & (n - 1) trick to remove rightmost set bit.
    Loop only as many times as there are set bits.

    Key insight: n & (n - 1) always removes the rightmost set bit!

    Example walkthrough for n = 13 (binary: 1101):
    Step 1: n = 1101, count = 0
            n & (n-1) = 1101 & 1100 = 1100
            count = 1
    Step 2: n = 1100, count = 1
            n & (n-1) = 1100 & 1011 = 1000
            count = 2
    Step 3: n = 1000, count = 2
            n & (n-1) = 1000 & 0111 = 0000
            count = 3
    Step 4: n = 0, stop
    Result: 3 set bits
    """
    count = 0

    while n:
        n &= n - 1  # Remove rightmost set bit
        count += 1

    return count


def hammingWeight_bitshift(n: int) -> int:
    """
    Count set bits by checking each bit with right shift.

    Time: O(32) = O(1) - always check all 32 bits
    Space: O(1)

    Approach:
    Check rightmost bit with n & 1, then shift right.
    Repeat for all 32 bits of a 32-bit integer.

    Why slower than Brian Kernighan?
    - This always loops 32 times (or log n times)
    - Brian Kernighan loops only k times (k = number of set bits)
    - For sparse bit patterns (few 1s), Brian Kernighan is much faster
    """
    count = 0

    while n:
        count += n & 1  # Add 1 if rightmost bit is set
        n >>= 1         # Shift right by 1

    return count


def hammingWeight_builtin(n: int) -> int:
    """
    Count set bits using Python's built-in bin() and count().

    Time: O(32) = O(1) - bin() is O(log n), count() is O(log n)
    Space: O(32) = O(1) - creates string representation

    Approach:
    Convert to binary string, count '1' characters.

    Interview note:
    - Not allowed in most interviews!
    - Know this exists, but implement manual solution
    - Some interviewers may ask "what if you couldn't use built-ins?"
    """
    return bin(n).count('1')


def hammingWeight_lookup_table(n: int) -> int:
    """
    Count set bits using lookup table (advanced optimization).

    Time: O(1) - only 4 lookups for 32-bit integer
    Space: O(256) - lookup table with 256 entries

    Approach:
    Pre-compute set bits for all 8-bit values (0-255).
    Process 32-bit integer in 8-bit chunks (4 lookups).

    When to use:
    - When function is called millions of times (follow-up question!)
    - Trading space for time
    - Real-world applications: image processing, compression, networking
    """
    # Pre-compute lookup table for 8-bit values (0-255)
    lookup = [0] * 256
    for i in range(256):
        lookup[i] = (i & 1) + lookup[i // 2]

    # Count bits in 4 chunks of 8 bits
    count = 0
    for _ in range(4):
        count += lookup[n & 0xFF]  # Get rightmost 8 bits
        n >>= 8                     # Shift right by 8 bits

    return count


def hammingWeight_verbose(n: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 70)
    print(f"Counting Set Bits in {n} (Binary: {bin(n)})")
    print("=" * 70)
    print(f"Initial: n = {n} ({bin(n)})")
    print()

    count = 0
    original_n = n
    step = 1

    while n:
        print(f"Step {step}:")
        print(f"  Current n:  {n:10d} = {bin(n):>35s}")

        n_minus_1 = n - 1
        print(f"  n - 1:      {n_minus_1:10d} = {bin(n_minus_1):>35s}")

        new_n = n & (n - 1)
        print(f"  n & (n-1):  {new_n:10d} = {bin(new_n):>35s}")

        removed_bit_position = (n ^ new_n).bit_length() - 1
        print(f"  → Removed bit at position {removed_bit_position}")

        n = new_n
        count += 1
        print(f"  Count: {count}")
        print()
        step += 1

    print("=" * 70)
    print(f"Result: {original_n} has {count} set bits")
    print("=" * 70)

    return count


def hammingWeight_comparison(n: int):
    """
    Compare all methods and their performance characteristics.
    """
    print("=" * 70)
    print(f"Comparing Methods for n = {n} (Binary: {bin(n)})")
    print("=" * 70)

    import time

    methods = [
        ("Brian Kernighan's Algorithm", hammingWeight),
        ("Bit Shift Method", hammingWeight_bitshift),
        ("Built-in bin().count()", hammingWeight_builtin),
        ("Lookup Table", hammingWeight_lookup_table)
    ]

    results = []

    for name, func in methods:
        start = time.perf_counter()
        result = func(n)
        elapsed = time.perf_counter() - start

        results.append((name, result, elapsed))
        print(f"{name:30s}: {result:2d} bits ({elapsed*1e6:.2f} μs)")

    print("=" * 70)
    print("Analysis:")
    print("  • Brian Kernighan: O(k) where k = set bits - BEST for sparse bits")
    print("  • Bit Shift: O(32) - Simple but always checks all bits")
    print("  • Built-in: O(32) - Easy but not allowed in interviews")
    print("  • Lookup Table: O(1) - Best when called millions of times")
    print("=" * 70)

    return results


# Test cases
if __name__ == "__main__":
    print("Testing Number of 1 Bits (Hamming Weight):")
    print("=" * 70)

    # Test 1: Basic case
    assert hammingWeight(11) == 3  # 1011
    print("✓ Test 1: n = 11 (1011) → 3 set bits")

    # Test 2: Power of 2
    assert hammingWeight(128) == 1  # 10000000
    print("✓ Test 2: n = 128 (10000000) → 1 set bit")

    # Test 3: Large number
    assert hammingWeight(2147483645) == 30  # 1111111111111111111111111111101
    print("✓ Test 3: n = 2147483645 → 30 set bits")

    # Test 4: All bits set (maximum 32-bit value)
    assert hammingWeight(0xFFFFFFFF) == 32  # 11111111111111111111111111111111
    print("✓ Test 4: n = 0xFFFFFFFF (all 32 bits set) → 32 set bits")

    # Test 5: Single bit set
    assert hammingWeight(1) == 1  # 1
    print("✓ Test 5: n = 1 (1) → 1 set bit")

    # Test 6: Two bits set
    assert hammingWeight(3) == 2  # 11
    print("✓ Test 6: n = 3 (11) → 2 set bits")

    # Test 7: Sparse bits
    assert hammingWeight(0x80000001) == 2  # 10000000000000000000000000000001
    print("✓ Test 7: n = 0x80000001 (sparse) → 2 set bits")

    # Test 8: Dense bits
    assert hammingWeight(0x7FFFFFFF) == 31  # 1111111111111111111111111111111
    print("✓ Test 8: n = 0x7FFFFFFF (31 bits) → 31 set bits")

    # Verify all methods give same result
    test_values = [11, 128, 2147483645, 0xFFFFFFFF, 1, 3, 0x80000001, 0x7FFFFFFF]

    for val in test_values:
        result1 = hammingWeight(val)
        result2 = hammingWeight_bitshift(val)
        result3 = hammingWeight_builtin(val)
        result4 = hammingWeight_lookup_table(val)

        assert result1 == result2 == result3 == result4, f"Mismatch for {val}"

    print("✓ Test 9: All methods produce consistent results")

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH")
    print("=" * 70)

    # Detailed walkthrough for n = 13
    hammingWeight_verbose(13)

    print("\n" + "=" * 70)
    print("METHOD COMPARISON")
    print("=" * 70)

    # Compare methods for different bit patterns
    print("\n1. Sparse bits (only 2 set):")
    hammingWeight_comparison(0x80000001)

    print("\n2. Dense bits (30 set):")
    hammingWeight_comparison(2147483645)

    print("\n" + "=" * 70)
    print("Complexity Analysis:")
    print("=" * 70)
    print("Brian Kernighan's Algorithm (OPTIMAL):")
    print("  Time:  O(k) where k = number of set bits")
    print("  Space: O(1)")
    print()
    print("Why O(k)?")
    print("  • n & (n-1) removes the rightmost set bit")
    print("  • Loop runs exactly k times (once per set bit)")
    print("  • For sparse numbers (few 1s), much faster than O(32)")
    print()
    print("Example:")
    print("  n = 0x80000001 (binary: 10000000000000000000000000000001)")
    print("  Only 2 set bits → only 2 iterations!")
    print("  Bit shift method → 32 iterations")
    print()
    print("Bit Shift Method:")
    print("  Time:  O(32) = O(1) for 32-bit integers")
    print("  Space: O(1)")
    print("  • Always checks all bits, even if most are 0")
    print()
    print("Lookup Table Method:")
    print("  Time:  O(1) - exactly 4 lookups for 32-bit integer")
    print("  Space: O(256) - lookup table")
    print("  • Best when function called millions of times (follow-up!)")
    print("  • Pre-computation amortizes over many calls")

    print("\n" + "=" * 70)
    print("Key Algorithm Insights:")
    print("=" * 70)
    print("1. Brian Kernighan's Bit Counting:")
    print("   n & (n - 1) removes the rightmost set bit")
    print()
    print("   Why does this work?")
    print("   • Subtracting 1 flips all trailing 0s to 1s")
    print("   • And flips the rightmost 1 to 0")
    print("   • AND operation keeps only bits that were 1 in both")
    print()
    print("   Example: n = 12 (binary: 1100)")
    print("   n - 1 = 11 (binary: 1011)")
    print("   n & (n-1) = 1100 & 1011 = 1000")
    print("   → Removed the rightmost 1 (at position 2)")
    print()
    print("2. Why This Is Better Than Bit Shifting:")
    print("   Bit shifting: Check every bit → O(log n) or O(32)")
    print("   Brian Kernighan: Only iterate k times → O(k)")
    print()
    print("   When is Brian Kernighan better?")
    print("   • Sparse bit patterns (k << 32)")
    print("   • Example: 0x80000001 has k=2, but 32 total bits")
    print()
    print("3. The n & 1 Trick:")
    print("   • n & 1 checks if rightmost bit is set")
    print("   • n & 1 = 1 if n is odd")
    print("   • n & 1 = 0 if n is even")
    print()
    print("4. Right Shift (>>):")
    print("   • n >>= 1 divides n by 2 (removes rightmost bit)")
    print("   • Used to scan through all bits left to right")

    print("\n" + "=" * 70)
    print("Common Mistakes:")
    print("=" * 70)
    print("❌ Using n &= (n - 1) without incrementing count")
    print("   while n:")
    print("       n &= n - 1  # Missing count += 1!")
    print()
    print("✓ Always increment count in the loop:")
    print("   while n:")
    print("       n &= n - 1")
    print("       count += 1")
    print()
    print("❌ Forgetting parentheses in n & (n - 1)")
    print("   n & n - 1  # Wrong! Subtraction has higher precedence")
    print()
    print("✓ Use parentheses:")
    print("   n & (n - 1)  # Correct")
    print()
    print("❌ Using signed integers and worrying about negative numbers")
    print("   # In Python, integers are arbitrary precision")
    print("   # But LeetCode specifies positive integers only")
    print()
    print("❌ Not considering the follow-up question")
    print("   Interviewer: 'What if this is called millions of times?'")
    print("   → Should mention lookup table optimization")

    print("\n" + "=" * 70)
    print("Interview Tips:")
    print("=" * 70)
    print("• Start with Brian Kernighan's algorithm - it's optimal!")
    print("• Explain why n & (n-1) removes rightmost set bit")
    print("• Mention time complexity is O(k), not O(32)")
    print("• Walk through example: 13 → 12 → 8 → 0")
    print("• Discuss bit shift alternative if asked")
    print("• For follow-up (millions of calls): mention lookup table")
    print("• Compare: O(k) vs O(32) vs O(1) with lookup table")
    print("• Test edge cases: 1 (single bit), 0xFFFFFFFF (all bits)")

    print("\n" + "=" * 70)
    print("Follow-up Question: Optimize for Many Calls")
    print("=" * 70)
    print("Q: If this function is called many times, how would you optimize it?")
    print()
    print("A: Use a lookup table!")
    print()
    print("Approach:")
    print("  1. Pre-compute set bits for all 8-bit values (0-255)")
    print("  2. Split 32-bit number into four 8-bit chunks")
    print("  3. Lookup each chunk and sum the results")
    print()
    print("Benefits:")
    print("  • Time: O(1) - exactly 4 lookups (not O(k)!)")
    print("  • Space: O(256) - small lookup table")
    print("  • Pre-computation amortizes over millions of calls")
    print()
    print("Trade-off:")
    print("  • Single call: Brian Kernighan is faster (no pre-computation)")
    print("  • Many calls: Lookup table amortizes and becomes faster")
    print()
    print("Example:")
    print("  lookup[0x0F] = 4  # 00001111 has 4 set bits")
    print("  lookup[0xFF] = 8  # 11111111 has 8 set bits")
    print()
    print("  For n = 0x0F0F0F0F:")
    print("    chunk1 = 0x0F → lookup[0x0F] = 4")
    print("    chunk2 = 0x0F → lookup[0x0F] = 4")
    print("    chunk3 = 0x0F → lookup[0x0F] = 4")
    print("    chunk4 = 0x0F → lookup[0x0F] = 4")
    print("    Total: 4 + 4 + 4 + 4 = 16 set bits")

    print("\n" + "=" * 70)
    print("Related Problems:")
    print("=" * 70)
    print("• LC 338: Counting Bits - Count bits for range [0, n]")
    print("          Extension: Use DP + bit manipulation")
    print()
    print("• LC 461: Hamming Distance - Count differing bits")
    print("          Approach: XOR then count set bits")
    print()
    print("• LC 762: Prime Number of Set Bits - Check if bit count is prime")
    print("          Approach: Count bits then check primality")
    print()
    print("• LC 231: Power of Two - Check if exactly one bit set")
    print("          Approach: n & (n-1) == 0")
    print()
    print("• LC 342: Power of Four - Check if power of four")
    print("          Approach: Power of two + bit position check")

    print("\n" + "=" * 70)
    print("All tests passed! 🎉")
    print("=" * 70)
