"""
LC 146 - LRU Cache
Difficulty: Medium
Topics: Hash Map, Doubly Linked List, Design
LeetCode 75: Yes (Essential design pattern)

Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

Implement the LRUCache class:
- LRUCache(int capacity): Initialize the LRU cache with positive size capacity
- int get(int key): Return the value of the key if the key exists, otherwise return -1
- void put(int key, int value): Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.

The functions get and put must each run in O(1) average time complexity.

Example 1:
Input:
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
Output:
[null, null, null, 1, null, -1, null, -1, 3, 4]

Explanation:
LRUCache lRUCache = new LRUCache(2);
lRUCache.put(1, 1); // cache is {1=1}
lRUCache.put(2, 2); // cache is {1=1, 2=2}
lRUCache.get(1);    // return 1
lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
lRUCache.get(2);    // returns -1 (not found)
lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
lRUCache.get(1);    // return -1 (not found)
lRUCache.get(3);    // return 3
lRUCache.get(4);    // return 4

Constraints:
- 1 <= capacity <= 3000
- 0 <= key <= 10^4
- 0 <= value <= 10^5
- At most 2 * 10^5 calls will be made to get and put

Interview Context:
- One of the most frequently asked design problems
- Tests understanding of both hash maps and doubly linked lists
- Perfect example of when to use doubly linked list over singly linked list
- Common in Google, Facebook, Amazon, Microsoft interviews
- Often followed with: "Can you do it in O(1)?" or "What if we need LFU instead?"
"""


