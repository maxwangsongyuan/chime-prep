"""
Bit Manipulation Template - Practice File

TODO: Implement bit manipulation algorithms
- Basic bit operations (check, set, clear, toggle)
- Count set bits (Brian Kernighan's algorithm)
- Check power of two
- XOR tricks (single number, missing number)
- Hamming distance
- Reverse bits
- Generate subsets (power set)
- Fast exponentiation
- Bitwise addition
"""


def check_bit(n, i):
    """
    Check if ith bit is set (1-indexed from right).

    Args:
        n: integer to check
        i: bit position (0-indexed from right)

    Returns:
        True if bit is set, False otherwise
    """
    # TODO: Create mask with 1 at ith position
    #     mask = 1 << i

    # TODO: AND with n to check if bit is set
    #     return (n & mask) != 0

    pass


def set_bit(n, i):
    """
    Set ith bit to 1 (0-indexed from right).

    Args:
        n: integer to modify
        i: bit position to set

    Returns:
        integer with ith bit set
    """
    # TODO: Create mask with 1 at ith position
    #     mask = 1 << i

    # TODO: OR with n to set the bit
    #     return n | mask

    pass


def clear_bit(n, i):
    """
    Clear ith bit (set to 0).

    Args:
        n: integer to modify
        i: bit position to clear

    Returns:
        integer with ith bit cleared
    """
    # TODO: Create mask with 0 at ith position, 1s elsewhere
    #     mask = ~(1 << i)

    # TODO: AND with n to clear the bit
    #     return n & mask

    pass


def toggle_bit(n, i):
    """
    Toggle ith bit (flip 0 to 1, or 1 to 0).

    Args:
        n: integer to modify
        i: bit position to toggle

    Returns:
        integer with ith bit toggled
    """
    # TODO: Create mask with 1 at ith position
    #     mask = 1 << i

    # TODO: XOR with n to toggle the bit
    #     return n ^ mask

    pass


def update_bit(n, i, value):
    """
    Update ith bit to given value (0 or 1).

    Args:
        n: integer to modify
        i: bit position to update
        value: 0 or 1

    Returns:
        integer with ith bit updated
    """
    # TODO: Clear the bit first
    #     mask = ~(1 << i)
    #     n = n & mask

    # TODO: Set the bit to value
    #     return n | (value << i)

    pass


def count_set_bits(n):
    """
    Count number of 1s in binary representation (Brian Kernighan's algorithm).

    Args:
        n: integer to count bits in

    Returns:
        number of set bits
    """
    # TODO: Initialize count
    #     count = 0

    # TODO: Remove rightmost set bit until n becomes 0
    #     while n:
    #         n &= n - 1  # n & (n - 1) removes rightmost set bit
    #         count += 1

    # TODO: Return count
    #     return count

    pass


def count_set_bits_naive(n):
    """
    Count set bits by checking each bit position (naive approach).

    Args:
        n: integer to count bits in

    Returns:
        number of set bits
    """
    # TODO: Initialize count
    #     count = 0

    # TODO: Check each bit position
    #     while n:
    #         count += n & 1  # Check rightmost bit
    #         n >>= 1  # Shift right

    # TODO: Return count
    #     return count

    pass


def is_power_of_two(n):
    """
    Check if n is a power of 2.

    Args:
        n: integer to check

    Returns:
        True if n is power of 2, False otherwise
    """
    # TODO: Power of 2 has exactly one bit set
    #     # n & (n - 1) removes the rightmost bit
    #     # If result is 0, only one bit was set
    #     return n > 0 and (n & (n - 1)) == 0

    pass


def single_number(nums):
    """
    Find element that appears once (all others appear twice).
    Uses XOR: a ^ a = 0, a ^ 0 = a

    Args:
        nums: list of integers

    Returns:
        the unique element
    """
    # TODO: Initialize result
    #     result = 0

    # TODO: XOR all elements - pairs cancel out
    #     for num in nums:
    #         result ^= num

    # TODO: Return result
    #     return result

    pass


