"""
LC 3 - Longest Substring Without Repeating Characters
Difficulty: Medium
Topics: Hash Table, String, Sliding Window
LeetCode 75: Yes (Essential sliding window problem)

Given a string s, find the length of the longest substring without repeating characters.

Example 1:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.

Example 2:
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.

Example 3:
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

Constraints:
- 0 <= s.length <= 5 * 10^4
- s consists of English letters, digits, symbols and spaces.

Interview Context:
- One of THE most common sliding window problems
- Tests understanding of variable window expansion/contraction
- Shows ability to use hash set/map for tracking
- Foundation for more complex sliding window problems
- Asked by: Google, Facebook, Amazon, Microsoft, Apple
"""


def lengthOfLongestSubstring(s: str) -> int:
    """
    Sliding window with set - Optimal solution.

    Time: O(n) - each character visited at most twice (once by right, once by left)
    Space: O(min(n, m)) where m is charset size (26 for lowercase, 128 for ASCII)

    Approach:
    1. Use set to track characters in current window
    2. Expand window by moving right pointer
    3. When duplicate found, contract window from left until duplicate removed
    4. Track maximum window size seen

    Key insight:
    - While loop contracts window when duplicate exists
    - Each character added once (right++) and removed once (left++)
    - Total operations: 2n → O(n) not O(n²)
    """
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Contract window while duplicate exists
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # Add current character
        char_set.add(s[right])

        # Update max length
        max_length = max(max_length, right - left + 1)

    return max_length


def lengthOfLongestSubstring_hashmap(s: str) -> int:
    """
    Sliding window with hashmap - More efficient contraction.

    Time: O(n) - each character visited once
    Space: O(min(n, m)) where m is charset size

    Optimization over set approach:
    - Instead of removing characters one by one, jump left pointer directly
    - Use hashmap to store last seen index of each character
    - When duplicate found, jump left to max(left, last_seen_index + 1)

    Key insight:
    - No while loop needed for contraction
    - Jump directly to position after duplicate
    - Faster in practice, especially for long repeated sequences
    """
    char_index = {}  # char -> last seen index
    left = 0
    max_length = 0

    for right in range(len(s)):
        # If character seen before AND it's in current window
        if s[right] in char_index and char_index[s[right]] >= left:
            # Jump left pointer to position after last occurrence
            left = char_index[s[right]] + 1

        # Update last seen index
        char_index[s[right]] = right

        # Update max length
        max_length = max(max_length, right - left + 1)

    return max_length


def lengthOfLongestSubstring_brute_force(s: str) -> int:
    """
    Brute force - Check all substrings.

    Time: O(n³) - O(n²) substrings × O(n) to check each for uniqueness
    Space: O(min(n, m)) for set to check uniqueness

    Approach:
    1. Try all possible substrings (i to j)
    2. For each substring, check if all characters are unique
    3. Track maximum length

    Why this is slow:
    - Rechecks same characters multiple times
    - Doesn't reuse information from previous substrings
    - Only use this to show optimization gain
    """
    max_length = 0
    n = len(s)

    for i in range(n):
        for j in range(i, n):
            # Check if substring s[i:j+1] has unique characters
            substring = s[i:j+1]
            if len(substring) == len(set(substring)):
                max_length = max(max_length, len(substring))

    return max_length


def lengthOfLongestSubstring_verbose(s: str) -> int:
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 70)
    print("Longest Substring Without Repeating Characters - Detailed Walkthrough")
    print("=" * 70)
    print(f"Input string: '{s}'")
    print(f"Length: {len(s)}")
    print()

    if not s:
        print("Empty string → return 0")
        return 0

    char_set = set()
    left = 0
    max_length = 0
    best_window = ""

    print("Starting sliding window process:")
    print("-" * 70)

    for right in range(len(s)):
        print(f"\nStep {right + 1}: right={right}, char='{s[right]}'")

        # Contract window while duplicate exists
        contractions = 0
        while s[right] in char_set:
            print(f"  ❌ Duplicate '{s[right]}' found! Contracting window...")
            print(f"     Removing '{s[left]}' from position {left}")
            char_set.remove(s[left])
            left += 1
            contractions += 1

        if contractions > 0:
            print(f"  → Window contracted {contractions} times, new left={left}")

        # Add current character
        char_set.add(s[right])
        current_window = s[left:right+1]
        current_length = right - left + 1

        print(f"  ✓ Added '{s[right]}' to window")
        print(f"  Current window: [{left}:{right}] = '{current_window}'")
        print(f"  Current set: {{{', '.join(sorted(char_set))}}} (size={len(char_set)})")
        print(f"  Window length: {current_length}")

        # Update max length
        if current_length > max_length:
            max_length = current_length
            best_window = current_window
            print(f"  🎯 NEW MAXIMUM: {max_length} (window: '{best_window}')")
        else:
            print(f"  Current max: {max_length} (window: '{best_window}')")

    print("\n" + "=" * 70)
    print(f"Final Result: {max_length}")
    print(f"Longest substring: '{best_window}'")
    print("=" * 70)

    return max_length


