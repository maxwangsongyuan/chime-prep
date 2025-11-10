---

## Core Data Structures

---

## 📋 Data Structure Operations Quick Reference

### Stack Operations

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `stack = []` | Initialize empty stack | O(1) | `[]` |
| **Push** | `stack.append(x)` | Add element to top | O(1) | `[1,2,3]` → append(4) → `[1,2,3,4]` |
| **Pop** | `x = stack.pop()` | Remove and return top element | O(1) | `[1,2,3,4]` → pop() → `[1,2,3]`, returns 4 |
| **Peek/Top** | `x = stack[-1]` | View top without removing | O(1) | `[1,2,3]` → top is 3 |
| **Is Empty** | `len(stack) == 0` | Check if stack is empty | O(1) | `[]` → True |
| **Size** | `len(stack)` | Get number of elements | O(1) | `[1,2,3]` → 3 |

**Key Points:**
- ✅ Use Python `list` for stack (NOT `deque`)
- ✅ LIFO (Last In, First Out)
- ✅ All operations are O(1)

---

### Queue Operations (using `collections.deque`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `queue = deque()` | Initialize empty queue | O(1) | `deque([])` |
| **Enqueue** | `queue.append(x)` | Add to back (right end) | O(1) | `deque([1,2])` → append(3) → `deque([1,2,3])` |
| **Dequeue** | `x = queue.popleft()` | Remove from front (left end) | O(1) | `deque([1,2,3])` → popleft() → `deque([2,3])`, returns 1 |
| **Peek Front** | `x = queue[0]` | View front without removing | O(1) | `deque([1,2,3])` → front is 1 |
| **Peek Back** | `x = queue[-1]` | View back without removing | O(1) | `deque([1,2,3])` → back is 3 |
| **Is Empty** | `len(queue) == 0` | Check if queue is empty | O(1) | `deque([])` → True |
| **Size** | `len(queue)` | Get number of elements | O(1) | `deque([1,2,3])` → 3 |
| **Append Left** | `queue.appendleft(x)` | Add to front (for deque) | O(1) | `deque([2,3])` → appendleft(1) → `deque([1,2,3])` |
| **Pop Right** | `x = queue.pop()` | Remove from back (for deque) | O(1) | `deque([1,2,3])` → pop() → `deque([1,2])`, returns 3 |

**Key Points:**
- ✅ **ALWAYS use `deque`**, NEVER use `list` (list.pop(0) is O(n)!)
- ✅ FIFO (First In, First Out)
- ✅ Can use as double-ended queue (deque)

---

### HashMap Operations (using `dict`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `map = {}` or `map = dict()` | Initialize empty dictionary | O(1) | `{}` |
| **Insert/Update** | `map[key] = value` | Add or update key-value pair | O(1) avg | `{'a': 1}` → `map['b'] = 2` → `{'a': 1, 'b': 2}` |
| **Get** | `value = map[key]` | Get value (KeyError if missing) | O(1) avg | `map['a']` → 1 |
| **Get Safe** | `value = map.get(key, default)` | Get value or default if missing | O(1) avg | `map.get('z', 0)` → 0 |
| **Delete** | `del map[key]` | Remove key-value pair | O(1) avg | `del map['a']` removes 'a' |
| **Pop** | `value = map.pop(key, default)` | Remove and return value | O(1) avg | `map.pop('a', 0)` |
| **Contains** | `key in map` | Check if key exists | O(1) avg | `'a' in map` → True/False |
| **Keys** | `map.keys()` | Get all keys | O(1) | `map.keys()` → dict_keys(['a', 'b']) |
| **Values** | `map.values()` | Get all values | O(1) | `map.values()` → dict_values([1, 2]) |
| **Items** | `map.items()` | Get key-value pairs | O(1) | `map.items()` → dict_items([('a', 1), ('b', 2)]) |
| **Size** | `len(map)` | Get number of key-value pairs | O(1) | `len(map)` → 2 |

**Key Points:**
- ✅ Average O(1) for get/set/delete, worst case O(n)
- ✅ Use `.get(key, default)` to avoid KeyError
- ✅ Ordered since Python 3.7+ (insertion order preserved)

---

