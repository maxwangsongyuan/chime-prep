"""
LC 215 - Kth Largest Element in an Array
Difficulty: Medium
Topics: Array, Divide and Conquer, Sorting, Heap, Quick Select
LeetCode 75: Yes (Fundamental)

Given an integer array nums and an integer k, return the kth largest element in the array.
Note that it is the kth largest element in the sorted order, not the kth distinct element.

You must solve it in O(n) time complexity.

Example 1:
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
Explanation: The 2nd largest element is 5

Example 2:
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
Explanation: The 4th largest element is 4

Constraints:
- 1 <= k <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

Interview Context:
- Extremely common (LeetCode 75, top 100)
- Tests understanding of Quick Select algorithm
- Perfect demonstration of partition-based selection
- FAANG companies love this problem (Amazon, Facebook, Google)
- Key insight: Don't need to fully sort, just partition to find kth element
"""


def findKthLargest(nums: list[int], k: int) -> int:
    """
    Quick Select approach - O(n) average time!

    Time: O(n) average, O(n²) worst case
    Space: O(1) - in-place partitioning

    Approach:
    1. Convert problem: kth largest = (n - k)th smallest (0-indexed)
    2. Use quick select to find the element at target index
    3. Partition array and only recurse on side containing target

    Key insight: After partition, pivot is in final position!
    - If pivot_idx == target_idx: found it!
    - If pivot_idx < target_idx: target is in right partition
    - If pivot_idx > target_idx: target is in left partition
    """
    def quick_select(left: int, right: int, k_smallest: int) -> int:
        """
        Find kth smallest element in nums[left:right+1].

        Args:
            left: start index
            right: end index
            k_smallest: target index (0-indexed)

        Returns:
            kth smallest element
        """
        # Partition array
        pivot_idx = partition(left, right)

        # Check if we found the target
        if pivot_idx == k_smallest:
            return nums[pivot_idx]
        elif pivot_idx < k_smallest:
            # Target is in right partition
            return quick_select(pivot_idx + 1, right, k_smallest)
        else:
            # Target is in left partition
            return quick_select(left, pivot_idx - 1, k_smallest)

    def partition(left: int, right: int) -> int:
        """
        Lomuto partition: pivot is nums[right].

        Returns:
            final position of pivot
        """
        pivot = nums[right]
        i = left - 1  # Index of smaller element

        for j in range(left, right):
            if nums[j] <= pivot:
                i += 1
                nums[i], nums[j] = nums[j], nums[i]

        # Place pivot in correct position
        nums[i + 1], nums[right] = nums[right], nums[i + 1]
        return i + 1

    # kth largest = (n - k)th smallest (0-indexed)
    n = len(nums)
    return quick_select(0, n - 1, n - k)


def findKthLargest_randomized(nums: list[int], k: int) -> int:
    """
    Randomized Quick Select - avoids worst case O(n²).

    Time: O(n) average (even with worst-case input patterns)
    Space: O(1)

    Approach: Same as standard quick select but randomize pivot choice
    """
    import random

    def quick_select(left: int, right: int, k_smallest: int) -> int:
        # Randomize pivot to avoid worst case
        pivot_idx = random.randint(left, right)
        nums[pivot_idx], nums[right] = nums[right], nums[pivot_idx]

        # Partition with randomized pivot
        pivot_idx = partition(left, right)

        if pivot_idx == k_smallest:
            return nums[pivot_idx]
        elif pivot_idx < k_smallest:
            return quick_select(pivot_idx + 1, right, k_smallest)
        else:
            return quick_select(left, pivot_idx - 1, k_smallest)

    def partition(left: int, right: int) -> int:
        pivot = nums[right]
        i = left - 1

        for j in range(left, right):
            if nums[j] <= pivot:
                i += 1
                nums[i], nums[j] = nums[j], nums[i]

        nums[i + 1], nums[right] = nums[right], nums[i + 1]
        return i + 1

    n = len(nums)
    return quick_select(0, n - 1, n - k)


