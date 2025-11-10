"""
LC 704 - Binary Search
Difficulty: Easy
Topics: Binary Search, Array
LeetCode 75: Yes (Fundamental)

Given an array of integers nums which is sorted in ascending order, and an integer target,
write a function to search target in nums. If target exists, then return its index.
Otherwise, return -1.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4

Example 2:
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1

Constraints:
- 1 <= nums.length <= 10^4
- -10^4 < nums[i], target < 10^4
- All the integers in nums are unique
- nums is sorted in ascending order

Interview Context:
- Fundamental binary search problem - must know this pattern cold
- Tests understanding of loop invariants and boundary conditions
- Common warmup question or screening question
- Foundation for more complex binary search variants
"""


def search(nums: list[int], target: int) -> int:
    """
    Standard binary search implementation.

    Time: O(log n) - halve search space each iteration
    Space: O(1) - only use a few variables

    Approach:
    1. Initialize left and right pointers to array bounds
    2. While left <= right (search space exists):
       - Calculate mid point (avoiding overflow)
       - If nums[mid] == target, found it - return mid
       - If nums[mid] < target, search right half (left = mid + 1)
       - If nums[mid] > target, search left half (right = mid - 1)
    3. If loop exits, target not found - return -1
    """
    left, right = 0, len(nums) - 1

    while left <= right:
        # Avoid overflow: mid = (left + right) // 2 can overflow in other languages
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1  # Target in right half
        else:
            right = mid - 1  # Target in left half

    return -1  # Target not found


def search_recursive(nums: list[int], target: int) -> int:
    """
    Recursive binary search implementation.

    Time: O(log n)
    Space: O(log n) - recursion call stack

    Approach: Same logic as iterative but using recursion
    """
    def binary_search_helper(left: int, right: int) -> int:
        if left > right:
            return -1  # Base case: search space exhausted

        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            return binary_search_helper(mid + 1, right)  # Search right
        else:
            return binary_search_helper(left, mid - 1)  # Search left

    return binary_search_helper(0, len(nums) - 1)


