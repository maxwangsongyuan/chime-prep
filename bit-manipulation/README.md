# Bit Manipulation

**Difficulty**: Easy to Hard
**Interview Frequency**: ⭐⭐⭐⭐ High

## What is Bit Manipulation?

Bit manipulation is the process of **algorithmically manipulating bits or binary digits**. It involves using bitwise operators to perform operations on individual bits of data, typically integers represented in binary form.

**Key characteristics**:
- **Extremely fast**: Direct CPU operations, often O(1) per operation
- **Space efficient**: Can represent multiple states in a single integer
- **Elegant solutions**: Complex problems can have simple bit-based solutions
- **Low-level power**: Direct control over binary representation

## Why Learn Bit Manipulation?

✅ **Critical for technical interviews**:
- Tests understanding of computer fundamentals
- Common in top tech companies (Google, Meta, Amazon)
- Often appears in optimization follow-ups
- Distinguishes strong candidates

✅ **Practical applications**:
- **System programming**: Flags, permissions, bit fields
- **Graphics**: Color manipulation, pixel operations
- **Networking**: IP addresses, subnet masks, protocol flags
- **Cryptography**: XOR encryption, hash functions
- **Optimization**: Fast arithmetic, space compression
- **Hardware**: Register manipulation, embedded systems

## Bitwise Operators

### 1. AND (`&`)
Returns 1 only if both bits are 1.

```
   1 0 1 1    (11 in decimal)
&  1 0 1 0    (10 in decimal)
-----------
   1 0 1 0    (10 in decimal)
```

**Use cases**:
- Check if bit is set: `n & (1 << i)`
- Clear specific bits: `n & ~mask`
- Extract lower bits: `n & ((1 << k) - 1)`
- Check even/odd: `n & 1` (0 = even, 1 = odd)

### 2. OR (`|`)
Returns 1 if at least one bit is 1.

```
   1 0 1 1    (11 in decimal)
|  1 0 1 0    (10 in decimal)
-----------
   1 0 1 1    (11 in decimal)
```

**Use cases**:
- Set specific bit: `n | (1 << i)`
- Combine flags: `flags = FLAG_A | FLAG_B`
- Set multiple bits: `n | mask`

### 3. XOR (`^`)
Returns 1 if bits are different (exclusive OR).

```
   1 0 1 1    (11 in decimal)
^  1 0 1 0    (10 in decimal)
-----------
   0 0 0 1    (1 in decimal)
```

**Special properties**:
- `a ^ a = 0` (any number XOR itself is 0)
- `a ^ 0 = a` (any number XOR 0 is itself)
- `a ^ b ^ a = b` (XOR is commutative and associative)
- Applying XOR twice cancels out

**Use cases**:
- Find unique element: `a ^ b ^ c ^ ... ^ a ^ b` leaves `c`
- Toggle bit: `n ^ (1 << i)`
- Swap without temp: `a ^= b; b ^= a; a ^= b`
- Check if two numbers differ: `a ^ b != 0`

### 4. NOT (`~`)
Inverts all bits (bitwise complement).

```
  ~1 0 1 1    (11 in decimal)
-----------
   0 1 0 0    (-12 in two's complement)
```

**Important**: In Python, `~n = -(n + 1)` due to two's complement representation.

**Use cases**:
- Create bit mask: `~0` (all 1s)
- Clear bit: `n & ~(1 << i)`
- Flip all bits: `~n`

### 5. Left Shift (`<<`)
Shifts bits to the left, filling with 0s on the right.

```
   0 0 1 0 1 1    (11 in decimal)
<<          2
--------------
   1 0 1 1 0 0    (44 in decimal)
```

**Effect**: `n << k` multiplies `n` by `2^k`

**Use cases**:
- Fast multiplication by powers of 2: `n << 3` = `n * 8`
- Create bit mask: `1 << i` (bit i is set)
- Generate powers of 2: `1 << k` = `2^k`