class Node:
    """Node for doubly linked list in LRU cache."""
    def __init__(self, key=0, val=0):
        self.key = key  # Store key for eviction (need to remove from hash map)
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache using Hash Map + Doubly Linked List.

    Time: O(1) for both get and put
    Space: O(capacity) for hash map and linked list

    Data Structure Design:
    1. Hash Map: key → node (O(1) lookup)
    2. Doubly Linked List: maintains access order
       - Most recently used at head
       - Least recently used at tail

    Why Doubly Linked List?
    - Need O(1) removal of arbitrary node (when moving to head)
    - Singly linked list requires O(n) to find previous node
    - Doubly linked list allows O(1) removal with node reference

    Key Operations:
    - get(key): Lookup in map, move to head, return value
    - put(key, val): Add/update at head, evict from tail if over capacity
    """

    def __init__(self, capacity: int):
        """
        Initialize LRU cache with capacity.

        Use dummy head and tail to avoid null checks:
        - dummy_head.next is most recently used
        - dummy_tail.prev is least recently used
        """
        self.capacity = capacity
        self.cache = {}  # key → node

        # Dummy head and tail (sentinels)
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        """
        Get value and mark as recently used.

        Time: O(1)
        - Hash map lookup: O(1)
        - Move to head: O(1) with doubly linked list

        Args:
            key: key to get

        Returns:
            value if found, -1 otherwise
        """
        if key not in self.cache:
            return -1

        # Get node from cache
        node = self.cache[key]

        # Move to head (mark as recently used)
        self._move_to_head(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        """
        Add or update key-value pair.

        Time: O(1)
        - Hash map operations: O(1)
        - Add to head: O(1)
        - Remove from tail: O(1)

        Args:
            key: key to add/update
            value: value to store
        """
        if key in self.cache:
            # Update existing key
            node = self.cache[key]
            node.val = value
            self._move_to_head(node)
        else:
            # Add new key
            node = Node(key, value)
            self.cache[key] = node
            self._add_to_head(node)

            # Check capacity
            if len(self.cache) > self.capacity:
                # Remove LRU (tail)
                lru = self._remove_tail()
                del self.cache[lru.key]

    def _add_to_head(self, node: Node) -> None:
        """
        Add node right after dummy head.

        Before: head <-> old_first <-> ...
        After:  head <-> node <-> old_first <-> ...

        Time: O(1) - only pointer updates
        """
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _remove_node(self, node: Node) -> None:
        """
        Remove node from list.

        KEY: O(1) because we have node reference + doubly linked list

        Time: O(1) - direct pointer updates
        """
        node.prev.next = node.next
        node.next.prev = node.prev

    def _move_to_head(self, node: Node) -> None:
        """
        Move existing node to head (mark as recently used).

        Time: O(1) - remove O(1) + add O(1)
        """
        self._remove_node(node)
        self._add_to_head(node)

    def _remove_tail(self) -> Node:
        """
        Remove and return LRU node (right before dummy tail).

        Before: ... <-> old_last <-> tail
        After:  ... <-> tail

        Returns: removed node (for key deletion from map)

        Time: O(1) - direct access with dummy tail
        """
        lru = self.tail.prev
        self._remove_node(lru)
        return lru


def test_lru_cache_verbose():
    """Verbose version with detailed step-by-step logging."""

    def print_cache_state(cache, operation=""):
        """Helper to print cache state."""
        print(f"\n{operation}")
        print("=" * 60)

        # Print hash map
        print("Hash Map:", {k: v.val for k, v in cache.cache.items()})

        # Print list order (head to tail = MRU to LRU)
        order = []
        current = cache.head.next
        while current != cache.tail:
            order.append(f"{current.key}={current.val}")
            current = current.next
        print(f"List Order (MRU → LRU): [{' → '.join(order)}]")
        print("=" * 60)

    print("=" * 60)
    print("LRU Cache - Detailed Walkthrough")
    print("=" * 60)

    # Initialize cache with capacity 2
    cache = LRUCache(2)
    print_cache_state(cache, "Initial state (capacity=2)")

    # Put 1=1
    cache.put(1, 1)
    print_cache_state(cache, "After put(1, 1)")

    # Put 2=2
    cache.put(2, 2)
    print_cache_state(cache, "After put(2, 2)")

    # Get 1 (mark as recently used)
    result = cache.get(1)
    print_cache_state(cache, f"After get(1) → returns {result}")

    # Put 3=3 (should evict key 2, the LRU)
    cache.put(3, 3)
    print_cache_state(cache, "After put(3, 3) [EVICTS key 2]")

    # Get 2 (should return -1, was evicted)
    result = cache.get(2)
    print(f"\nget(2) → {result} (not found, was evicted)")

    # Put 4=4 (should evict key 1, the LRU)
    cache.put(4, 4)
    print_cache_state(cache, "After put(4, 4) [EVICTS key 1]")

    # Get 1 (should return -1, was evicted)
    result = cache.get(1)
    print(f"\nget(1) → {result} (not found, was evicted)")

    # Get 3 (should return 3)
    result = cache.get(3)
    print_cache_state(cache, f"After get(3) → returns {result}")

    # Get 4 (should return 4)
    result = cache.get(4)
    print_cache_state(cache, f"After get(4) → returns {result}")


# Test cases
if __name__ == "__main__":
    print("Testing LRU Cache:")
    print("=" * 60)

    # Test 1: Example from problem
    cache1 = LRUCache(2)
    cache1.put(1, 1)
    cache1.put(2, 2)
    assert cache1.get(1) == 1
    cache1.put(3, 3)  # Evicts key 2
    assert cache1.get(2) == -1
    cache1.put(4, 4)  # Evicts key 1
    assert cache1.get(1) == -1
    assert cache1.get(3) == 3
    assert cache1.get(4) == 4
    print("✓ Test 1: Example case → correct eviction")

    # Test 2: Update existing key
    cache2 = LRUCache(2)
    cache2.put(1, 1)
    cache2.put(2, 2)
    cache2.put(1, 10)  # Update key 1
    assert cache2.get(1) == 10
    cache2.put(3, 3)  # Should evict key 2 (not 1, since 1 was just updated)
    assert cache2.get(2) == -1
    assert cache2.get(1) == 10
    print("✓ Test 2: Update existing key → value updated, LRU maintained")

    # Test 3: Single capacity
    cache3 = LRUCache(1)
    cache3.put(2, 1)
    assert cache3.get(2) == 1
    cache3.put(3, 2)  # Evicts key 2
    assert cache3.get(2) == -1
    assert cache3.get(3) == 2
    print("✓ Test 3: Capacity 1 → immediate eviction")

    # Test 4: Get non-existent key
    cache4 = LRUCache(2)
    assert cache4.get(1) == -1
    cache4.put(1, 1)
    assert cache4.get(2) == -1
    print("✓ Test 4: Get non-existent key → returns -1")

    # Test 5: Multiple updates
    cache5 = LRUCache(2)
    cache5.put(1, 1)
    cache5.put(1, 2)
    cache5.put(1, 3)
    assert cache5.get(1) == 3
    cache5.put(2, 2)
    cache5.put(3, 3)  # Evicts key 1 (LRU)
    assert cache5.get(1) == -1
    print("✓ Test 5: Multiple updates → last value retained")

    # Test 6: Get updates LRU order
    cache6 = LRUCache(2)
    cache6.put(1, 1)
    cache6.put(2, 2)
    cache6.get(1)  # Make 1 recently used
    cache6.put(3, 3)  # Should evict 2 (not 1)
    assert cache6.get(1) == 1
    assert cache6.get(2) == -1
    print("✓ Test 6: Get updates LRU → correct eviction order")

    # Test 7: Larger capacity
    cache7 = LRUCache(3)
    cache7.put(1, 1)
    cache7.put(2, 2)
    cache7.put(3, 3)
    cache7.put(4, 4)  # Evicts key 1
    assert cache7.get(1) == -1
    assert cache7.get(2) == 2
    assert cache7.get(3) == 3
    assert cache7.get(4) == 4
    print("✓ Test 7: Capacity 3 → correct eviction")

    # Test 8: Complex access pattern
    cache8 = LRUCache(2)
    cache8.put(2, 1)
    cache8.put(1, 1)
    cache8.put(2, 3)  # Update 2
    cache8.put(4, 1)  # Evicts key 1 (LRU)
    assert cache8.get(1) == -1
    assert cache8.get(2) == 3
    print("✓ Test 8: Complex pattern → correct state")

    # Test 9: All same key
    cache9 = LRUCache(1)
    cache9.put(1, 1)
    cache9.put(1, 2)
    cache9.put(1, 3)
    assert cache9.get(1) == 3
    print("✓ Test 9: All same key → last value retained")

    # Test 10: Interleaved gets and puts
    cache10 = LRUCache(2)
    cache10.put(1, 1)
    assert cache10.get(1) == 1
    cache10.put(2, 2)
    assert cache10.get(1) == 1
    assert cache10.get(2) == 2
    cache10.put(3, 3)  # Evicts key 1 (LRU)
    assert cache10.get(1) == -1
    print("✓ Test 10: Interleaved operations → correct state")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    test_lru_cache_verbose()

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  get(key):  O(1)")
    print("    - Hash map lookup: O(1)")
    print("    - Move to head: O(1) with doubly linked list")
    print("  put(key, val): O(1)")
    print("    - Hash map add/update: O(1)")
    print("    - Add to head: O(1)")
    print("    - Remove from tail: O(1)")
    print("\nSpace Complexity: O(capacity)")
    print("  - Hash map: O(capacity) entries")
    print("  - Doubly linked list: O(capacity) nodes")
    print("  - Total: O(capacity)")

    print("\n" + "=" * 60)
    print("Key Design Decisions:")
    print("=" * 60)
    print("1. Why Hash Map?")
    print("   - Need O(1) key lookup")
    print("   - Map key → node reference (not just value)")
    print("   - Enables O(1) access to any node for moving to head")
    print("\n2. Why Doubly Linked List?")
    print("   - Need O(1) removal of arbitrary node")
    print("   - Singly linked requires O(n) to find previous node")
    print("   - Doubly linked has prev pointer → O(1) removal")
    print("\n3. Why Dummy Head and Tail?")
    print("   - Eliminates null checks for head/tail operations")
    print("   - Simplifies add/remove code")
    print("   - Common production pattern")
    print("\n4. Why Store Key in Node?")
    print("   - When evicting LRU, need to remove from hash map")
    print("   - Node has key → can delete cache[key] during eviction")
    print("   - Without key, would need reverse lookup (inefficient)")

    print("\n" + "=" * 60)
    print("Algorithm Walkthrough:")
    print("=" * 60)
    print("get(key):")
    print("  1. Check if key in hash map → O(1)")
    print("  2. If not found, return -1")
    print("  3. Get node from map → O(1)")
    print("  4. Move node to head (mark as recently used) → O(1)")
    print("     a. Remove from current position → O(1)")
    print("     b. Add after dummy head → O(1)")
    print("  5. Return node.val")
    print("\nput(key, val):")
    print("  1. Check if key exists → O(1)")
    print("  2. If exists (update case):")
    print("     a. Update node.val")
    print("     b. Move to head → O(1)")
    print("  3. If not exists (add case):")
    print("     a. Create new node")
    print("     b. Add to hash map → O(1)")
    print("     c. Add to head of list → O(1)")
    print("     d. If over capacity:")
    print("        - Remove LRU (tail.prev) → O(1)")
    print("        - Delete from hash map → O(1)")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Using singly linked list → O(n) for move to head")
    print("✓ Use doubly linked list → O(1) removal")
    print("\n❌ Not storing key in node → can't delete from map during eviction")
    print("✓ Store both key and val in node")
    print("\n❌ Complex null checks without dummy nodes → buggy edge cases")
    print("✓ Use dummy head and tail")
    print("\n❌ Forgetting to move node to head on get → wrong LRU order")
    print("✓ Always move to head on both get and put")
    print("\n❌ Not removing from map during eviction → memory leak")
    print("✓ del cache[lru.key] when evicting")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Clarify requirements first:")
    print("  - What should get return if key doesn't exist?")
    print("  - Does put update value if key exists?")
    print("  - What happens when capacity is reached?")
    print("• Explain why O(1) is needed:")
    print("  - Cache should be as fast as direct memory access")
    print("  - That's the whole point of a cache!")
    print("• Walk through data structure choice:")
    print("  - Why not just hash map? (No eviction order)")
    print("  - Why not just linked list? (O(n) lookup)")
    print("  - Why not array? (O(n) removal)")
    print("  - Combination gives O(1) for everything!")
    print("• Mention dummy nodes as production best practice")
    print("• Test edge cases: capacity 1, update existing, eviction")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: How would you implement LFU (Least Frequently Used) cache?")
    print("A: Need additional frequency tracking:")
    print("   - Hash map: key → (value, freq)")
    print("   - Hash map: freq → doubly linked list of keys")
    print("   - Track min frequency for O(1) eviction")
    print("   - More complex but still O(1)")
    print("\nQ: What if get/put had different priorities?")
    print("A: Could optimize for read-heavy or write-heavy:")
    print("   - Read-heavy: Same approach (get is O(1))")
    print("   - Write-heavy: Could use simpler structures")
    print("\nQ: How would you make this thread-safe?")
    print("A: Add locks:")
    print("   - Lock entire cache for each operation (simple but coarse)")
    print("   - Or use concurrent hash map + fine-grained locking")
    print("\nQ: What about TTL (time-to-live) expiration?")
    print("A: Add timestamp to nodes:")
    print("   - Check expiration on get")
    print("   - Background thread to clean expired entries")
    print("   - Or lazy deletion on access")
    print("\nQ: Can you do it without dummy nodes?")
    print("A: Yes, but need null checks everywhere:")
    print("   - More error-prone")
    print("   - Dummy nodes are production best practice")

    print("\n" + "=" * 60)
    print("Real-World Applications:")
    print("=" * 60)
    print("• Web browser cache (pages, images, scripts)")
    print("• Database query result cache")
    print("• CDN edge server cache")
    print("• Operating system page replacement (similar algorithm)")
    print("• DNS resolver cache")
    print("• API rate limiting (track recent requests)")
    print("• Session management in web servers")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 460: LFU Cache (harder variant)")
    print("• LC 1396: Design Underground System (time-based cache)")
    print("• LC 380: Insert Delete GetRandom O(1) (similar O(1) design)")
    print("• LC 432: All O(1) Data Structure (multiple O(1) operations)")
    print("• LC 1472: Design Browser History (doubly linked list navigation)")

    print("\n" + "=" * 60)
    print("Why This Problem is So Important:")
    print("=" * 60)
    print("✓ Tests multiple concepts:")
    print("  - Hash map usage")
    print("  - Doubly linked list")
    print("  - System design thinking")
    print("  - Time/space complexity trade-offs")
    print("✓ Real-world application (actual caches work like this!)")
    print("✓ Shows when to combine data structures")
    print("✓ Demonstrates O(1) operations importance")
    print("✓ Common in top tech company interviews")
    print("✓ Foundation for more complex caching strategies")

    print("\n" + "=" * 60)
    print("Comparison: Different Cache Eviction Policies")
    print("=" * 60)
    print("| Policy | Evicts | Best For | Complexity |")
    print("|--------|--------|----------|------------|")
    print("| LRU    | Least recently used | General purpose | O(1) |")
    print("| LFU    | Least frequently used | Repeated access | O(1) |")
    print("| FIFO   | First in first out | Simple cache | O(1) |")
    print("| Random | Random entry | Simple & fast | O(1) |")
    print("| MRU    | Most recently used | Sequential scan | O(1) |")
    print("\nVerdict: LRU is most common general-purpose cache policy!")

    print("\n✅ All tests passed!")
