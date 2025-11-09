# Bulls and Cows (LeetCode 299)

**Difficulty**: Medium
**Topics**: Hash Table, String, Counting
**Companies**: Chime (reported in recent interviews)

## Problem Statement

You are playing the Bulls and Cows game with your friend.

You write down a secret number and ask your friend to guess what the number is. When your friend makes a guess, you provide a hint with the following info:

- **Bulls**: Number of digits that are in the correct position
- **Cows**: Number of digits that are in the secret but in the wrong position

Given the `secret` number and your friend's `guess`, return the hint in the format `"xAyB"`:
- `x` is the number of bulls
- `y` is the number of cows

**Note**: Both `secret` and `guess` may contain duplicate digits.

## Examples

### Example 1:
```
Input: secret = "1807", guess = "7810"
Output: "1A3B"
Explanation:
- Bulls: 1 (digit '8' in position 1)
- Cows: 3 (digits '1', '0', '7' exist but wrong positions)
```

### Example 2:
```
Input: secret = "1123", guess = "0111"
Output: "1A1B"
Explanation:
- Bulls: 1 (digit '1' in position 1)
- Cows: 1 (digit '1' matches one of the '1's in secret)
```

### Example 3:
```
Input: secret = "1", guess = "0"
Output: "0A0B"
```

## Constraints
- 1 ≤ secret.length, guess.length ≤ 1000
- secret.length == guess.length
- secret and guess consist of digits only

---

## 💡 Approach 1: Two-Pass with Hash Maps

### Intuition
First pass finds bulls (exact matches), second pass counts remaining digits for cows.

### Algorithm
1. **Pass 1**: Compare positions, count bulls
2. **Pass 2**: For non-bull positions, count frequency of remaining digits
3. Calculate cows as minimum of matching frequencies

### Complexity Analysis
- **Time**: O(n) - Two passes through arrays
  - First pass: O(n) to find bulls
  - Second pass: O(n) to count frequencies
  - Total: O(2n) = O(n)

- **Space**: O(1) - Only 10 possible digits (0-9)
  - Two hash maps of size 10 each
  - O(10 + 10) = O(20) = O(1)

### Code
See [solution1_two_pass.py](solution1_two_pass.py)

---

## 💡 Approach 2: Single-Pass with Counter Arrays

### Intuition
Use two arrays (size 10) to track digit frequencies. Process all positions once.

### Algorithm
1. Iterate through once
2. If positions match → bulls++
3. Else → increment counters for secret and guess digits
4. Cows = sum of min(secret_count[d], guess_count[d]) for all digits

### Complexity Analysis
- **Time**: O(n) - Single pass through string
  - One loop: O(n)
  - Sum over 10 digits: O(10) = O(1)
  - Total: O(n)

- **Space**: O(1) - Two arrays of size 10
  - secret_counts[10] + guess_counts[10]
  - O(10 + 10) = O(20) = O(1)

### Code
See [solution2_single_pass.py](solution2_single_pass.py)

---

## 💡 Approach 3: Optimized Single-Pass (Space Efficient)

### Intuition
Use single array with positive/negative counts to track both secret and guess simultaneously.

### Algorithm
1. Use one array `counts[10]`
2. For each position:
   - If match → bulls++
   - Else:
     - If secret digit was previously in guess (counts < 0) → cows++
     - If guess digit was previously in secret (counts > 0) → cows++
     - Update counts (secret: +1, guess: -1)

### Complexity Analysis
- **Time**: O(n) - Single pass
  - One loop: O(n)
  - All operations inside: O(1)
  - Total: O(n)

- **Space**: O(1) - One array of size 10
  - counts[10]
  - O(10) = O(1)

### Code
See [solution3_optimized.py](solution3_optimized.py)

---

## 🎯 Comparison of Approaches

| Approach | Time | Space | Passes | Readability | When to Use |
|----------|------|-------|--------|-------------|-------------|
| Two-Pass | O(n) | O(1) | 2 | ⭐⭐⭐⭐⭐ Easy | Interviews - clearest logic |
| Single-Pass Counter | O(n) | O(1) | 1 | ⭐⭐⭐⭐ Good | Production code |
| Optimized Single | O(n) | O(1) | 1 | ⭐⭐⭐ Tricky | When asked to optimize |

## 🎤 Interview Discussion Points

### When Interviewer Asks: "Can you do it another way?"

**Path 1: Two-Pass → Single-Pass**
> "Instead of two passes, we can count everything in one pass by tracking both bulls and building frequency maps simultaneously."

**Path 2: Single-Pass → Optimized**
> "We can optimize space slightly by using one array with positive/negative values instead of two separate arrays."

### Complexity Explanation
> "The time is O(n) because we scan the string once (or twice, but that's still linear).
> The space is O(1) because we only use arrays of size 10, which doesn't grow with input size."

### Follow-up Questions You Might Get

**Q: What if input is very large?**
A: Still O(n), but single-pass is better for cache performance.

**Q: Can we parallelize this?**
A: Bulls are easily parallelizable. Cows need synchronization for shared counters.

**Q: What if digits are not 0-9 but arbitrary characters?**
A: Use HashMap instead of array. Time stays O(n), space becomes O(k) where k = unique characters.

---

## 🧪 Test Cases

```python
# Basic
assert getHint("1807", "7810") == "1A3B"
assert getHint("1123", "0111") == "1A1B"

# Edge cases
assert getHint("1", "0") == "0A0B"
assert getHint("1", "1") == "1A0B"
assert getHint("1122", "1222") == "3A0B"

# All cows
assert getHint("1234", "4321") == "0A4B"

# Duplicates
assert getHint("1122", "2211") == "0A4B"
assert getHint("1123", "1111") == "2A0B"
```

## 🔗 Related Problems
- [LeetCode 389 - Find the Difference](https://leetcode.com/problems/find-the-difference/)
- [LeetCode 383 - Ransom Note](https://leetcode.com/problems/ransom-note/)
- [LeetCode 49 - Group Anagrams](https://leetcode.com/problems/group-anagrams/)