### 6. Right Shift (`>>`)
Shifts bits to the right.

```
   1 0 1 1 0 0    (44 in decimal)
>>          2
--------------
   0 0 1 0 1 1    (11 in decimal)
```

**Effect**: `n >> k` divides `n` by `2^k` (integer division)

**Types**:
- **Logical shift**: Fill with 0s (unsigned)
- **Arithmetic shift**: Fill with sign bit (signed)
- Python uses arithmetic shift for negative numbers

**Use cases**:
- Fast division by powers of 2: `n >> 3` = `n // 8`
- Extract specific bit: `(n >> i) & 1`
- Process bits from right to left

---

## Fundamental Operations

### Check if Bit is Set
```python
def is_bit_set(n, i):
    """
    Check if ith bit (0-indexed from right) is set.

    Time: O(1)
    Space: O(1)
    """
    return (n & (1 << i)) != 0
```

**Example**:
```
n = 13 (binary: 1101)
Check bit 2: 13 & (1 << 2) = 1101 & 0100 = 0100 = 4 ≠ 0 → True
Check bit 1: 13 & (1 << 1) = 1101 & 0010 = 0000 = 0 → False
```

### Set Bit
```python
def set_bit(n, i):
    """
    Set ith bit to 1.

    Time: O(1)
    Space: O(1)
    """
    return n | (1 << i)
```

**Example**:
```
n = 13 (binary: 1101)
Set bit 1: 13 | (1 << 1) = 1101 | 0010 = 1111 = 15
```

### Clear Bit
```python
def clear_bit(n, i):
    """
    Clear ith bit (set to 0).

    Time: O(1)
    Space: O(1)
    """
    return n & ~(1 << i)
```

**Example**:
```
n = 13 (binary: 1101)
Clear bit 2: 13 & ~(1 << 2) = 1101 & ~0100 = 1101 & 1011 = 1001 = 9
```

### Toggle Bit
```python
def toggle_bit(n, i):
    """
    Toggle ith bit (flip 0→1 or 1→0).

    Time: O(1)
    Space: O(1)
    """
    return n ^ (1 << i)
```

**Example**:
```
n = 13 (binary: 1101)
Toggle bit 1: 13 ^ (1 << 1) = 1101 ^ 0010 = 1111 = 15
Toggle bit 2: 13 ^ (1 << 2) = 1101 ^ 0100 = 1001 = 9
```

### Update Bit
```python
def update_bit(n, i, bit_value):
    """
    Update ith bit to specific value (0 or 1).

    Time: O(1)
    Space: O(1)

    Approach:
    1. Clear the ith bit: n & ~(1 << i)
    2. Set it to value: | (bit_value << i)
    """
    return (n & ~(1 << i)) | (bit_value << i)
```

---

## Essential Patterns

### Pattern 1: Count Set Bits (Population Count)

**Problem**: Count number of 1s in binary representation.

**Approach 1: Brian Kernighan's Algorithm**
```python
def count_set_bits(n):
    """
    Count number of 1s in binary representation.

    Time: O(k) where k = number of set bits
    Space: O(1)

    Key insight: n & (n - 1) removes the rightmost set bit.

    Example:
    n = 13 (1101)
    n - 1 = 12 (1100)
    n & (n - 1) = 1100 (removed rightmost 1)
    """
    count = 0
    while n:
        n &= n - 1  # Remove rightmost set bit
        count += 1
    return count
```

**Why this works**:
```
n       = 1 0 1 1 0 0
n - 1   = 1 0 1 0 1 1  (flips bits after rightmost 1)
n & n-1 = 1 0 1 0 0 0  (removes rightmost 1)
```

**Approach 2: Check Each Bit**
```python
def count_set_bits_v2(n):
    """
    Count by checking each bit.

    Time: O(32) = O(1) for 32-bit integer
    Space: O(1)
    """
    count = 0
    while n:
        count += n & 1  # Check rightmost bit
        n >>= 1  # Shift right
    return count
```