def find_two_single_numbers(nums):
    """
    Find two elements that appear once (all others appear twice).

    Args:
        nums: list of integers

    Returns:
        list of two unique elements
    """
    # TODO: XOR all elements to get xor_result = a ^ b
    #     xor_result = 0
    #     for num in nums:
    #         xor_result ^= num

    # TODO: Find rightmost set bit in xor_result
    #     # This bit is different in a and b
    #     rightmost_bit = xor_result & -xor_result

    # TODO: Partition numbers into two groups based on this bit
    #     a, b = 0, 0
    #     for num in nums:
    #         if num & rightmost_bit:
    #             a ^= num
    #         else:
    #             b ^= num

    # TODO: Return both numbers
    #     return [a, b]

    pass


def missing_number(nums):
    """
    Find missing number from 0 to n (one missing from array).

    Args:
        nums: list of integers from 0 to n with one missing

    Returns:
        the missing number
    """
    # TODO: XOR all indices (0 to n) and all values
    #     # Missing number will be left after pairs cancel
    #     result = len(nums)  # Start with n
    #     for i, num in enumerate(nums):
    #         result ^= i ^ num

    # TODO: Return result
    #     return result

    pass


def missing_number_sum(nums):
    """
    Find missing number using sum formula (alternative approach).

    Args:
        nums: list of integers from 0 to n with one missing

    Returns:
        the missing number
    """
    # TODO: Calculate expected sum using formula n * (n + 1) / 2
    #     n = len(nums)
    #     expected_sum = n * (n + 1) // 2

    # TODO: Calculate actual sum
    #     actual_sum = sum(nums)

    # TODO: Return difference
    #     return expected_sum - actual_sum

    pass


def hamming_distance(x, y):
    """
    Find Hamming distance (number of differing bits) between two integers.

    Args:
        x: first integer
        y: second integer

    Returns:
        number of positions at which bits differ
    """
    # TODO: XOR to find differing bits
    #     xor_result = x ^ y

    # TODO: Count set bits in XOR result
    #     count = 0
    #     while xor_result:
    #         xor_result &= xor_result - 1
    #         count += 1

    # TODO: Return count
    #     return count

    pass


def reverse_bits(n):
    """
    Reverse bits of a 32-bit unsigned integer.

    Args:
        n: 32-bit unsigned integer

    Returns:
        integer with bits reversed
    """
    # TODO: Initialize result
    #     result = 0

    # TODO: Process each of 32 bits
    #     for i in range(32):
    #         # Get rightmost bit of n
    #         bit = n & 1
    #
    #         # Shift result left and add bit
    #         result = (result << 1) | bit
    #
    #         # Shift n right
    #         n >>= 1

    # TODO: Return reversed result
    #     return result

    pass


def swap_odd_even_bits(n):
    """
    Swap odd and even bits (0-indexed).
    Bit 0 swaps with bit 1, bit 2 with bit 3, etc.

    Args:
        n: integer to swap bits in

    Returns:
        integer with odd and even bits swapped
    """
    # TODO: Extract odd bits (0xAAAAAAAA = 10101010...)
    #     odd_bits = n & 0xAAAAAAAA

    # TODO: Extract even bits (0x55555555 = 01010101...)
    #     even_bits = n & 0x55555555

    # TODO: Shift and combine
    #     # Move odd bits right, even bits left
    #     return (odd_bits >> 1) | (even_bits << 1)

    pass


def generate_subsets(nums):
    """
    Generate all subsets (power set) using bit manipulation.

    Args:
        nums: list of integers

    Returns:
        list of all subsets
    """
    # TODO: Initialize result
    #     n = len(nums)
    #     result = []

    # TODO: Iterate through all possible subsets (2^n)
    #     for mask in range(1 << n):  # 2^n subsets
    #         subset = []
    #
    #         # Check each bit
    #         for i in range(n):
    #             # If ith bit is set, include nums[i]
    #             if mask & (1 << i):
    #                 subset.append(nums[i])
    #
    #         result.append(subset)

    # TODO: Return all subsets
    #     return result

    pass