### HashSet Operations (using `set`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `s = set()` or `s = {1, 2, 3}` | Initialize set | O(1) | `set()` or `{1, 2, 3}` |
| **Add** | `s.add(x)` | Add element | O(1) avg | `{1, 2}` → add(3) → `{1, 2, 3}` |
| **Remove** | `s.remove(x)` | Remove element (KeyError if missing) | O(1) avg | `{1, 2, 3}` → remove(2) → `{1, 3}` |
| **Discard** | `s.discard(x)` | Remove element (no error if missing) | O(1) avg | `{1, 3}` → discard(5) → `{1, 3}` |
| **Pop** | `x = s.pop()` | Remove and return arbitrary element | O(1) avg | `{1, 2, 3}` → pop() → might return any element |
| **Contains** | `x in s` | Check if element exists | O(1) avg | `2 in {1, 2, 3}` → True |
| **Union** | `s1 \| s2` or `s1.union(s2)` | Combine sets | O(len(s1) + len(s2)) | `{1, 2} \| {2, 3}` → `{1, 2, 3}` |
| **Intersection** | `s1 & s2` or `s1.intersection(s2)` | Common elements | O(min(len(s1), len(s2))) | `{1, 2} & {2, 3}` → `{2}` |
| **Difference** | `s1 - s2` or `s1.difference(s2)` | Elements in s1 but not s2 | O(len(s1)) | `{1, 2, 3} - {2, 3}` → `{1}` |
| **Size** | `len(s)` | Get number of elements | O(1) | `len({1, 2, 3})` → 3 |
| **Clear** | `s.clear()` | Remove all elements | O(n) | `{1, 2, 3}` → clear() → `set()` |

**Key Points:**
- ✅ No duplicates allowed
- ✅ Unordered (iteration order not guaranteed)
- ✅ Use for membership testing and duplicate removal

---

### Counter Operations (from `collections`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `c = Counter(iterable)` | Count occurrences | O(n) | `Counter(['a', 'b', 'a'])` → `{'a': 2, 'b': 1}` |
| **Get Count** | `count = c[key]` | Get count (returns 0 if missing) | O(1) | `c['a']` → 2 |
| **Increment** | `c[key] += 1` | Increase count | O(1) | `c['a'] += 1` → `{'a': 3, 'b': 1}` |
| **Update** | `c.update(iterable)` | Add counts from iterable | O(n) | `c.update(['a', 'c'])` → `{'a': 3, 'b': 1, 'c': 1}` |
| **Most Common** | `c.most_common(n)` | Get n most frequent elements | O(n log k) | `c.most_common(2)` → `[('a', 3), ('b', 1)]` |
| **Elements** | `c.elements()` | Iterate over elements (count times) | O(n) | `list(c.elements())` → `['a', 'a', 'a', 'b', 'c']` |
| **Total** | `sum(c.values())` | Total count of all elements | O(n) | `sum(c.values())` → 5 |
| **Subtract** | `c.subtract(iterable)` | Subtract counts | O(n) | `c.subtract(['a'])` → `{'a': 2, 'b': 1, 'c': 1}` |

**Key Points:**
- ✅ Perfect for frequency counting
- ✅ Returns 0 for missing keys (not KeyError)
- ✅ Subclass of dict with counting features

---

### DefaultDict Operations (from `collections`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create** | `d = defaultdict(type)` | Create with default factory | O(1) | `defaultdict(int)` or `defaultdict(list)` |
| **Access** | `value = d[key]` | Get value (creates default if missing) | O(1) | `d['new']` → 0 (for int) or [] (for list) |
| **Set** | `d[key] = value` | Set value | O(1) | `d['a'] = 5` |
| **Append** | `d[key].append(x)` | Append to list (for defaultdict(list)) | O(1) | `d['group'].append(1)` → `{'group': [1]}` |
| **Increment** | `d[key] += 1` | Increment count (for defaultdict(int)) | O(1) | `d['count'] += 1` → `{'count': 1}` |

**Common Default Factories:**
```python
defaultdict(int)        # Default: 0
defaultdict(list)       # Default: []
defaultdict(set)        # Default: set()
defaultdict(lambda: []) # Custom default
```

**Key Points:**
- ✅ No KeyError - automatically creates default values
- ✅ Perfect for grouping (defaultdict(list)) and counting (defaultdict(int))

---

### Linked List Operations

#### Singly Linked List

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create Node** | `node = ListNode(val)` | Create new node | O(1) | `ListNode(5)` → val=5, next=None |
| **Insert Head** | `new_node.next = head; head = new_node` | Add at beginning | O(1) | Insert 0 before [1,2,3] → [0,1,2,3] |
| **Insert Tail** | `tail.next = new_node; tail = new_node` | Add at end | O(1)* | Append 4 to [1,2,3] → [1,2,3,4] |
| **Delete Node** | `prev.next = node.next` | Remove node | O(1)* | Remove 2 from [1,2,3] → [1,3] |
| **Search** | `while node and node.val != x` | Find node with value | O(n) | Find 2 in [1,2,3] |
| **Traverse** | `while node: node = node.next` | Visit all nodes | O(n) | Print all values |