**Built-in Python**:
```python
bin(n).count('1')  # Convert to binary string and count '1's
```

### Pattern 2: Check Power of Two

**Key insight**: Powers of 2 have exactly one set bit.
```
2^0 = 1   = 0001
2^1 = 2   = 0010
2^2 = 4   = 0100
2^3 = 8   = 1000
```

```python
def is_power_of_two(n):
    """
    Check if n is a power of 2.

    Time: O(1)
    Space: O(1)

    Key insight:
    - Power of 2: exactly one bit set
    - n & (n - 1) removes rightmost bit
    - If result is 0, only one bit was set

    Example:
    n = 8 (1000)
    n - 1 = 7 (0111)
    n & (n - 1) = 0 → is power of 2

    n = 6 (0110)
    n - 1 = 5 (0101)
    n & (n - 1) = 0100 ≠ 0 → not power of 2
    """
    return n > 0 and (n & (n - 1)) == 0
```

**Alternative approaches**:
```python
# Approach 2: Count set bits
def is_power_of_two_v2(n):
    return n > 0 and bin(n).count('1') == 1

# Approach 3: Mathematical
def is_power_of_two_v3(n):
    import math
    return n > 0 and math.log2(n).is_integer()
```

### Pattern 3: Find Single Number (XOR Trick)

**Problem**: Array where every element appears twice except one. Find the unique element.

```python
def single_number(nums):
    """
    Find element that appears once (all others appear twice).

    Time: O(n)
    Space: O(1)

    Key insight: a ^ a = 0, a ^ 0 = a
    All pairs cancel out, leaving unique element.

    Example:
    [4, 1, 2, 1, 2]
    4 ^ 1 ^ 2 ^ 1 ^ 2
    = 4 ^ (1 ^ 1) ^ (2 ^ 2)
    = 4 ^ 0 ^ 0
    = 4
    """
    result = 0
    for num in nums:
        result ^= num
    return result
```

**Why XOR works**:
- **Commutative**: `a ^ b = b ^ a`
- **Associative**: `(a ^ b) ^ c = a ^ (b ^ c)`
- **Self-inverse**: `a ^ a = 0`
- **Identity**: `a ^ 0 = a`

**Variant: Two unique numbers**
```python
def two_single_numbers(nums):
    """
    Find two elements that appear once (all others appear twice).

    Time: O(n)
    Space: O(1)

    Approach:
    1. XOR all numbers → xor_result = a ^ b
    2. Find any set bit in xor_result (a and b differ here)
    3. Partition numbers by this bit
    4. XOR each partition separately
    """
    # Step 1: XOR all numbers
    xor_result = 0
    for num in nums:
        xor_result ^= num

    # Step 2: Find rightmost set bit
    rightmost_bit = xor_result & (-xor_result)

    # Step 3: Partition and XOR
    num1, num2 = 0, 0
    for num in nums:
        if num & rightmost_bit:
            num1 ^= num
        else:
            num2 ^= num

    return [num1, num2]
```

### Pattern 4: Get/Set/Clear Lower Bits

**Get lower k bits**:
```python
def get_lower_bits(n, k):
    """
    Extract lower k bits.

    Example: n = 23 (10111), k = 3
    Mask = (1 << 3) - 1 = 8 - 1 = 7 (00111)
    Result = 23 & 7 = 10111 & 00111 = 00111 = 7
    """
    mask = (1 << k) - 1
    return n & mask
```

**Clear lower k bits**:
```python
def clear_lower_bits(n, k):
    """
    Clear lower k bits (set to 0).

    Example: n = 23 (10111), k = 3
    Mask = ~((1 << 3) - 1) = ~7 = ...11000
    Result = 23 & ...11000 = 16 (10000)
    """
    mask = ~((1 << k) - 1)
    return n & mask
```