def search_verbose(nums: list[int], target: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    """
    print(f"\n{'='*60}")
    print(f"Binary Search")
    print(f"{'='*60}")
    print(f"Array: {nums}")
    print(f"Target: {target}")
    print(f"Array length: {len(nums)}")

    left, right = 0, len(nums) - 1
    step = 1

    print(f"\n{'='*60}")
    print("Search process:")
    print(f"{'='*60}")

    while left <= right:
        mid = left + (right - left) // 2

        print(f"\nStep {step}:")
        print(f"  Search space: [{left}, {right}] (size = {right - left + 1})")
        print(f"  Mid index: {mid}")
        print(f"  nums[{mid}] = {nums[mid]}")

        if nums[mid] == target:
            print(f"  ✓ Found target! nums[{mid}] == {target}")
            print(f"\n{'='*60}")
            print(f"Result: Target {target} found at index {mid}")
            print(f"Total steps: {step}")
            print(f"{'='*60}")
            return mid
        elif nums[mid] < target:
            print(f"  nums[{mid}] ({nums[mid]}) < target ({target})")
            print(f"  → Search right half: [{mid + 1}, {right}]")
            left = mid + 1
        else:
            print(f"  nums[{mid}] ({nums[mid]}) > target ({target})")
            print(f"  → Search left half: [{left}, {mid - 1}]")
            right = mid - 1

        step += 1

    print(f"\n{'='*60}")
    print(f"Result: Target {target} not found in array")
    print(f"Total steps: {step - 1}")
    print(f"Search space exhausted")
    print(f"{'='*60}")

    return -1


# Test cases
if __name__ == "__main__":
    print("Testing Standard Binary Search:")
    print("=" * 60)

    # Test 1: Target exists in middle
    nums1 = [-1, 0, 3, 5, 9, 12]
    assert search(nums1, 9) == 4
    print("✓ Test 1: Target in middle → index 4")

    # Test 2: Target doesn't exist
    assert search(nums1, 2) == -1
    print("✓ Test 2: Target not in array → -1")

    # Test 3: Target at beginning
    assert search(nums1, -1) == 0
    print("✓ Test 3: Target at start → index 0")

    # Test 4: Target at end
    assert search(nums1, 12) == 5
    print("✓ Test 4: Target at end → index 5")

    # Test 5: Single element (found)
    assert search([5], 5) == 0
    print("✓ Test 5: Single element (found) → index 0")

    # Test 6: Single element (not found)
    assert search([5], -5) == -1
    print("✓ Test 6: Single element (not found) → -1")

    # Test 7: Two elements
    assert search([1, 3], 3) == 1
    assert search([1, 3], 1) == 0
    assert search([1, 3], 2) == -1
    print("✓ Test 7: Two elements → all cases passed")

    # Test 8: Large array
    nums8 = list(range(0, 10000, 2))  # [0, 2, 4, 6, ..., 9998]
    assert search(nums8, 5000) == 2500
    assert search(nums8, 5001) == -1  # Odd number not in array
    print("✓ Test 8: Large array (5000 elements) → correct")

    # Test 9: Negative numbers
    nums9 = [-100, -50, -25, 0, 25, 50, 100]
    assert search(nums9, -50) == 1
    assert search(nums9, 0) == 3
    assert search(nums9, 100) == 6
    print("✓ Test 9: Negative numbers → all cases passed")

    # Test 10: Target smaller than all elements
    assert search(nums1, -10) == -1
    print("✓ Test 10: Target < min → -1")

    # Test 11: Target larger than all elements
    assert search(nums1, 100) == -1
    print("✓ Test 11: Target > max → -1")

    print("\n" + "=" * 60)
    print("Testing Recursive Version:")
    print("=" * 60)

    # Test recursive version
    assert search_recursive(nums1, 9) == 4
    print("✓ Test 1 (recursive): Target found → index 4")

    assert search_recursive(nums1, 2) == -1
    print("✓ Test 2 (recursive): Target not found → -1")

    assert search_recursive([5], 5) == 0
    print("✓ Test 3 (recursive): Single element → index 0")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    # Example 1: Target exists
    search_verbose([-1, 0, 3, 5, 9, 12], 9)

    # Example 2: Target doesn't exist
    search_verbose([-1, 0, 3, 5, 9, 12], 2)

    # Example 3: Target at boundary
    search_verbose([1, 3, 5, 7, 9, 11, 13, 15], 1)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(log n)")
    print("  - Each iteration cuts search space in half")
    print("  - After k iterations: search space = n / 2^k")
    print("  - When search space = 1: n / 2^k = 1 → k = log₂(n)")
    print("  - Example: 1024 elements → max 10 comparisons")
    print("  - Example: 1,000,000 elements → max 20 comparisons")
    print("\nSpace Complexity:")
    print("  - Iterative: O(1) - only use left, right, mid variables")
    print("  - Recursive: O(log n) - recursion call stack depth")

    print("\n" + "=" * 60)
    print("Key Binary Search Insights:")
    print("=" * 60)
    print("1. Loop Invariant: nums[left-1] < target < nums[right+1]")
    print("   - Maintains: target must be in [left, right] if it exists")
    print("\n2. Mid Calculation: left + (right - left) // 2")
    print("   - WHY? (left + right) // 2 can overflow in C++/Java")
    print("   - In Python: no overflow, but good practice for consistency")
    print("\n3. Loop Condition: while left <= right")
    print("   - WHY <=? Need to check when left == right (single element)")
    print("   - If left > right: search space empty, target not found")
    print("\n4. Update Rules:")
    print("   - Found: return immediately")
    print("   - Too small: left = mid + 1 (exclude mid, search right)")
    print("   - Too large: right = mid - 1 (exclude mid, search left)")
    print("   - ALWAYS exclude mid when updating (avoid infinite loop)")

    print("\n" + "=" * 60)
    print("Common Binary Search Mistakes:")
    print("=" * 60)
    print("❌ Using (left + right) // 2 → can overflow in other languages")
    print("✓ Use left + (right - left) // 2")
    print("\n❌ Using while left < right (misses single element case)")
    print("✓ Use while left <= right")
    print("\n❌ Updating with left = mid or right = mid")
    print("✓ Always exclude mid: left = mid + 1, right = mid - 1")
    print("\n❌ Not handling empty array")
    print("✓ Check if len(nums) == 0 (though constraints say >= 1 here)")
    print("\n❌ Returning wrong value when not found")
    print("✓ Return -1 (not None, not 0)")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• State the constraint: 'nums is sorted in ascending order'")
    print("• Mention time complexity: 'O(log n) vs O(n) linear search'")
    print("• Walk through a small example (3-5 elements)")
    print("• Test edge cases: empty, single element, target at boundaries")
    print("• Discuss trade-offs: binary vs linear search")
    print("  - Binary search: O(log n) search, requires sorted array")
    print("  - Linear search: O(n) search, works on unsorted")
    print("  - If array is unsorted: O(n log n) sort + O(log n) search")
    print("  - For single search: sorting overhead not worth it")
    print("  - For multiple searches: amortize sorting cost")

    print("\n" + "=" * 60)
    print("Common Follow-ups:")
    print("=" * 60)
    print("1. What if array has duplicates? Find first/last occurrence?")
    print("   → Use modified binary search (continue after finding)")
    print("\n2. What if array is rotated? (e.g., [4,5,6,7,0,1,2])")
    print("   → Determine which half is sorted, then decide direction")
    print("\n3. What if array is not sorted?")
    print("   → Either sort first O(n log n) or use linear search O(n)")
    print("\n4. Can you do better than O(log n)?")
    print("   → No, for comparison-based search in sorted array")
    print("   → With extra info (uniform distribution): interpolation search O(log log n)")
    print("\n5. What about space optimization?")
    print("   → Already O(1) for iterative, can't do better")

    print("\n" + "=" * 60)
    print("When NOT to Use Binary Search:")
    print("=" * 60)
    print("× Unsorted array (unless sorting is acceptable)")
    print("× Linked list (no random access, O(n) to get middle)")
    print("× Small arrays (n < 10: linear search is fine)")
    print("× Need all occurrences (still useful as starting point)")
    print("× Dynamic data with frequent insertions/deletions")
    print("  → Consider balanced BST (TreeSet/TreeMap) instead")
