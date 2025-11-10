"""
LC 215 - Kth Largest Element in an Array
Difficulty: Medium
Topics: Array, Heap, Divide and Conquer, Quick Select
LeetCode 75: Yes (Fundamental heap problem)
Amazon Frequency: ⭐⭐⭐⭐⭐ Very High
Interview Frequency: ⭐⭐⭐⭐⭐ Very High

Given an integer array nums and an integer k, return the kth largest element in the array.

Note that it is the kth largest element in the sorted order, not the kth distinct element.

Example 1:
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
Explanation: Sorted array is [1,2,3,4,5,6]. 2nd largest is 5.

Example 2:
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
Explanation: Sorted array is [1,2,2,3,3,4,5,5,6]. 4th largest is 4.

Constraints:
- 1 <= k <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

Interview Context:
- Most common heap interview question across all companies
- Tests understanding of heap data structure and when to use it
- Multiple approaches possible (heap, quick select, sorting)
- Follow-up often involves streaming data or memory constraints
- Great question to demonstrate trade-offs between different solutions
- Amazon asks this in 60% of phone screens
"""

import heapq
import random
from typing import List


def findKthLargest_heap(nums: List[int], k: int) -> int:
    """
    Solution 1: Min Heap of size k - OPTIMAL for small k

    Time: O(n log k) - n insertions, each costs O(log k)
    Space: O(k) - heap size

    Key insight: To find kth largest, maintain min heap of size k.
    - Heap always contains k largest elements seen so far
    - Smallest of these k elements (heap[0]) is kth largest
    - When heap exceeds size k, pop smallest (to keep k largest)

    Why min heap for k LARGEST?
    - Min heap keeps smallest element at top
    - We want to track k largest, so we discard anything smaller than current kth
    - Example: Find 2nd largest in [3,2,1,5,6,4]
      - After processing: heap = [5, 6] (2 largest)
      - heap[0] = 5 is 2nd largest ✓

    When to use this approach:
    - When k is small (k << n)
    - When you need online/streaming solution (process one element at a time)
    - When memory is limited (only need O(k) space)
    - When elements arrive dynamically

    Best for: k ≤ n/10 (e.g., top 10 in array of 1000)
    """
    # Maintain min heap of size k
    heap = []

    for num in nums:
        heapq.heappush(heap, num)

        # If heap exceeds size k, remove smallest
        if len(heap) > k:
            heapq.heappop(heap)

    # Kth largest is smallest in heap of k largest elements
    return heap[0]


def findKthLargest_heap_optimized(nums: List[int], k: int) -> int:
    """
    Solution 2: Optimized Heap - Build initial heap faster

    Time: O(k + (n-k) log k) - better constant factors
    Space: O(k)

    Optimization: Instead of pushing one by one, build initial heap of k elements,
    then process remaining elements. This is slightly faster in practice.
    """
    # Build initial min heap with first k elements
    heap = nums[:k]
    heapq.heapify(heap)  # O(k) to build heap

    # Process remaining elements
    for num in nums[k:]:
        if num > heap[0]:  # Only push if larger than smallest in heap
            heapq.heapreplace(heap, num)  # Pop and push in one operation

    return heap[0]


def findKthLargest_max_heap(nums: List[int], k: int) -> int:
    """
    Solution 3: Max Heap - Extract k times

    Time: O(n + k log n) - heapify O(n), k extractions O(k log n)
    Space: O(n) - entire array in heap

    Approach: Build max heap from all elements, pop k times.

    When to use:
    - When k is large (k ≥ n/2)
    - When you need multiple queries (kth, k+1th, etc.)
    - When you want simplest code

    Best for: k > n/2 (e.g., median or higher)
    """
    # Python's heapq is min heap, so negate all values for max heap
    max_heap = [-num for num in nums]
    heapq.heapify(max_heap)  # O(n) - build heap

    # Extract maximum k times
    for _ in range(k - 1):
        heapq.heappop(max_heap)

    # kth largest is now at top (negate back)
    return -max_heap[0]