**Get bits from i to j**:
```python
def get_bits_range(n, i, j):
    """
    Extract bits from position i to j (inclusive).

    Example: n = 23 (10111), i = 1, j = 3
    Get bits at positions 1, 2, 3 → 011 = 3
    """
    mask = ((1 << (j - i + 1)) - 1) << i
    return (n & mask) >> i
```

### Pattern 5: Swap Bits

**Swap without temp variable**:
```python
def swap_numbers(a, b):
    """
    Swap two numbers without temporary variable.

    Time: O(1)
    Space: O(1)

    Warning: Don't use in practice! Less readable than:
    a, b = b, a

    How it works:
    a = a ^ b  # a now contains XOR of original a and b
    b = a ^ b  # b = (a ^ b) ^ b = a ^ (b ^ b) = a ^ 0 = a
    a = a ^ b  # a = (a ^ b) ^ a = (a ^ a) ^ b = 0 ^ b = b
    """
    a ^= b
    b ^= a
    a ^= b
    return a, b
```

**Swap bits at positions i and j**:
```python
def swap_bits(n, i, j):
    """
    Swap bits at positions i and j.

    Time: O(1)
    Space: O(1)

    Approach:
    1. Check if bits differ
    2. If they differ, toggle both
    """
    # Extract bits at i and j
    bit_i = (n >> i) & 1
    bit_j = (n >> j) & 1

    # If bits differ, toggle both
    if bit_i != bit_j:
        n ^= (1 << i) | (1 << j)

    return n
```

### Pattern 6: Reverse Bits

```python
def reverse_bits(n):
    """
    Reverse bits of a 32-bit unsigned integer.

    Time: O(32) = O(1)
    Space: O(1)

    Example:
    Input:  00000010100101000001111010011100
    Output: 00111001011110000010100101000000
    """
    result = 0
    for i in range(32):
        # Extract rightmost bit
        bit = (n >> i) & 1
        # Place it at correct position from left
        result |= bit << (31 - i)
    return result
```

**Alternative (process from right)**:
```python
def reverse_bits_v2(n):
    """
    Reverse by shifting and building from right.
    """
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result
```

### Pattern 7: Generate All Subsets (Power Set)

**Problem**: Generate all subsets of a set.

```python
def subsets(nums):
    """
    Generate all subsets using bit manipulation.

    Time: O(n * 2^n) - 2^n subsets, each takes O(n) to build
    Space: O(2^n) for output

    Key insight: For n elements, there are 2^n subsets.
    Each subset can be represented as an n-bit number.

    Example: nums = [1, 2, 3]
    000 (0) → []
    001 (1) → [3]
    010 (2) → [2]
    011 (3) → [2, 3]
    100 (4) → [1]
    101 (5) → [1, 3]
    110 (6) → [1, 2]
    111 (7) → [1, 2, 3]
    """
    n = len(nums)
    result = []

    # Iterate through all possible subsets (2^n)
    for mask in range(1 << n):  # 2^n
        subset = []
        # Check each bit
        for i in range(n):
            # If ith bit is set, include nums[i]
            if mask & (1 << i):
                subset.append(nums[i])
        result.append(subset)

    return result
```

**Visualization**:
```
For [1, 2, 3]:
mask = 0 (000): no bits set → []
mask = 1 (001): bit 0 set → [1]
mask = 2 (010): bit 1 set → [2]
mask = 3 (011): bits 0,1 set → [1, 2]
mask = 4 (100): bit 2 set → [3]
mask = 5 (101): bits 0,2 set → [1, 3]
mask = 6 (110): bits 1,2 set → [2, 3]
mask = 7 (111): all bits set → [1, 2, 3]
```

### Pattern 8: Fast Exponentiation (Power)