*Requires pointer to position

#### Doubly Linked List

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create Node** | `node = DLLNode(val)` | Create new node | O(1) | `DLLNode(5)` → val=5, prev=None, next=None |
| **Insert After** | Connect 4 pointers | Add node after current | O(1) | Insert B after A: A ⇄ B ⇄ C |
| **Delete Node** | `prev.next = next; next.prev = prev` | Remove node | O(1) | Remove B from A ⇄ B ⇄ C → A ⇄ C |
| **Move to End** | Remove then append | Move node to end | O(1) | Used in LRU cache |
| **Traverse Forward** | `while node: node = node.next` | Visit nodes forward | O(n) | A → B → C |
| **Traverse Backward** | `while node: node = node.prev` | Visit nodes backward | O(n) | C → B → A |

**Key Points:**
- ✅ Singly: Forward traversal only, less memory
- ✅ Doubly: Bidirectional traversal, O(1) deletion with node reference
- ✅ Use sentinel nodes (dummy head/tail) to simplify edge cases

---

### Graph Representations

#### Adjacency List (Most Common)

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create** | `graph = {}` or `defaultdict(list)` | Initialize graph | O(1) | `{}` |
| **Add Edge** | `graph[u].append(v)` | Add edge u → v | O(1) | `graph[1] = [2, 3]` |
| **Get Neighbors** | `neighbors = graph.get(node, [])` | Get all neighbors of node | O(1) | `graph.get(1, [])` → [2, 3] |
| **Has Edge** | `v in graph.get(u, [])` | Check if edge u → v exists | O(degree) | `2 in graph[1]` → True |
| **Iterate Neighbors** | `for neighbor in graph[node]` | Visit all neighbors | O(degree) | `for n in graph[1]: ...` |
| **Node Count** | `len(graph)` | Get number of nodes | O(1) | `len(graph)` → 3 |
| **Edge Count** | `sum(len(edges) for edges in graph.values())` | Count edges (directed) | O(V) | Total edges |

**Example Graph:**
```python
# Directed graph: 1 → 2, 1 → 3, 2 → 3
graph = {
    1: [2, 3],
    2: [3],
    3: []
}

# Undirected graph: 1 ⟷ 2, 1 ⟷ 3
graph = {
    1: [2, 3],
    2: [1],
    3: [1]
}
```

---

### Grid/Matrix Operations

| Operation | Code | Description | Time | Example |
|-----------|------|-------------|------|---------|
| **Create** | `grid = [[0]*cols for _ in range(rows)]` | Initialize grid | O(rows×cols) | 3×3 grid of zeros |
| **Access Cell** | `value = grid[row][col]` | Get cell value | O(1) | `grid[0][1]` |
| **Update Cell** | `grid[row][col] = value` | Set cell value | O(1) | `grid[0][1] = 5` |
| **Get Dimensions** | `rows, cols = len(grid), len(grid[0])` | Get grid size | O(1) | rows=3, cols=3 |
| **In Bounds Check** | `0 <= r < rows and 0 <= c < cols` | Validate coordinates | O(1) | Check (2,2) is valid |
| **4-Neighbors** | Use directions [(0,1), (1,0), (0,-1), (-1,0)] | Get adjacent cells | O(1) | Right, Down, Left, Up |
| **8-Neighbors** | Use 8 direction vectors | Get all neighbors | O(1) | Includes diagonals |
| **Traverse All** | Nested loops over rows and cols | Visit every cell | O(rows×cols) | Process entire grid |

**Key Points:**
- ✅ Access: grid[row][col] where row=vertical, col=horizontal
- ✅ Always check bounds before accessing
- ✅ 4-directional: up/down/left/right
- ✅ 8-directional: includes diagonals

---

### Heap/Priority Queue Operations (using `heapq`)