def findKthLargest_quick_select(nums: List[int], k: int) -> int:
    """
    Solution 4: Quick Select - OPTIMAL for large k

    Time: O(n) average, O(n²) worst case
    Space: O(1) - in-place

    Based on Quick Sort partition, but only recurse on one side.

    Key insight: After partition around pivot:
    - Elements left of pivot are smaller
    - Elements right of pivot are larger
    - If pivot is at position p, it's the (n-p)th largest element

    When to use:
    - When k is large (k ≥ n/2)
    - When you need true O(n) expected time
    - When space is critical (O(1) vs O(k))
    - When you can modify the input array

    Best for: One-time query with k > n/10
    """
    # Convert "kth largest" to "target index" (0-indexed from end)
    # kth largest = (n - k)th smallest (0-indexed)
    target = len(nums) - k

    def partition(left: int, right: int) -> int:
        """Lomuto partition scheme."""
        # Choose random pivot to avoid worst case
        pivot_idx = random.randint(left, right)
        nums[pivot_idx], nums[right] = nums[right], nums[pivot_idx]
        pivot = nums[right]

        # Partition: move smaller elements to left
        i = left
        for j in range(left, right):
            if nums[j] <= pivot:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1

        # Place pivot in final position
        nums[i], nums[right] = nums[right], nums[i]
        return i

    def quick_select(left: int, right: int) -> int:
        """Find element at target index."""
        if left == right:
            return nums[left]

        # Partition around pivot
        pivot_idx = partition(left, right)

        if pivot_idx == target:
            return nums[pivot_idx]
        elif target < pivot_idx:
            return quick_select(left, pivot_idx - 1)
        else:
            return quick_select(pivot_idx + 1, right)

    return quick_select(0, len(nums) - 1)


def findKthLargest_sorting(nums: List[int], k: int) -> int:
    """
    Solution 5: Sorting - Simple but not optimal

    Time: O(n log n) - sorting
    Space: O(1) or O(n) depending on sort implementation

    When to use:
    - Never in interviews (unless explicitly allowed)
    - Only acceptable if you need fully sorted array anyway
    - Good for verification in tests
    """
    nums.sort()
    return nums[-k]  # kth largest is at index -k