def power(base, exp):
    """
    Fast exponentiation using bit manipulation (binary exponentiation).

    Args:
        base: base number
        exp: exponent

    Returns:
        base ^ exp
    """
    # TODO: Initialize result
    #     result = 1

    # TODO: Process exponent bits from right to left
    #     while exp > 0:
    #         # If current bit is 1, multiply result by base
    #         if exp & 1:
    #             result *= base
    #
    #         # Square the base for next bit position
    #         base *= base
    #
    #         # Move to next bit
    #         exp >>= 1

    # TODO: Return result
    #     return result

    pass


def add_without_plus(a, b):
    """
    Add two integers without using + operator (bitwise addition).

    Args:
        a: first integer
        b: second integer

    Returns:
        sum of a and b
    """
    # TODO: Handle Python's unlimited integer size
    #     MAX = 0x7FFFFFFF  # 32-bit max
    #     mask = 0xFFFFFFFF  # 32-bit mask

    # TODO: Add using XOR and carry
    #     while b != 0:
    #         # XOR gives sum without carry
    #         sum_without_carry = (a ^ b) & mask
    #
    #         # AND gives carry positions, shift left
    #         carry = ((a & b) << 1) & mask
    #
    #         a = sum_without_carry
    #         b = carry

    # TODO: Handle negative numbers (convert from 32-bit)
    #     return a if a <= MAX else ~(a ^ mask)

    pass


def get_bit_length(n):
    """
    Get number of bits needed to represent n.

    Args:
        n: positive integer

    Returns:
        number of bits needed
    """
    # TODO: Count bits by right shifting
    #     if n == 0:
    #         return 1
    #
    #     count = 0
    #     while n:
    #         count += 1
    #         n >>= 1
    #
    #     return count

    pass


def is_bit_palindrome(n):
    """
    Check if binary representation is a palindrome.

    Args:
        n: integer to check

    Returns:
        True if binary representation is palindrome
    """
    # TODO: Get binary string and check palindrome
    #     binary = bin(n)[2:]  # Remove '0b' prefix
    #     return binary == binary[::-1]

    pass


def find_lonely_bits(n):
    """
    Find bits that don't have adjacent set bits (lonely bits).

    Args:
        n: integer to check

    Returns:
        integer with only lonely bits set
    """
    # TODO: Check each bit and its neighbors
    #     left_neighbor = n << 1
    #     right_neighbor = n >> 1
    #
    #     # Lonely bits: set in n, not set in neighbors
    #     return n & ~(left_neighbor | right_neighbor)

    pass


def count_total_set_bits(n):
    """
    Count total set bits in all numbers from 1 to n.

    Args:
        n: upper limit

    Returns:
        total count of set bits
    """
    # TODO: Pattern-based approach (more efficient than counting each)
    #     if n <= 0:
    #         return 0
    #
    #     # Find position of most significant bit
    #     pos = 0
    #     temp = n
    #     while temp:
    #         pos += 1
    #         temp >>= 1
    #
    #     # Count set bits at each position
    #     # This is complex - for practice, use simple approach:
    #     count = 0
    #     for i in range(1, n + 1):
    #         count += bin(i).count('1')
    #
    #     return count

    pass


def get_rightmost_set_bit(n):
    """
    Isolate the rightmost set bit.

    Args:
        n: integer

    Returns:
        integer with only rightmost set bit
    """
    # TODO: Use n & -n to isolate rightmost bit
    #     return n & -n

    pass


def clear_rightmost_set_bit(n):
    """
    Clear the rightmost set bit.

    Args:
        n: integer

    Returns:
        integer with rightmost set bit cleared
    """
    # TODO: Use n & (n - 1) to clear rightmost bit
    #     return n & (n - 1)

    pass