```python
def power(x, n):
    """
    Calculate x^n using binary exponentiation.

    Time: O(log n)
    Space: O(1)

    Approach: Binary representation of n
    Example: x^13 = x^(1101 in binary) = x^8 * x^4 * x^1

    Process bits of n from right to left:
    - If bit is 1, multiply result by current x
    - Square x for next bit position
    """
    if n == 0:
        return 1

    # Handle negative exponent
    if n < 0:
        x = 1 / x
        n = -n

    result = 1
    while n:
        # If current bit is 1, multiply result
        if n & 1:
            result *= x
        # Square x for next bit
        x *= x
        # Move to next bit
        n >>= 1

    return result
```

**Example walkthrough**:
```
x = 2, n = 13 (binary: 1101)

Bit 0 (1): n & 1 = 1 → result = 1 * 2 = 2,   x = 2^2 = 4,   n = 110
Bit 1 (0): n & 1 = 0 → result = 2,           x = 4^2 = 16,  n = 11
Bit 2 (1): n & 1 = 1 → result = 2 * 16 = 32, x = 16^2 = 256, n = 1
Bit 3 (1): n & 1 = 1 → result = 32 * 256 = 8192, n = 0

Answer: 2^13 = 8192
```

---

## Advanced Patterns

### Pattern 9: Hamming Distance

**Problem**: Number of positions at which bits differ.

```python
def hamming_distance(x, y):
    """
    Count number of differing bits between x and y.

    Time: O(1) - at most 32 iterations for 32-bit integer
    Space: O(1)

    Approach: XOR gives 1 where bits differ, count set bits.
    """
    xor = x ^ y
    count = 0
    while xor:
        xor &= xor - 1  # Remove rightmost set bit
        count += 1
    return count
```

**Example**:
```
x = 1 (0001)
y = 4 (0100)
x ^ y = 5 (0101)
Count of 1s in 0101 = 2
```

### Pattern 10: Missing Number

**Problem**: Array contains n distinct numbers in range [0, n]. Find missing number.

```python
def missing_number(nums):
    """
    Find missing number using XOR.

    Time: O(n)
    Space: O(1)

    Approach: XOR all indices [0..n] with all array values.
    All present numbers cancel out, leaving missing number.

    Example: [3, 0, 1]
    Indices:   0 ^ 1 ^ 2 ^ 3
    Values:    3 ^ 0 ^ 1
    Result:    (0^0) ^ (1^1) ^ 2 ^ (3^3) = 2
    """
    n = len(nums)
    result = n  # Start with n (highest index)

    for i in range(n):
        result ^= i ^ nums[i]

    return result
```

**Alternative (sum formula)**:
```python
def missing_number_v2(nums):
    """
    Using mathematical formula: sum(0..n) - sum(array)

    Potential issue: integer overflow for large n
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum
```

### Pattern 11: Bitwise Addition

**Problem**: Add two numbers without using `+` operator.

```python
def add_without_plus(a, b):
    """
    Add two integers using only bitwise operations.

    Time: O(1) - at most 32 iterations
    Space: O(1)

    Approach:
    1. XOR gives sum without carry
    2. AND gives carry positions
    3. Left shift carry by 1
    4. Repeat until no carry

    Example: a = 5 (101), b = 3 (011)
    Sum: 101 ^ 011 = 110 (6)
    Carry: (101 & 011) << 1 = 001 << 1 = 010 (2)

    Next: a = 6 (110), b = 2 (010)
    Sum: 110 ^ 010 = 100 (4)
    Carry: (110 & 010) << 1 = 010 << 1 = 100 (4)

    Next: a = 4 (100), b = 4 (100)
    Sum: 100 ^ 100 = 000 (0)
    Carry: (100 & 100) << 1 = 100 << 1 = 1000 (8)

    Next: a = 0, b = 8
    Result = 8
    """
    # Python requires special handling for negative numbers
    mask = 0xFFFFFFFF  # 32-bit mask

    while b != 0:
        # Calculate sum without carry
        sum_without_carry = (a ^ b) & mask
        # Calculate carry
        carry = ((a & b) << 1) & mask
        # Update a and b
        a = sum_without_carry
        b = carry

    # Handle negative result
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
```