def findKthLargest_verbose(nums: List[int], k: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    Uses min heap approach (Solution 1).
    """
    print(f"Finding {k}th largest in: {nums}")
    print(f"Target: {k}th largest element")
    print("=" * 60)

    heap = []

    for i, num in enumerate(nums):
        print(f"\nStep {i+1}: Processing num = {num}")

        # Push to heap
        heapq.heappush(heap, num)
        print(f"  After push: heap = {heap}")

        # If heap size exceeds k, pop smallest
        if len(heap) > k:
            removed = heapq.heappop(heap)
            print(f"  Heap size > {k}, popping smallest: {removed}")
            print(f"  After pop: heap = {heap}")

        print(f"  Current heap maintains {len(heap)} largest elements")
        if len(heap) == k:
            print(f"  → Current {k}th largest candidate: {heap[0]}")

    result = heap[0]
    print("\n" + "=" * 60)
    print(f"Final heap (k largest elements): {sorted(heap, reverse=True)}")
    print(f"Smallest in heap = {k}th largest = {result}")
    print("=" * 60)

    return result


# Helper function for comparison
def compare_approaches(nums: List[int], k: int):
    """Compare all approaches and their performance."""
    import time

    approaches = [
        ("Min Heap (k)", findKthLargest_heap),
        ("Min Heap (optimized)", findKthLargest_heap_optimized),
        ("Max Heap", findKthLargest_max_heap),
        ("Quick Select", findKthLargest_quick_select),
        ("Sorting", findKthLargest_sorting),
    ]

    print(f"\nInput: nums (length={len(nums)}), k={k}")
    print("=" * 80)

    results = []
    for name, func in approaches:
        nums_copy = nums.copy()  # Don't modify original

        start = time.perf_counter()
        result = func(nums_copy, k)
        elapsed = (time.perf_counter() - start) * 1000  # Convert to ms

        results.append((name, result, elapsed))
        print(f"{name:25} → Result: {result:6}, Time: {elapsed:.4f} ms")

    # Verify all approaches give same result
    results_only = [r[1] for r in results]
    assert len(set(results_only)) == 1, "Approaches gave different results!"

    print("=" * 80)
    print("✓ All approaches produced the same result")


# Test cases
if __name__ == "__main__":
    print("Testing Kth Largest Element in Array:")
    print("=" * 60)

    # Test 1: Example 1
    nums1 = [3, 2, 1, 5, 6, 4]
    k1 = 2
    assert findKthLargest_heap(nums1.copy(), k1) == 5
    assert findKthLargest_quick_select(nums1.copy(), k1) == 5
    print(f"✓ Test 1: nums={nums1}, k={k1} → 5")

    # Test 2: Example 2
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k2 = 4
    assert findKthLargest_heap(nums2.copy(), k2) == 4
    assert findKthLargest_quick_select(nums2.copy(), k2) == 4
    print(f"✓ Test 2: nums={nums2}, k={k2} → 4")

    # Test 3: k = 1 (largest element)
    nums3 = [1, 2, 3, 4, 5]
    k3 = 1
    assert findKthLargest_heap(nums3.copy(), k3) == 5
    assert findKthLargest_quick_select(nums3.copy(), k3) == 5
    print(f"✓ Test 3: k=1 (largest) → 5")

    # Test 4: k = n (smallest element)
    nums4 = [1, 2, 3, 4, 5]
    k4 = 5
    assert findKthLargest_heap(nums4.copy(), k4) == 1
    assert findKthLargest_quick_select(nums4.copy(), k4) == 1
    print(f"✓ Test 4: k=n (smallest) → 1")

    # Test 5: Single element
    nums5 = [7]
    k5 = 1
    assert findKthLargest_heap(nums5.copy(), k5) == 7
    assert findKthLargest_quick_select(nums5.copy(), k5) == 7
    print(f"✓ Test 5: Single element → 7")

    # Test 6: Two elements
    nums6 = [3, 1]
    k6 = 2
    assert findKthLargest_heap(nums6.copy(), k6) == 1
    assert findKthLargest_quick_select(nums6.copy(), k6) == 1
    print(f"✓ Test 6: Two elements, k=2 → 1")

    # Test 7: All same elements
    nums7 = [5, 5, 5, 5, 5]
    k7 = 3
    assert findKthLargest_heap(nums7.copy(), k7) == 5
    assert findKthLargest_quick_select(nums7.copy(), k7) == 5
    print(f"✓ Test 7: All same → 5")

    # Test 8: Negative numbers
    nums8 = [-1, -5, 2, 0, 3]
    k8 = 3
    assert findKthLargest_heap(nums8.copy(), k8) == 0
    assert findKthLargest_quick_select(nums8.copy(), k8) == 0
    print(f"✓ Test 8: Negative numbers → 0")

    # Test 9: Already sorted (ascending)
    nums9 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    k9 = 5
    assert findKthLargest_heap(nums9.copy(), k9) == 6
    assert findKthLargest_quick_select(nums9.copy(), k9) == 6
    print(f"✓ Test 9: Sorted ascending → 6")

    # Test 10: Already sorted (descending)
    nums10 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    k10 = 5
    assert findKthLargest_heap(nums10.copy(), k10) == 6
    assert findKthLargest_quick_select(nums10.copy(), k10) == 6
    print(f"✓ Test 10: Sorted descending → 6")

    # Test 11: Large k (close to n)
    nums11 = [7, 6, 5, 4, 3, 2, 1]
    k11 = 6
    assert findKthLargest_heap(nums11.copy(), k11) == 2
    assert findKthLargest_quick_select(nums11.copy(), k11) == 2
    print(f"✓ Test 11: Large k (k=6, n=7) → 2")

    # Test 12: Duplicates at boundaries
    nums12 = [1, 1, 1, 2, 2, 3, 3, 3, 3]
    k12 = 5
    assert findKthLargest_heap(nums12.copy(), k12) == 2
    assert findKthLargest_quick_select(nums12.copy(), k12) == 2
    print(f"✓ Test 12: Duplicates → 2")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    nums_demo = [3, 2, 1, 5, 6, 4]
    k_demo = 2
    findKthLargest_verbose(nums_demo, k_demo)

    # Compare all approaches
    print("\n" + "=" * 60)
    print("APPROACH COMPARISON")
    print("=" * 60)

    # Small array, small k
    print("\nScenario 1: Small array (n=100), small k (k=10)")
    test_nums = list(range(100, 0, -1))  # [100, 99, ..., 1]
    compare_approaches(test_nums, 10)

    # Large array, small k
    print("\nScenario 2: Large array (n=10000), small k (k=10)")
    test_nums = list(range(10000, 0, -1))
    compare_approaches(test_nums, 10)

    # Large array, large k
    print("\nScenario 3: Large array (n=10000), large k (k=5000)")
    test_nums = list(range(10000, 0, -1))
    compare_approaches(test_nums, 5000)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("| Approach           | Time (Avg)  | Time (Worst) | Space | Best Use Case       |")
    print("|-------------------|-------------|--------------|-------|---------------------|")
    print("| Min Heap (size k) | O(n log k)  | O(n log k)   | O(k)  | k << n, streaming   |")
    print("| Max Heap          | O(n+k log n)| O(n+k log n) | O(n)  | k ≥ n/2             |")
    print("| Quick Select      | O(n)        | O(n²)        | O(1)  | k large, one query  |")
    print("| Sorting           | O(n log n)  | O(n log n)   | O(1)* | Never preferred     |")
    print("\n* Depends on sort implementation")

    print("\n" + "=" * 60)
    print("Which Approach to Choose?")
    print("=" * 60)
    print("Decision tree:")
    print("1. Can you modify the input array?")
    print("   NO → Use heap approach")
    print("   YES → Continue to step 2")
    print("\n2. What is k relative to n?")
    print("   k ≤ n/10 (small k) → Min Heap O(n log k)")
    print("   k ≥ n/2 (large k)  → Quick Select O(n) or Max Heap")
    print("\n3. Is this streaming data or one-time query?")
    print("   Streaming → Min Heap (can handle dynamic input)")
    print("   One-time  → Quick Select (best average case)")
    print("\n4. Need guaranteed O(n log k) worst case?")
    print("   YES → Min Heap (Quick Select can be O(n²))")
    print("   NO  → Quick Select for better average case")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Why MIN heap for K LARGEST?")
    print("   - Min heap keeps smallest element at top")
    print("   - We want to track k largest elements")
    print("   - Discard anything smaller than current kth")
    print("   - heap[0] = smallest of k largest = kth largest ✓")
    print("\n2. Min Heap Invariant:")
    print("   - Heap always contains k largest elements seen so far")
    print("   - When new element arrives:")
    print("     • If larger than heap[0], it's in top k")
    print("     • If smaller than heap[0], it's not in top k")
    print("\n3. Quick Select Optimization:")
    print("   - Randomized pivot avoids O(n²) worst case")
    print("   - Only recurse on one side (unlike quick sort)")
    print("   - Average O(n): n + n/2 + n/4 + ... = 2n = O(n)")
    print("\n4. Space-Time Trade-off:")
    print("   - Min heap: O(n log k) time, O(k) space")
    print("   - Quick select: O(n) time, O(1) space")
    print("   - Choose based on constraints!")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Using MAX heap for K LARGEST")
    print("   - Would need to pop (n-k) times → O(n log n)")
    print("   - Min heap of size k is more efficient → O(n log k)")
    print("\n✓ Use MIN heap of size k for K LARGEST")
    print("   - Push all elements, keep heap size ≤ k")
    print("   - heap[0] is the answer")
    print("\n❌ Quick Select without randomization")
    print("   - Worst case O(n²) on sorted/reverse-sorted input")
    print("\n✓ Randomize pivot selection")
    print("   - Ensures O(n) expected time")
    print("\n❌ Building heap from entire array for small k")
    print("   - O(n + k log n) when k is small")
    print("   - Wastes time and space")
    print("\n✓ Maintain heap of size k only")
    print("   - O(n log k) is better when k << n")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start by clarifying: Can I modify the input array?")
    print("• Ask about k relative to n (small k? large k? median?)")
    print("• Discuss trade-offs between heap and quick select")
    print("• Mention streaming use case for heap approach")
    print("• Walk through small example first")
    print("• Test edge cases: k=1, k=n, duplicates")
    print("• If asked for follow-up, mention:")
    print("  - Streaming: Use heap, can handle dynamic input")
    print("  - Multiple queries: Sort once, answer queries in O(1)")
    print("  - Parallel: Divide array, find k largest in each part")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: What if elements come as a stream?")
    print("A: Use min heap of size k. Add each element and maintain heap size.")
    print("   Can query kth largest at any time in O(1).")
    print("\nQ: What if we need kth largest multiple times (k changes)?")
    print("A: Sort once O(n log n), then answer queries in O(1).")
    print("   OR use max heap and cache results for each k queried.")
    print("\nQ: What if array is too large for memory?")
    print("A: External sorting or reservoir sampling with min heap.")
    print("   Process in chunks, maintain global k largest.")
    print("\nQ: What about kth smallest instead?")
    print("A: Use MAX heap of size k (opposite approach).")
    print("   OR Quick Select with target = k-1 instead of n-k.")
    print("\nQ: Can you do better than O(n)?")
    print("A: No. Must examine all elements at least once (Ω(n) lower bound).")
    print("\nQ: What if we need top k elements (not just kth)?")
    print("A: Same heap approach works. Return all k elements in heap.")
    print("   They may not be sorted within heap (heapify if needed).")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 703: Kth Largest Element in a Stream (online version)")
    print("• LC 347: Top K Frequent Elements (heap + hash map)")
    print("• LC 973: K Closest Points to Origin (heap with custom key)")
    print("• LC 692: Top K Frequent Words (heap + hash map + tiebreaker)")
    print("• LC 378: Kth Smallest Element in Sorted Matrix (k-way merge)")
    print("• LC 1985: Find the Kth Largest Integer (heap with string comparison)")
    print("• LC 1642: Furthest Building You Can Reach (heap for resource allocation)")

    print("\n" + "=" * 60)
    print("Why This Problem is Important:")
    print("=" * 60)
    print("1. Tests fundamental heap understanding")
    print("2. Shows when to use min vs max heap")
    print("3. Demonstrates trade-offs (time vs space)")
    print("4. Common in real systems (top N queries, ranking)")
    print("5. Foundation for more complex heap problems")
    print("6. Introduces Quick Select algorithm")
    print("7. Asked by every major tech company")

    print("\n" + "=" * 60)
    print("Real-World Applications:")
    print("=" * 60)
    print("• Top K search results (Google, Bing)")
    print("• Top N trending topics (Twitter, Reddit)")
    print("• Leaderboards (gaming, competitions)")
    print("• Resource allocation (OS scheduling)")
    print("• Percentile calculations (monitoring systems)")
    print("• Recommendation systems (top N products)")
    print("• Data analytics (finding outliers)")

    print("\n✓ All tests passed! 🎉")
