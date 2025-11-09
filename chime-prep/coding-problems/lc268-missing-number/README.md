# Missing Number (LC 268)

**Difficulty**: Easy
**Topics**: Math, Bit Manipulation, Array
**Chime Frequency**: ⭐⭐⭐ Medium (Phone Screen)

## Problem

Given array `nums` containing `n` distinct numbers in range `[0, n]`, return the only number missing from the range.

**Input**: `nums` - array of n distinct numbers
**Output**: Integer (missing number)

**Constraints**:
- n == nums.length
- 1 ≤ n ≤ 10⁴
- 0 ≤ nums[i] ≤ n
- All numbers in nums are unique

## Examples

```python
Input: nums = [3,0,1]
Output: 2
Explanation: n = 3, range [0,3], missing 2

Input: nums = [0,1]
Output: 2

Input: nums = [9,6,4,2,3,5,7,0,1]
Output: 8
```

## Approach 1: Math (Sum Formula)

**Idea**: Expected sum minus actual sum = missing number

**Formula**: sum(0..n) = n*(n+1)/2

**Time**: O(n)
**Space**: O(1)

**Key Insight**: Gauss formula for arithmetic series

## Approach 2: XOR Bit Manipulation

**Idea**: XOR all indices with all values. Pairs cancel out, missing number remains.

**Properties**:
- a ⊕ a = 0
- a ⊕ 0 = a
- XOR is commutative and associative

**Time**: O(n)
**Space**: O(1)

**Key Insight**: XOR of duplicate values = 0

## Approach 3: Cyclic Sort (Optional)

**Idea**: Place each number at its correct index, find misplaced index

**Time**: O(n)
**Space**: O(1) in-place

**When to use**: If array can be modified

## Comparison

| Approach | Time | Space | Overflow Risk | Elegance |
|----------|------|-------|---------------|----------|
| Math | O(n) | O(1) | Yes (large n) | Medium |
| XOR | O(n) | O(1) | No | High |
| Cyclic Sort | O(n) | O(1) | No | Low |

## Interview Tips

**If asked "Most elegant?"**:
> "XOR approach. No overflow risk, constant space, one pass."

**If asked "Simplest?"**:
> "Math formula. Sum of 0..n minus sum of array."

## Chime Context

- Medium frequency in phone screens
- Tests: basic math, bit manipulation knowledge
- Common follow-up: "What if two numbers missing?" (use XOR technique)