| Operation | Python Code | Description | Time | Example |
|-----------|------------|-------------|------|---------|
| **Create Min Heap** | `heap = []` | Initialize empty heap | O(1) | `[]` |
| **Heapify** | `heapq.heapify(list)` | Convert list to heap | O(n) | `heapify([3,1,2])` → [1,2,3] internally |
| **Push** | `heapq.heappush(heap, item)` | Add element | O(log n) | `heappush(heap, 4)` |
| **Pop Min** | `item = heapq.heappop(heap)` | Remove minimum | O(log n) | `heappop(heap)` → returns smallest |
| **Peek Min** | `item = heap[0]` | View minimum without removing | O(1) | `heap[0]` → smallest element |
| **Push and Pop** | `item = heapq.heappushpop(heap, x)` | Push x, then pop minimum | O(log n) | More efficient than separate push/pop |
| **Replace** | `item = heapq.heapreplace(heap, x)` | Pop minimum, then push x | O(log n) | More efficient than separate pop/push |
| **N Largest** | `heapq.nlargest(n, iterable)` | Get n largest elements | O(n log k) | `nlargest(3, [1,5,2,8,3])` → [8,5,3] |
| **N Smallest** | `heapq.nsmallest(n, iterable)` | Get n smallest elements | O(n log k) | `nsmallest(2, [5,2,8])` → [2,5] |

**Max Heap (Negate Values):**
```python
# Python only has min heap, so negate for max heap
max_heap = []
heappush(max_heap, -value)  # Push negative
max_value = -heappop(max_heap)  # Pop and negate
```

**Key Points:**
- ✅ Python only provides min heap (use negation for max heap)
- ✅ Perfect for "top K" problems and priority queues
- ✅ Heap elements can be tuples: (priority, value)

---

### Bit Manipulation Operations

| Operation | Code | Description | Example |
|-----------|------|-------------|---------|
| **Check k-th bit** | `(n >> k) & 1` | Check if bit at position k is 1 | `(5 >> 0) & 1` → 1 (binary: 101) |
| **Set k-th bit** | `n \| (1 << k)` | Set bit at position k to 1 | `4 \| (1 << 1)` → 6 (100 → 110) |
| **Clear k-th bit** | `n & ~(1 << k)` | Set bit at position k to 0 | `6 & ~(1 << 1)` → 4 (110 → 100) |
| **Toggle k-th bit** | `n ^ (1 << k)` | Flip bit at position k | `4 ^ (1 << 2)` → 0 (100 → 000) |
| **XOR** | `a ^ b` | Exclusive OR | `5 ^ 3` → 6 (101 ^ 011 = 110) |
| **AND** | `a & b` | Bitwise AND | `5 & 3` → 1 (101 & 011 = 001) |
| **OR** | `a \| b` | Bitwise OR | `5 \| 3` → 7 (101 \| 011 = 111) |
| **NOT** | `~n` | Bitwise complement | `~5` → -6 (two's complement) |
| **Left shift** | `n << k` | Multiply by 2^k | `3 << 2` → 12 (3 × 4) |
| **Right shift** | `n >> k` | Divide by 2^k | `12 >> 2` → 3 (12 ÷ 4) |
| **Rightmost 1** | `n & -n` | Get rightmost set bit | `12 & -12` → 4 (1100 → 0100) |
| **Clear rightmost 1** | `n & (n - 1)` | Remove rightmost 1 | `12 & 11` → 8 (1100 → 1000) |
| **Is power of 2** | `n > 0 and (n & (n-1)) == 0` | Check if n is power of 2 | `8` → True, `10` → False |
| **Count 1 bits** | `bin(n).count('1')` | Count set bits | `bin(7).count('1')` → 3 |

**XOR Properties:**
```python
a ^ a = 0        # Same values cancel
a ^ 0 = a        # Zero is identity
a ^ b = b ^ a    # Commutative
(a ^ b) ^ c = a ^ (b ^ c)  # Associative
```

---

## 🎯 When to Use Each Data Structure

| Use Case | Best Data Structure | Why |
|----------|-------------------|-----|
| **Frequency counting** | Counter, HashMap | O(1) lookup, automatic counting |
| **Unique elements** | Set | O(1) membership, no duplicates |
| **LIFO order** | Stack (list) | Last in, first out |
| **FIFO order** | Queue (deque) | First in, first out |
| **Shortest path** | Queue (BFS) | Level-by-level exploration |
| **Explore all paths** | Stack (DFS) | Depth-first exploration |
| **Top K elements** | Heap | O(log n) insert/extract |
| **Range queries** | Prefix sum, Segment tree | Fast range calculations |
| **Grouping by key** | defaultdict(list) | Automatic list creation |
| **LRU Cache** | HashMap + Doubly Linked List | O(1) access and eviction |
| **Graph edges** | Adjacency list (dict of lists) | Space efficient, fast neighbor lookup |
| **Bidirectional navigation** | Doubly Linked List | O(1) backward/forward |
| **Missing/duplicate detection** | XOR, Set | O(1) space (XOR) or O(n) (Set) |

---