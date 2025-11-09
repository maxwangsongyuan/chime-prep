# Missing Element in Sorted Array (LC 1060)

**Difficulty**: Medium
**Topics**: Array, Binary Search, Math
**Chime Frequency**: ⭐⭐⭐ Medium (Phone Screen)

## Problem

Given a sorted array of unique integers, find the kth missing number.

**Input**:
- `nums`: sorted array of unique integers (strictly increasing)
- `k`: which missing number to find (1-indexed)

**Output**: The kth missing integer

**Constraints**:
- 1 ≤ nums.length ≤ 50000
- 1 ≤ nums[i] ≤ 10^7
- nums is sorted and strictly increasing
- 1 ≤ k ≤ 10^8

## Examples

```python
Input: nums = [4,7,9,10], k = 1
Output: 5
Explanation: Missing numbers are [5,6,8,11,12,...], 1st missing is 5

Input: nums = [4,7,9,10], k = 3
Output: 8
Explanation: Missing numbers are [5,6,8,11,12,...], 3rd missing is 8

Input: nums = [1,2,4], k = 3
Output: 6
Explanation: Missing at index 2: (4-1)-2 = 1 missing (3)
             Missing before end: 1
             Remaining: 3-1 = 2, so answer is 4+2 = 6
```

## Approach 1: Binary Search

**Idea**: Use binary search to find the rightmost index where missing count < k, then calculate the result

**Time**: O(log n)
**Space**: O(1)

**Key Formula**:
- Missing count up to index i: `(nums[i] - nums[0]) - i`
- Result: `nums[idx] + (k - missing_at_idx)`

**Pros**: Optimal O(log n), elegant formula
**Cons**: Binary search logic can be tricky

## Approach 2: Linear Scan

**Idea**: Scan array to find where kth missing number falls

**Time**: O(n)
**Space**: O(1)

**Pros**: Simpler logic, easier to code
**Cons**: O(n) instead of O(log n)

## Comparison

| Approach | Time | Space | Pros | Cons |
|----------|------|-------|------|------|
| Binary Search | O(log n) | O(1) | Optimal | Tricky logic |
| Linear | O(n) | O(1) | Simple | Slower |

## Interview Tips

**Key insight**:
> "At index i, the number of missing integers is: (nums[i] - nums[0]) - i. This tells us how many numbers are missing up to this point."

**Binary search trick**:
> "Find the rightmost index where missing count < k. The answer is then nums[idx] + (k - missing_at_idx)."

## Chime Context

- Medium frequency in phone screens
- Tests binary search skills
- Follow-up: "What if array is not sorted?" or "What if we need first k missing?"