def findKthLargest_min_heap(nums: list[int], k: int) -> int:
    """
    Min heap approach - keep k largest elements.

    Time: O(n log k)
    Space: O(k) - heap size

    Approach:
    1. Build min heap of size k
    2. For remaining elements:
       - If element > heap min: replace min with element
    3. Heap min is kth largest
    """
    import heapq

    # Build min heap of first k elements
    heap = nums[:k]
    heapq.heapify(heap)

    # Process remaining elements
    for num in nums[k:]:
        if num > heap[0]:
            heapq.heapreplace(heap, num)

    return heap[0]


def findKthLargest_max_heap(nums: list[int], k: int) -> int:
    """
    Max heap approach - extract k largest elements.

    Time: O(n + k log n)
    Space: O(n) - heap size

    Approach:
    1. Build max heap from all elements: O(n)
    2. Extract max k times: O(k log n)
    3. kth extracted element is answer
    """
    import heapq

    # Python only has min heap, so negate values for max heap
    heap = [-num for num in nums]
    heapq.heapify(heap)

    # Extract max k times
    for _ in range(k - 1):
        heapq.heappop(heap)

    return -heapq.heappop(heap)


def findKthLargest_sorting(nums: list[int], k: int) -> int:
    """
    Sorting approach - simple but not optimal.

    Time: O(n log n)
    Space: O(1) or O(n) depending on sort algorithm

    Approach: Sort and return kth from end
    """
    nums.sort()
    return nums[len(nums) - k]