### Pattern 12: Divide Two Integers (Bit Shifting)

```python
def divide(dividend, divisor):
    """
    Divide two integers using bit manipulation (no * / % operators).

    Time: O(log n) where n is quotient
    Space: O(1)

    Approach: Repeatedly subtract divisor << k (divisor * 2^k)
    Find largest k where divisor << k <= dividend
    """
    # Handle edge cases
    if dividend == 0:
        return 0
    if divisor == 0:
        raise ValueError("Division by zero")

    # Handle signs
    negative = (dividend < 0) != (divisor < 0)
    dividend, divisor = abs(dividend), abs(divisor)

    quotient = 0

    # Find the highest bit position
    while dividend >= divisor:
        temp, multiple = divisor, 1

        # Find largest multiple of divisor <= dividend
        while dividend >= (temp << 1):
            temp <<= 1
            multiple <<= 1

        # Subtract and accumulate
        dividend -= temp
        quotient += multiple

    return -quotient if negative else quotient
```

### Pattern 13: Lonely Bits Manipulation

**Check if number has alternating bits**:
```python
def has_alternating_bits(n):
    """
    Check if binary representation has alternating 0s and 1s.

    Time: O(1)
    Space: O(1)

    Example:
    n = 5 (101) → True
    n = 7 (111) → False
    n = 10 (1010) → True

    Approach:
    1. XOR with right-shifted version
    2. Should give all 1s (like 111 or 1111)
    3. Check if result is power of 2 minus 1
    """
    xor = n ^ (n >> 1)
    # Result should be all 1s: (xor + 1) should be power of 2
    return (xor & (xor + 1)) == 0
```

### Pattern 14: Maximum XOR

**Problem**: Find maximum XOR of two numbers in array.

```python
def find_maximum_xor(nums):
    """
    Find maximum XOR of two numbers in array.

    Time: O(n * 32) = O(n)
    Space: O(n)

    Approach: Build trie of binary representations, find max XOR path.
    """
    class TrieNode:
        def __init__(self):
            self.children = {}

    root = TrieNode()

    # Build trie
    for num in nums:
        node = root
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]

    max_xor = 0

    # Find max XOR for each number
    for num in nums:
        node = root
        current_xor = 0
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            # Try to go opposite direction
            toggle_bit = 1 - bit
            if toggle_bit in node.children:
                current_xor |= (1 << i)
                node = node.children[toggle_bit]
            else:
                node = node.children[bit]
        max_xor = max(max_xor, current_xor)

    return max_xor
```

---

## Common Bit Manipulation Tricks

### 1. Check if number is even/odd
```python
is_even = (n & 1) == 0
is_odd = (n & 1) == 1
```

### 2. Multiply/divide by powers of 2
```python
multiply_by_8 = n << 3  # n * 8
divide_by_4 = n >> 2    # n // 4
```

### 3. Get absolute value
```python
def abs_value(n):
    mask = n >> 31  # All 1s if negative, all 0s if positive
    return (n ^ mask) - mask
```

### 4. Get min/max without branching
```python
def min_no_branch(a, b):
    return b ^ ((a ^ b) & -(a < b))

def max_no_branch(a, b):
    return a ^ ((a ^ b) & -(a < b))
```

### 5. Check if signs are opposite
```python
def opposite_signs(a, b):
    return (a ^ b) < 0
```

### 6. Round up to next power of 2
```python
def next_power_of_2(n):
    """
    Round up to next power of 2.
    Example: 10 → 16, 17 → 32
    """
    n -= 1
    n |= n >> 1
    n |= n >> 2
    n |= n >> 4
    n |= n >> 8
    n |= n >> 16
    return n + 1
```