# Test cases
if __name__ == "__main__":
    print("Testing Longest Substring Without Repeating Characters:")
    print("=" * 70)

    # Test 1: Standard case with repeating pattern
    s1 = "abcabcbb"
    result1 = lengthOfLongestSubstring(s1)
    assert result1 == 3  # "abc"
    print(f"✓ Test 1: '{s1}' → {result1} ('abc')")

    # Test 2: All same characters
    s2 = "bbbbb"
    result2 = lengthOfLongestSubstring(s2)
    assert result2 == 1  # "b"
    print(f"✓ Test 2: '{s2}' → {result2} ('b')")

    # Test 3: Mixed pattern
    s3 = "pwwkew"
    result3 = lengthOfLongestSubstring(s3)
    assert result3 == 3  # "wke" or "kew"
    print(f"✓ Test 3: '{s3}' → {result3} ('wke')")

    # Test 4: Empty string
    s4 = ""
    result4 = lengthOfLongestSubstring(s4)
    assert result4 == 0
    print(f"✓ Test 4: '{s4}' (empty) → {result4}")

    # Test 5: Single character
    s5 = "a"
    result5 = lengthOfLongestSubstring(s5)
    assert result5 == 1
    print(f"✓ Test 5: '{s5}' → {result5}")

    # Test 6: All unique characters
    s6 = "abcdef"
    result6 = lengthOfLongestSubstring(s6)
    assert result6 == 6
    print(f"✓ Test 6: '{s6}' → {result6} (entire string)")

    # Test 7: Spaces and special characters
    s7 = "a b c d a"
    result7 = lengthOfLongestSubstring(s7)
    assert result7 == 5  # "b c d a" or "a b c d"
    print(f"✓ Test 7: '{s7}' → {result7} (includes spaces)")

    # Test 8: Long repeating sequence
    s8 = "dvdf"
    result8 = lengthOfLongestSubstring(s8)
    assert result8 == 3  # "vdf"
    print(f"✓ Test 8: '{s8}' → {result8} ('vdf')")

    # Test 9: Pattern at end
    s9 = "abcdefga"
    result9 = lengthOfLongestSubstring(s9)
    assert result9 == 7  # "bcdefga"
    print(f"✓ Test 9: '{s9}' → {result9} ('bcdefga')")

    # Test 10: Two character repeat
    s10 = "au"
    result10 = lengthOfLongestSubstring(s10)
    assert result10 == 2
    print(f"✓ Test 10: '{s10}' → {result10}")

    # Test 11: Verify all approaches give same result
    test_strings = ["abcabcbb", "bbbbb", "pwwkew", "dvdf", ""]
    for s in test_strings:
        set_result = lengthOfLongestSubstring(s)
        map_result = lengthOfLongestSubstring_hashmap(s)
        brute_result = lengthOfLongestSubstring_brute_force(s)
        assert set_result == map_result == brute_result
    print(f"✓ Test 11: All three approaches match on {len(test_strings)} test cases")

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - Example 1")
    print("=" * 70)
    lengthOfLongestSubstring_verbose("abcabcbb")

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - Example 2")
    print("=" * 70)
    lengthOfLongestSubstring_verbose("pwwkew")

    print("\n" + "=" * 70)
    print("DETAILED WALKTHROUGH - Example 3")
    print("=" * 70)
    lengthOfLongestSubstring_verbose("dvdf")

    print("\n" + "=" * 70)
    print("Complexity Analysis:")
    print("=" * 70)
    print("Approach 1: Sliding Window with Set")
    print("  Time: O(n) - each character visited at most twice")
    print("    • Right pointer: visits each character once → n operations")
    print("    • Left pointer: visits each character at most once → n operations")
    print("    • Total: 2n → O(n)")
    print("  Space: O(min(n, m)) where m is charset size")
    print("    • Set stores at most min(n, 26) characters (for lowercase)")
    print("    • For ASCII: min(n, 128)")
    print("    • For Unicode: min(n, 65536)")

    print("\nApproach 2: Sliding Window with HashMap")
    print("  Time: O(n) - each character visited exactly once")
    print("    • Right pointer: visits each character once → n operations")
    print("    • Left pointer: jumps directly (no while loop) → O(1) per step")
    print("    • Total: n → O(n)")
    print("  Space: O(min(n, m)) - same as set approach")
    print("  Note: Faster in practice, especially with long repeated sequences")

    print("\nApproach 3: Brute Force")
    print("  Time: O(n³)")
    print("    • O(n²) substrings to check")
    print("    • O(n) to check each substring for uniqueness")
    print("    • Total: n² × n = n³")
    print("  Space: O(min(n, m)) for uniqueness check")

    print("\nOptimization gain: O(n³) → O(n) = 100x to 1000x faster!")

    print("\n" + "=" * 70)
    print("Key Algorithm Insights:")
    print("=" * 70)
    print("1. Why O(n) not O(n²)?")
    print("   • Despite nested while loop, each character added once and removed once")
    print("   • Right pointer: moves from 0 to n-1 (n operations)")
    print("   • Left pointer: moves from 0 to n-1 (n operations total, not per iteration!)")
    print("   • Each character visited at most twice → 2n → O(n)")

    print("\n2. Set vs HashMap approach:")
    print("   • Set: Contract window with while loop until duplicate removed")
    print("   • HashMap: Jump left pointer directly to position after duplicate")
    print("   • HashMap is faster when there are long repeated sequences")
    print("   • Example: 'aaaaaab' → Set does 5 removals, HashMap jumps directly")

    print("\n3. Window invariant:")
    print("   • At all times, window [left, right] contains only unique characters")
    print("   • When adding s[right], if duplicate found, contract until unique again")
    print("   • This maintains the 'no duplicates' property")

    print("\n4. Why track maximum instead of returning current?")
    print("   • Window size fluctuates (expands and contracts)")
    print("   • Need to remember largest window ever seen")
    print("   • Can't just return final window size (might have contracted at end)")

    print("\n" + "=" * 70)
    print("Visual Example: s = 'abcabcbb'")
    print("=" * 70)
    print("Step-by-step window evolution:")
    print()
    print("Index:  0 1 2 3 4 5 6 7")
    print("String: a b c a b c b b")
    print()
    print("Step 1: [a] → length=1, max=1")
    print("        ↑")
    print("        L,R")
    print()
    print("Step 2: [a b] → length=2, max=2")
    print("        ↑   ↑")
    print("        L   R")
    print()
    print("Step 3: [a b c] → length=3, max=3")
    print("        ↑     ↑")
    print("        L     R")
    print()
    print("Step 4: [a b c] a (duplicate 'a' found!)")
    print("        ↑       ↑")
    print("        L       R")
    print("        Remove 'a', move L:")
    print("          [b c a] → length=3, max=3")
    print("          ↑     ↑")
    print("          L     R")
    print()
    print("Step 5: [b c a] b (duplicate 'b' found!)")
    print("          ↑       ↑")
    print("          L       R")
    print("        Remove 'b', move L:")
    print("            [c a b] → length=3, max=3")
    print("            ↑     ↑")
    print("            L     R")
    print()
    print("Step 6: [c a b] c (duplicate 'c' found!)")
    print("            ↑       ↑")
    print("            L       R")
    print("        Remove 'c', move L:")
    print("              [a b c] → length=3, max=3")
    print("              ↑     ↑")
    print("              L     R")
    print()
    print("Step 7: [a b c] b (duplicate 'b' found!)")
    print("              ↑       ↑")
    print("              L       R")
    print("        Remove 'a', 'b', move L:")
    print("                  [c b] → length=2, max=3")
    print("                  ↑   ↑")
    print("                  L   R")
    print()
    print("Step 8: [c b] b (duplicate 'b' found!)")
    print("                  ↑     ↑")
    print("                  L     R")
    print("        Remove 'c', 'b', move L:")
    print("                      [b] → length=1, max=3")
    print("                      ↑ ↑")
    print("                      L,R")
    print()
    print("Final answer: max=3 (substring 'abc')")

    print("\n" + "=" * 70)
    print("Common Mistakes:")
    print("=" * 70)
    print("❌ Using while s[right] in char_set and char_set:")
    print("   → Unnecessary check, set is never empty when duplicate found")
    print("✓ Just while s[right] in char_set:")

    print("\n❌ Forgetting to update max_length:")
    print("   → Must track maximum at each step")
    print("✓ max_length = max(max_length, right - left + 1)")

    print("\n❌ Using left = char_index[s[right]] instead of left = max(...):")
    print("   → Left pointer can move backwards! Must use max(left, index + 1)")
    print("✓ left = max(left, char_index[s[right]] + 1)")

    print("\n❌ Not adding 1 when calculating length:")
    print("   → If left=0, right=2, length should be 3 not 2")
    print("✓ length = right - left + 1")

    print("\n❌ Checking char_index[s[right]] >= 0:")
    print("   → Index 0 is valid! Must check if key exists or use >= left")
    print("✓ if s[right] in char_index and char_index[s[right]] >= left:")

    print("\n" + "=" * 70)
    print("Interview Tips:")
    print("=" * 70)
    print("• Start with brute force, then optimize to sliding window")
    print("• Explain why it's O(n) not O(n²) (each char visited max twice)")
    print("• Mention both set and hashmap approaches")
    print("• Draw the window movement on paper/whiteboard")
    print("• Test with edge cases: empty string, single char, all unique, all same")
    print("• Discuss space complexity: O(min(n, m)) where m is charset")
    print("• Clarify if input is ASCII, lowercase only, or Unicode")

    print("\n" + "=" * 70)
    print("Follow-up Questions:")
    print("=" * 70)
    print("Q: What if we need to return the actual substring, not just length?")
    print("A: Track start and end indices when updating max_length:")
    print("   if current_length > max_length:")
    print("       max_length = current_length")
    print("       result_start = left")
    print("   return s[result_start:result_start + max_length]")

    print("\nQ: What if we allow at most k duplicates?")
    print("A: Use hashmap to count frequencies, contract when count > k:")
    print("   char_count[s[right]] += 1")
    print("   while char_count[s[right]] > k:")
    print("       char_count[s[left]] -= 1")
    print("       left += 1")

    print("\nQ: What if we want longest substring with at most k distinct chars?")
    print("A: Track distinct count, contract when > k:")
    print("   while len(char_count) > k:")
    print("       char_count[s[left]] -= 1")
    print("       if char_count[s[left]] == 0:")
    print("           del char_count[s[left]]")
    print("       left += 1")

    print("\nQ: Can this be done with a fixed window?")
    print("A: No, window must be variable. We don't know the answer beforehand.")

    print("\nQ: What about Unicode characters (emojis, Chinese, etc.)?")
    print("A: Same algorithm works! Set/dict can handle any hashable objects.")
    print("   Space complexity becomes O(min(n, 65536)) for full Unicode.")

    print("\n" + "=" * 70)
    print("Related Problems:")
    print("=" * 70)
    print("• LC 159: Longest Substring with At Most Two Distinct Characters")
    print("• LC 340: Longest Substring with At Most K Distinct Characters")
    print("• LC 76: Minimum Window Substring (harder variant)")
    print("• LC 438: Find All Anagrams in a String (fixed window variant)")
    print("• LC 567: Permutation in String (fixed window variant)")
    print("• LC 992: Subarrays with K Different Integers (hardest variant)")

    print("\n" + "=" * 70)
    print("Pattern Recognition:")
    print("=" * 70)
    print("This is a VARIABLE SLIDING WINDOW problem. Recognize by:")
    print("✓ Need to find longest/shortest substring/subarray")
    print("✓ Constraint on window content (no duplicates, at most k distinct, etc.)")
    print("✓ Window size is not fixed")
    print("✓ Can use two pointers to maintain valid window")

    print("\nTemplate for variable sliding window:")
    print("  1. Initialize left = 0, result = 0")
    print("  2. Expand window with right pointer (for loop)")
    print("  3. Update window state (add s[right] to set/map)")
    print("  4. Contract window while constraint violated (while loop)")
    print("  5. Update result with current window size")
    print("  6. Return result")

    print("\n" + "=" * 70)
    print("Why This Problem Is Important:")
    print("=" * 70)
    print("1. Foundation for all sliding window problems")
    print("2. Demonstrates O(n) optimization from O(n²) or O(n³)")
    print("3. Shows how to maintain window invariants")
    print("4. Teaches set vs hashmap trade-offs")
    print("5. Common in FAANG interviews")
    print("6. Pattern extends to many other problems")
    print("7. Tests ability to analyze time complexity correctly")

    print("\n" + "=" * 70)
    print("All tests passed! 🎉")
    print("=" * 70)