def findKthLargest_verbose(nums: list[int], k: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    """
    print(f"\n{'='*60}")
    print(f"Quick Select - Find {k}th Largest Element")
    print(f"{'='*60}")
    print(f"Array: {nums}")
    print(f"k: {k}")
    print(f"Array length: {len(nums)}")

    n = len(nums)
    target_idx = n - k
    print(f"\n{k}th largest = ({n} - {k})th smallest = index {target_idx} (0-indexed)")

    print(f"\n{'='*60}")
    print("Quick Select Process:")
    print(f"{'='*60}")

    step = 1

    def quick_select(left: int, right: int, k_smallest: int, depth: int = 0) -> int:
        nonlocal step
        indent = "  " * depth

        print(f"\n{indent}Step {step}:")
        print(f"{indent}  Search range: [{left}, {right}]")
        print(f"{indent}  Subarray: {nums[left:right+1]}")
        print(f"{indent}  Target index: {k_smallest}")

        # Partition
        print(f"{indent}  Partitioning with pivot = nums[{right}] = {nums[right]}...")
        pivot_idx = partition(left, right, depth)

        print(f"{indent}  After partition:")
        print(f"{indent}    Array: {nums}")
        print(f"{indent}    Pivot at index {pivot_idx}, value = {nums[pivot_idx]}")
        print(f"{indent}    Left partition: {nums[left:pivot_idx]} (all ≤ {nums[pivot_idx]})")
        print(f"{indent}    Right partition: {nums[pivot_idx+1:right+1]} (all ≥ {nums[pivot_idx]})")

        step += 1

        if pivot_idx == k_smallest:
            print(f"\n{indent}  ✓ Found! Pivot index {pivot_idx} == target index {k_smallest}")
            print(f"{indent}  Answer: {nums[pivot_idx]}")
            return nums[pivot_idx]
        elif pivot_idx < k_smallest:
            print(f"{indent}  Pivot index {pivot_idx} < target index {k_smallest}")
            print(f"{indent}  → Search right partition: [{pivot_idx + 1}, {right}]")
            return quick_select(pivot_idx + 1, right, k_smallest, depth + 1)
        else:
            print(f"{indent}  Pivot index {pivot_idx} > target index {k_smallest}")
            print(f"{indent}  → Search left partition: [{left}, {pivot_idx - 1}]")
            return quick_select(left, pivot_idx - 1, k_smallest, depth + 1)

    def partition(left: int, right: int, depth: int) -> int:
        indent = "  " * depth
        pivot = nums[right]
        i = left - 1

        print(f"{indent}    Partition process:")
        for j in range(left, right):
            if nums[j] <= pivot:
                i += 1
                if i != j:
                    print(f"{indent}      Swap: nums[{i}]={nums[i]} ↔ nums[{j}]={nums[j]}")
                    nums[i], nums[j] = nums[j], nums[i]

        print(f"{indent}      Place pivot: nums[{i+1}]={nums[i+1]} ↔ nums[{right}]={pivot}")
        nums[i + 1], nums[right] = nums[right], nums[i + 1]
        return i + 1

    result = quick_select(0, n - 1, target_idx, 0)

    print(f"\n{'='*60}")
    print(f"Final Answer: {result}")
    print(f"Total steps: {step - 1}")
    print(f"{'='*60}")

    return result


# Test cases
if __name__ == "__main__":
    print("Testing Quick Select - Kth Largest Element:")
    print("=" * 60)

    # Test 1: Example 1
    nums1 = [3, 2, 1, 5, 6, 4]
    assert findKthLargest(nums1.copy(), 2) == 5
    print("✓ Test 1: [3,2,1,5,6,4], k=2 → 5")

    # Test 2: Example 2
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    assert findKthLargest(nums2.copy(), 4) == 4
    print("✓ Test 2: [3,2,3,1,2,4,5,5,6], k=4 → 4")

    # Test 3: k=1 (largest element)
    nums3 = [7, 10, 4, 3, 20, 15]
    assert findKthLargest(nums3.copy(), 1) == 20
    print("✓ Test 3: k=1 (largest) → 20")

    # Test 4: k=n (smallest element)
    assert findKthLargest(nums3.copy(), 6) == 3
    print("✓ Test 4: k=6 (smallest) → 3")

    # Test 5: Single element
    assert findKthLargest([5], 1) == 5
    print("✓ Test 5: Single element → 5")

    # Test 6: Two elements
    assert findKthLargest([3, 2], 1) == 3
    assert findKthLargest([3, 2], 2) == 2
    print("✓ Test 6: Two elements → all cases passed")

    # Test 7: All same elements
    nums7 = [5, 5, 5, 5, 5]
    assert findKthLargest(nums7.copy(), 3) == 5
    print("✓ Test 7: All same elements → 5")

    # Test 8: Already sorted (ascending)
    nums8 = [1, 2, 3, 4, 5]
    assert findKthLargest(nums8.copy(), 2) == 4
    print("✓ Test 8: Already sorted ascending → 4")

    # Test 9: Already sorted (descending)
    nums9 = [5, 4, 3, 2, 1]
    assert findKthLargest(nums9.copy(), 2) == 4
    print("✓ Test 9: Already sorted descending → 4")

    # Test 10: Negative numbers
    nums10 = [-1, -5, 2, 0, -3]
    assert findKthLargest(nums10.copy(), 2) == 0
    print("✓ Test 10: Negative numbers → 0")

    # Test 11: Large array
    import random
    nums11 = [random.randint(-100, 100) for _ in range(1000)]
    expected = sorted(nums11, reverse=True)[4]  # 5th largest
    assert findKthLargest(nums11.copy(), 5) == expected
    print("✓ Test 11: Large array (1000 elements) → correct")

    print("\n" + "=" * 60)
    print("Testing Alternative Approaches:")
    print("=" * 60)

    # Test randomized version
    nums_test = [3, 2, 1, 5, 6, 4]
    assert findKthLargest_randomized(nums_test.copy(), 2) == 5
    print("✓ Test 1 (randomized): Quick Select with random pivot → 5")

    # Test min heap
    assert findKthLargest_min_heap(nums_test.copy(), 2) == 5
    print("✓ Test 2 (min heap): O(n log k) approach → 5")

    # Test max heap
    assert findKthLargest_max_heap(nums_test.copy(), 2) == 5
    print("✓ Test 3 (max heap): O(n + k log n) approach → 5")

    # Test sorting
    assert findKthLargest_sorting(nums_test.copy(), 2) == 5
    print("✓ Test 4 (sorting): O(n log n) approach → 5")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    findKthLargest_verbose([3, 2, 1, 5, 6, 4], 2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Quick Select (Standard):")
    print("  Time: O(n) average, O(n²) worst case")
    print("    - Best case: Always partition near middle → T(n) = T(n/2) + O(n) = O(n)")
    print("    - Average case: Random pivot → expected O(n)")
    print("    - Worst case: Always partition at end → T(n) = T(n-1) + O(n) = O(n²)")
    print("  Space: O(1) - in-place partitioning")
    print("  Note: Randomized version guarantees O(n) expected time")

    print("\nMin Heap:")
    print("  Time: O(n log k)")
    print("    - Build initial heap: O(k)")
    print("    - Process n-k elements: O((n-k) log k)")
    print("    - Total: O(n log k)")
    print("  Space: O(k) - heap size")
    print("  Best when: k << n (small k)")

    print("\nMax Heap:")
    print("  Time: O(n + k log n)")
    print("    - Heapify: O(n)")
    print("    - Extract k times: O(k log n)")
    print("  Space: O(n) - full heap")
    print("  Best when: k << n and need all k largest")

    print("\nSorting:")
    print("  Time: O(n log n)")
    print("  Space: O(1) or O(n) depending on sort")
    print("  Simplest but not optimal")

    print("\n" + "=" * 60)
    print("Why Quick Select is O(n) Average Time:")
    print("=" * 60)
    print("1. Recurrence Relation:")
    print("   T(n) = T(n/2) + O(n)  [average case]")
    print("")
    print("2. Work at Each Level:")
    print("   Level 0: n work")
    print("   Level 1: n/2 work")
    print("   Level 2: n/4 work")
    print("   Level 3: n/8 work")
    print("   ...")
    print("")
    print("3. Total Work:")
    print("   n + n/2 + n/4 + n/8 + ... = n(1 + 1/2 + 1/4 + ...) = 2n = O(n)")
    print("")
    print("4. Key Insight:")
    print("   Unlike Quick Sort which recurses on BOTH partitions,")
    print("   Quick Select only recurses on ONE partition!")
    print("   This reduces time from O(n log n) to O(n)")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Converting kth Largest to kth Smallest:")
    print("   - kth largest = (n - k)th smallest (0-indexed)")
    print("   - Example: n=6, k=2 → 2nd largest = (6-2)=4th smallest")
    print("   - Sorted: [1,2,3,4,5,6] → index 4 (0-indexed) = 5")

    print("\n2. Partition Invariant:")
    print("   - After partition, pivot is in FINAL position")
    print("   - All elements left of pivot are ≤ pivot")
    print("   - All elements right of pivot are ≥ pivot")
    print("   - This is the KEY insight!")

    print("\n3. Decision Logic:")
    print("   - If pivot_idx == target: FOUND!")
    print("   - If pivot_idx < target: search RIGHT (target is larger)")
    print("   - If pivot_idx > target: search LEFT (target is smaller)")

    print("\n4. Why Only One Recursive Call?")
    print("   - We know which side target is on after partition")
    print("   - Only need to search that side")
    print("   - This reduces O(n log n) to O(n)!")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Forgetting to convert kth largest to kth smallest")
    print("✓ Use: target_idx = n - k")

    print("\n❌ Sorting the entire array (O(n log n))")
    print("✓ Use Quick Select for O(n) average time")

    print("\n❌ Recursing on both partitions (like quick sort)")
    print("✓ Only recurse on partition containing target")

    print("\n❌ Not randomizing pivot (vulnerable to worst case)")
    print("✓ Use random pivot or median-of-three")

    print("\n❌ Off-by-one errors in k conversion")
    print("✓ Remember: kth largest (1-indexed) = (n-k)th smallest (0-indexed)")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Immediately recognize this as Quick Select problem")
    print("• Mention time complexity trade-off: O(n) vs O(n log n)")
    print("• Explain why Quick Select is O(n) (only one recursive call)")
    print("• Discuss worst case and how to avoid (randomization)")
    print("• Consider heap approaches if asked for alternatives")
    print("• Test edge cases: k=1 (max), k=n (min), duplicates")
    print("• Mention practical use: finding median, percentiles, top k")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: What if k is very small (e.g., k=3)?")
    print("A: Min heap is better! O(n log k) with k=3 → O(n)")
    print("   Quick Select is O(n) but has higher constants.")

    print("\nQ: What if we need top k elements, not just kth largest?")
    print("A: After Quick Select, all elements to right of pivot are top k.")
    print("   Return nums[n-k:] for unsorted top k elements.")

    print("\nQ: Can you handle duplicates?")
    print("A: Yes! Partition works with duplicates. Use <= in comparison.")

    print("\nQ: How to avoid worst case O(n²)?")
    print("A: Three approaches:")
    print("   1. Randomize pivot (shuffle or random.randint)")
    print("   2. Median-of-three (take median of first, mid, last)")
    print("   3. Introselect (fallback to heap select after depth limit)")

    print("\nQ: What if array is nearly sorted?")
    print("A: Standard Quick Select degrades to O(n²).")
    print("   Use randomized version or heap approach.")

    print("\nQ: Can you do it without modifying the input?")
    print("A: Yes, but space becomes O(n) - need to copy array.")
    print("   Or use heap approach (doesn't modify input).")

    print("\n" + "=" * 60)
    print("Approach Comparison:")
    print("=" * 60)
    print("| Approach       | Time (avg) | Time (worst) | Space | Stable | Modifies Input |")
    print("|----------------|------------|--------------|-------|--------|----------------|")
    print("| Quick Select   | O(n)       | O(n²)        | O(1)  | No     | Yes            |")
    print("| Randomized QS  | O(n)       | O(n) exp     | O(1)  | No     | Yes            |")
    print("| Min Heap       | O(n log k) | O(n log k)   | O(k)  | No     | No             |")
    print("| Max Heap       | O(n+k log n)| O(n+k log n)| O(n)  | No     | No             |")
    print("| Sorting        | O(n log n) | O(n log n)   | O(1)* | Yes*   | Yes*           |")
    print("\n* Depends on sort algorithm used")

    print("\n" + "=" * 60)
    print("When to Use Each Approach:")
    print("=" * 60)
    print("✓ Quick Select (standard):")
    print("  - General case, average O(n) is good enough")
    print("  - Can modify input array")
    print("  - Don't mind worst case O(n²) risk")

    print("\n✓ Quick Select (randomized):")
    print("  - Need guaranteed O(n) expected time")
    print("  - Input might be adversarial")
    print("  - Production code (avoid worst case)")

    print("\n✓ Min Heap:")
    print("  - k is very small (k << n)")
    print("  - Can't modify input")
    print("  - Need stable/deterministic performance")

    print("\n✓ Max Heap:")
    print("  - Need all top k elements")
    print("  - k is close to n")

    print("\n✓ Sorting:")
    print("  - Simplicity matters more than performance")
    print("  - n is small")
    print("  - Need sorted order anyway")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 973: K Closest Points to Origin (Quick Select on distance)")
    print("• LC 347: Top K Frequent Elements (Quick Select on frequency)")
    print("• LC 703: Kth Largest Element in a Stream (Min heap)")
    print("• LC 692: Top K Frequent Words (Heap + trie)")
    print("• LC 295: Find Median from Data Stream (Two heaps)")
    print("• LC 324: Wiggle Sort II (Quick Select + partition)")