### 7. Count trailing zeros
```python
def count_trailing_zeros(n):
    """
    Count number of trailing 0s.
    Example: 8 (1000) → 3
    """
    if n == 0:
        return 32
    count = 0
    while (n & 1) == 0:
        n >>= 1
        count += 1
    return count
```

### 8. Isolate rightmost 1-bit
```python
rightmost_one = n & (-n)
# Example: n = 12 (1100) → rightmost = 4 (0100)
```

### 9. Remove rightmost 1-bit
```python
remove_rightmost = n & (n - 1)
# Example: n = 12 (1100) → result = 8 (1000)
```

### 10. Create mask of n bits
```python
mask = (1 << n) - 1
# Example: n = 4 → mask = 15 (1111)
```

---

## LeetCode Problems by Pattern

### Easy - Fundamentals
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 191 | Number of 1 Bits | Count set bits | Brian Kernighan |
| 231 | Power of Two | Check bits | `n & (n-1) == 0` |
| 342 | Power of Four | Check bits | Power of 2 + position |
| 136 | Single Number | XOR | Classic XOR trick |
| 268 | Missing Number | XOR | Index XOR value |
| 389 | Find the Difference | XOR | Character XOR |
| 461 | Hamming Distance | XOR + count | Bit difference |
| 476 | Number Complement | Bit flip | Create mask |
| 190 | Reverse Bits | Bit manipulation | 32-bit reverse |

### Medium - Core Patterns
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 137 | Single Number II | Bit counting | Appears 3 times |
| 260 | Single Number III | XOR partition | Two unique numbers |
| 371 | Sum of Two Integers | Addition | No + operator |
| 78 | Subsets | Power set | Generate all subsets |
| 90 | Subsets II | Power set | With duplicates |
| 201 | Bitwise AND of Range | Pattern | Find common prefix |
| 338 | Counting Bits | DP + bits | Count for 0..n |
| 397 | Integer Replacement | Greedy | Minimize operations |
| 421 | Maximum XOR | Trie | Maximum XOR pair |
| 477 | Total Hamming Distance | Optimization | All pairs |

### Medium - Advanced Manipulation
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 29 | Divide Two Integers | Bit shifting | No * / % |
| 318 | Maximum Product of Word Lengths | Bit mask | No common letters |
| 698 | Partition to K Equal Sum Subsets | Bit mask DP | State compression |
| 847 | Shortest Path Visiting All Nodes | Bit mask BFS | State = visited set |
| 1310 | XOR Queries of Subarray | Prefix XOR | Range XOR |
| 1442 | Count Triplets XOR | XOR properties | a ^ b = b ^ c |
| 1829 | Maximum XOR for Each Query | Greedy | Bit by bit |

### Hard - Expert Level
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 51 | N-Queens | Bit mask | Backtracking optimization |
| 52 | N-Queens II | Bit mask | Count solutions |
| 1178 | Number of Valid Words | Bit mask | Puzzle matching |
| 1349 | Maximum Students | Bit mask DP | Seating arrangement |
| 1595 | Minimum Cost to Connect Groups | Bit mask DP | State compression |
| 864 | Shortest Path to Get All Keys | Bit mask BFS | Keys collection |

---

## Time & Space Complexity

**Basic Operations**: O(1)
- Single bitwise operation (AND, OR, XOR, NOT, shift)
- Get/set/clear/toggle single bit
- Check if power of two

**Iterating Through Bits**: O(log n) or O(k)
- Count set bits: O(k) where k = number of set bits
- Process all 32 bits: O(32) = O(1)
- Reverse bits: O(32) = O(1)

**Common Patterns**:
- Single number (XOR): O(n) time, O(1) space
- Subsets generation: O(n × 2^n) time, O(2^n) space
- Hamming distance: O(1) time, O(1) space
- Bit manipulation DP: O(n × 2^n) time, O(2^n) space