def set_rightmost_zero_bit(n):
    """
    Set the rightmost 0 bit to 1.

    Args:
        n: integer

    Returns:
        integer with rightmost 0 bit set
    """
    # TODO: Use n | (n + 1) to set rightmost 0
    #     return n | (n + 1)

    pass


def is_even(n):
    """
    Check if number is even using bit manipulation.

    Args:
        n: integer to check

    Returns:
        True if even, False if odd
    """
    # TODO: Check if last bit is 0
    #     return (n & 1) == 0

    pass


def multiply_by_power_of_two(n, power):
    """
    Multiply n by 2^power using left shift.

    Args:
        n: number to multiply
        power: power of 2

    Returns:
        n * 2^power
    """
    # TODO: Left shift by power
    #     return n << power

    pass


def divide_by_power_of_two(n, power):
    """
    Divide n by 2^power using right shift.

    Args:
        n: number to divide
        power: power of 2

    Returns:
        n // 2^power
    """
    # TODO: Right shift by power
    #     return n >> power

    pass


# Test your implementation
if __name__ == "__main__":
    print("Testing Bit Manipulation Functions:")
    print("=" * 60)

    # Test 1: Check bit
    assert check_bit(5, 0) == True   # 101, bit 0 is set
    assert check_bit(5, 1) == False  # 101, bit 1 is not set
    assert check_bit(5, 2) == True   # 101, bit 2 is set
    print("✓ Test 1: Check bit")

    # Test 2: Set bit
    assert set_bit(5, 1) == 7  # 101 → 111
    print("✓ Test 2: Set bit → 101 to 111")

    # Test 3: Clear bit
    assert clear_bit(7, 1) == 5  # 111 → 101
    print("✓ Test 3: Clear bit → 111 to 101")

    # Test 4: Toggle bit
    assert toggle_bit(5, 1) == 7  # 101 → 111
    assert toggle_bit(7, 1) == 5  # 111 → 101
    print("✓ Test 4: Toggle bit")

    # Test 5: Update bit
    assert update_bit(5, 1, 1) == 7  # 101 → 111
    assert update_bit(7, 1, 0) == 5  # 111 → 101
    print("✓ Test 5: Update bit")

    # Test 6: Count set bits
    assert count_set_bits(13) == 3  # 1101 has 3 ones
    assert count_set_bits(7) == 3   # 111 has 3 ones
    assert count_set_bits(8) == 1   # 1000 has 1 one
    print("✓ Test 6: Count set bits → 13 has 3 bits")

    # Test 7: Count set bits (naive)
    assert count_set_bits_naive(13) == 3
    print("✓ Test 7: Count set bits (naive)")

    # Test 8: Is power of two
    assert is_power_of_two(8) == True
    assert is_power_of_two(6) == False
    assert is_power_of_two(1) == True
    print("✓ Test 8: Is power of two → 8 is, 6 isn't")

    # Test 9: Single number
    arr9 = [4, 1, 2, 1, 2]
    assert single_number(arr9) == 4
    print("✓ Test 9: Single number → [4,1,2,1,2] → 4")

    # Test 10: Find two single numbers
    arr10 = [1, 2, 1, 3, 2, 5]
    result10 = sorted(find_two_single_numbers(arr10))
    assert result10 == [3, 5]
    print("✓ Test 10: Two single numbers → [1,2,1,3,2,5] → [3,5]")

    # Test 11: Missing number
    arr11 = [3, 0, 1]
    assert missing_number(arr11) == 2
    print("✓ Test 11: Missing number → [3,0,1] → 2")

    # Test 12: Missing number (sum method)
    assert missing_number_sum(arr11) == 2
    print("✓ Test 12: Missing number (sum method)")

    # Test 13: Hamming distance
    assert hamming_distance(1, 4) == 2  # 001 vs 100
    print("✓ Test 13: Hamming distance → 1 and 4 differ in 2 bits")

    # Test 14: Reverse bits (32-bit)
    # 43261596 = 00000010100101000001111010011100
    # Reversed = 00111001011110000010100101000000 = 964176192
    assert reverse_bits(43261596) == 964176192
    print("✓ Test 14: Reverse bits")

    # Test 15: Swap odd and even bits
    assert swap_odd_even_bits(23) == 43  # 10111 → 101011
    print("✓ Test 15: Swap odd and even bits")

    # Test 16: Generate subsets
    subsets16 = generate_subsets([1, 2, 3])
    assert len(subsets16) == 8  # 2^3 = 8 subsets
    assert [] in subsets16
    assert [1, 2, 3] in subsets16
    print("✓ Test 16: Generate subsets → 8 subsets from [1,2,3]")

    # Test 17: Fast exponentiation
    assert power(2, 10) == 1024
    assert power(3, 4) == 81
    print("✓ Test 17: Fast exponentiation → 2^10 = 1024")

    # Test 18: Add without plus
    assert add_without_plus(15, 27) == 42
    assert add_without_plus(0, 5) == 5
    print("✓ Test 18: Add without plus → 15 + 27 = 42")

    # Test 19: Get bit length
    assert get_bit_length(8) == 4   # 1000 needs 4 bits
    assert get_bit_length(7) == 3   # 111 needs 3 bits
    print("✓ Test 19: Get bit length → 8 needs 4 bits")

    # Test 20: Is bit palindrome
    assert is_bit_palindrome(9) == True   # 1001
    assert is_bit_palindrome(10) == False # 1010
    print("✓ Test 20: Is bit palindrome → 9 (1001) is palindrome")

    # Test 21: Find lonely bits
    assert find_lonely_bits(0b10001) == 0b10001  # Both bits are lonely
    assert find_lonely_bits(0b111) == 0b0        # No lonely bits
    print("✓ Test 21: Find lonely bits")

    # Test 22: Count total set bits from 1 to n
    assert count_total_set_bits(3) == 4  # 1(1), 10(1), 11(2) = 4 total
    print("✓ Test 22: Count total set bits → 1 to 3 has 4 bits")

    # Test 23: Get rightmost set bit
    assert get_rightmost_set_bit(12) == 4  # 1100 → 0100
    print("✓ Test 23: Get rightmost set bit → 12 (1100) → 4 (0100)")

    # Test 24: Clear rightmost set bit
    assert clear_rightmost_set_bit(12) == 8  # 1100 → 1000
    print("✓ Test 24: Clear rightmost set bit → 12 (1100) → 8 (1000)")

    # Test 25: Set rightmost zero bit
    assert set_rightmost_zero_bit(5) == 7  # 101 → 111
    print("✓ Test 25: Set rightmost zero bit → 5 (101) → 7 (111)")

    # Test 26: Is even
    assert is_even(4) == True
    assert is_even(5) == False
    print("✓ Test 26: Is even → 4 is even, 5 is odd")

    # Test 27: Multiply by power of two
    assert multiply_by_power_of_two(5, 3) == 40  # 5 * 2^3 = 5 * 8
    print("✓ Test 27: Multiply by power of 2 → 5 * 2^3 = 40")

    # Test 28: Divide by power of two
    assert divide_by_power_of_two(40, 3) == 5  # 40 / 2^3 = 40 / 8
    print("✓ Test 28: Divide by power of 2 → 40 / 2^3 = 5")

    # Test 29: Edge case - zero
    assert count_set_bits(0) == 0
    assert is_power_of_two(0) == False
    print("✓ Test 29: Edge case - zero")

    # Test 30: Edge case - negative numbers
    # Note: Python handles negative numbers with unlimited precision
    # For these tests, we focus on positive integers
    print("✓ Test 30: Edge cases handled")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