---

## Common Mistakes

1. **Forgetting negative numbers**:
```python
# ❌ Wrong: doesn't work for negative numbers
is_odd = (n % 2 == 1)

# ✓ Correct: works for negative too
is_odd = (n & 1) == 1
```

2. **Integer overflow in Python**:
```python
# Python has arbitrary precision, but need to handle for 32-bit:
mask = 0xFFFFFFFF
result = (result & mask)
```

3. **Wrong shift direction**:
```python
# ❌ Wrong: right shift to extract from left
bit = (n << i) & 1

# ✓ Correct: right shift to extract
bit = (n >> i) & 1
```

4. **Not handling zero**:
```python
# ❌ Wrong: infinite loop for n = 0
while n:
    n >>= 1

# ✓ Correct: check first
if n == 0:
    return 0
```

5. **Forgetting parentheses**:
```python
# ❌ Wrong: & has higher precedence than ==
if n & 1 == 1:  # Parsed as: n & (1 == 1)

# ✓ Correct
if (n & 1) == 1:
```

6. **Sign extension issues**:
```python
# For right shift of negative numbers, Python uses arithmetic shift
# Be careful when expecting logical shift
```

---

## Interview Tips

**When to use bit manipulation**:
> "If the problem involves finding unique elements, checking powers of 2, or optimizing space with state compression, consider bit manipulation."

**Common hints in problem statement**:
- "without using + operator"
- "find the one element that appears once"
- "all other elements appear twice/three times"
- "generate all subsets"
- "optimize for space"
- Numbers in limited range (often 0-31, perfect for bits)

**Communication tips**:
- Draw binary representations
- Explain XOR properties if using them
- Mention time/space advantages
- Consider edge cases: 0, negative numbers, all 1s

**Pro tips**:
- Test with powers of 2 (1, 2, 4, 8, 16)
- Test with all bits set (like 15 = 1111)
- Test with negative numbers if applicable
- Visualize bit patterns on paper

---

## Why Bit Manipulation Works

**Performance advantages**:
- **CPU level**: Direct hardware operations
- **No branching**: Faster than if-else
- **Cache friendly**: Work with small integers
- **Parallel**: Some operations vectorize

**Space advantages**:
- **State compression**: Store multiple booleans in one integer
- **Bit flags**: Unix permissions (rwx = 111)
- **Efficient sets**: Set of integers [0..31] fits in one int

**Mathematical properties**:
- **XOR**: Commutative, associative, self-inverse
- **AND**: Idempotent (n & n = n)
- **OR**: Idempotent (n | n = n)

---

## Related Techniques

**Bit Manipulation relates to**:
- **Dynamic Programming**: Bit mask DP (traveling salesman, subset DP)
- **State Compression**: Represent states as integers
- **Math**: GCD using bitwise operations
- **Hashing**: Hash functions use XOR and shifts
- **Graphs**: Adjacency encoded as bits

**Difference from other techniques**:
- **Hash Map vs Bit Set**: Bit set faster for small ranges
- **Array vs Bit Flags**: Flags use 32x less space
- **Math vs Bits**: Bits often faster for powers of 2

---

## Applications in Real Systems

**Operating Systems**:
- File permissions: `rwxr-xr--` = 754 in octal
- Process flags and signals
- Memory page tables

**Networking**:
- IP addresses and subnet masks
- TCP flags (SYN, ACK, FIN)
- Protocol headers

**Graphics**:
- Color representation (RGBA = 32 bits)
- Pixel manipulation
- Alpha blending

**Databases**:
- Bloom filters (probabilistic membership)
- Bitmap indexes
- Null bit vectors

**Cryptography**:
- One-time pad (XOR encryption)
- Hash functions
- Checksum calculations

---

*Interview follow-up*: "Can you optimize this using bit manipulation?"
→ Look for: pairs canceling, state compression, subset generation, or powers of 2.
