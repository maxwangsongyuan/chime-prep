# Union-Find (Disjoint Set Union)

**Difficulty**: Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Union-Find?

Union-Find (also called **Disjoint Set Union** or **DSU**) is a data structure that efficiently tracks partitioning of elements into **disjoint (non-overlapping) sets**. It supports two primary operations:

1. **Find**: Determine which set an element belongs to (find its root/representative)
2. **Union**: Merge two sets into one

**Key characteristics**:
- **Near-constant time operations**: O(α(n)) ≈ O(1) amortized with optimizations
- **Space efficient**: O(n) for n elements
- **Simple implementation**: 20-30 lines of code
- **Versatile**: Solves connectivity, grouping, and equivalence problems

## When to Use Union-Find

✅ **Use Union-Find when**:
- Detecting cycles in undirected graphs
- Finding connected components dynamically
- Implementing Kruskal's MST algorithm
- Network connectivity problems (social networks, network cables)
- Checking if path exists between nodes
- Dynamic equivalence relations
- Percolation problems

❌ **Don't use Union-Find when**:
- Need to find path between nodes (use BFS/DFS)
- Working with directed graphs (Union-Find for undirected only)
- Need to delete edges (Union-Find doesn't support disconnection)
- Need to enumerate all elements in a set efficiently
- Graph has very specific structure (trees, DAGs) where simpler solutions exist

## Core Operations

### Basic Structure

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))  # Each node is its own parent initially
        self.rank = [0] * n           # Rank for union by rank

    def find(self, x):
        """Find root of element x (with path compression)"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x, y):
        """Merge sets containing x and y (with union by rank)"""
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False  # Already in same set

        # Union by rank: attach smaller tree under larger tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True  # Successfully merged
```

---

## Two Key Optimizations

### 1. Path Compression

**Without path compression**:
```
Initial tree:
    0
    |
    1
    |
    2
    |
    3

find(3) traverses: 3 → 2 → 1 → 0
```

**With path compression**:
```
After find(3):
    0
   /|\
  1 2 3

All nodes point directly to root!
Future find(3) is O(1)
```

**Implementation**:
```python
def find(self, x):
    if self.parent[x] != x:
        self.parent[x] = self.find(self.parent[x])  # Recursive compression
    return self.parent[x]
```

**Iterative version** (avoids recursion stack):
```python
def find(self, x):
    root = x
    # Find root
    while self.parent[root] != root:
        root = self.parent[root]

    # Compress path
    while x != root:
        next_node = self.parent[x]
        self.parent[x] = root
        x = next_node

    return root
```

### 2. Union by Rank (or Size)

**Without union by rank** (worst case):
```
Degenerate into linear chain:
0 → 1 → 2 → 3 → 4
find(4) takes O(n)
```

**With union by rank**:
```
Balanced tree:
    0
   / \
  1   2
 / \
3   4

find(4) takes O(log n)
```

**Rank** = upper bound on tree height
**Size** = number of nodes in tree

**Union by rank**:
```python
def union(self, x, y):
    root_x, root_y = self.find(x), self.find(y)
    if root_x == root_y:
        return False

    # Attach smaller rank tree under larger rank tree
    if self.rank[root_x] < self.rank[root_y]:
        self.parent[root_x] = root_y
    elif self.rank[root_x] > self.rank[root_y]:
        self.parent[root_y] = root_x
    else:
        self.parent[root_y] = root_x
        self.rank[root_x] += 1  # Only increment if ranks equal

    return True
```

**Union by size**:
```python
def __init__(self, n):
    self.parent = list(range(n))
    self.size = [1] * n  # Track size of each tree

def union(self, x, y):
    root_x, root_y = self.find(x), self.find(y)
    if root_x == root_y:
        return False

    # Attach smaller tree under larger tree
    if self.size[root_x] < self.size[root_y]:
        self.parent[root_x] = root_y
        self.size[root_y] += self.size[root_x]
    else:
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]

    return True
```

---

## Complete Template with All Operations

```python
class UnionFind:
    """
    Union-Find data structure with path compression and union by rank.

    Time complexity (with both optimizations):
    - find(): O(α(n)) ≈ O(1) amortized
    - union(): O(α(n)) ≈ O(1) amortized

    Space: O(n)

    α(n) is the inverse Ackermann function, grows extremely slowly.
    For all practical n, α(n) ≤ 4.
    """

    def __init__(self, n):
        """Initialize n disjoint sets."""
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # Number of disjoint sets

    def find(self, x):
        """Find root with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        """Union by rank. Returns True if merged, False if already connected."""
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        self.count -= 1  # Merged two sets
        return True

    def connected(self, x, y):
        """Check if x and y are in same set."""
        return self.find(x) == self.find(y)

    def get_count(self):
        """Return number of disjoint sets."""
        return self.count
```

---

## Common Problem Patterns

### Pattern 1: Detect Cycle in Undirected Graph

**Problem**: Given edges, detect if graph has cycle.

**Approach**:
- For each edge (u, v):
  - If u and v already connected → cycle exists
  - Otherwise, union them

```python
def has_cycle(n, edges):
    """
    Detect cycle in undirected graph.

    Time: O(E × α(V)) where E = edges, V = vertices
    Space: O(V)
    """
    uf = UnionFind(n)

    for u, v in edges:
        # If already connected, adding edge creates cycle
        if uf.connected(u, v):
            return True
        uf.union(u, v)

    return False
```

**Example**:
```
Edges: [(0,1), (1,2), (2,0)]

Step 1: union(0,1) → {0,1}, {2}
Step 2: union(1,2) → {0,1,2}
Step 3: union(2,0) → 0 and 2 already connected! → CYCLE
```

### Pattern 2: Count Connected Components

**Problem**: Count number of connected components in graph.

**Approach**:
- Initialize count = n (each node is its own component)
- For each edge, union decrements count
- Final count = number of components

```python
def count_components(n, edges):
    """
    Count connected components.

    Time: O(E × α(V))
    Space: O(V)
    """
    uf = UnionFind(n)

    for u, v in edges:
        uf.union(u, v)

    return uf.get_count()
```

### Pattern 3: Check if Path Exists

**Problem**: Given edges added dynamically, check if path exists between nodes.

**Approach**:
- Build union-find from edges
- Check if nodes are connected

```python
def path_exists(n, edges, source, destination):
    """Check if path exists from source to destination."""
    uf = UnionFind(n)

    for u, v in edges:
        uf.union(u, v)

    return uf.connected(source, destination)
```

### Pattern 4: Minimum Spanning Tree (Kruskal's Algorithm)

**Problem**: Find minimum spanning tree of weighted graph.

**Approach**:
1. Sort edges by weight
2. For each edge, if endpoints not connected, add edge
3. Stop when n-1 edges added

```python
def kruskal_mst(n, edges):
    """
    Find MST using Kruskal's algorithm.

    Args:
        edges: [(weight, u, v), ...]

    Time: O(E log E) for sorting + O(E × α(V)) for union-find
    Space: O(V)
    """
    edges.sort()  # Sort by weight
    uf = UnionFind(n)
    mst = []
    total_weight = 0

    for weight, u, v in edges:
        # Add edge if doesn't create cycle
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight

            # MST complete when n-1 edges added
            if len(mst) == n - 1:
                break

    return mst, total_weight
```

### Pattern 5: Account Merge (Group by Equivalence)

**Problem**: Merge accounts that share emails.

**Approach**:
- Map emails to account indices
- Union accounts that share emails
- Group by root account

```python
def account_merge(accounts):
    """
    Merge accounts with common emails.

    Example:
    Input: [["John","john@a.com","john@b.com"],
            ["John","john@a.com","john@c.com"],
            ["Mary","mary@a.com"]]
    Output: [["John","john@a.com","john@b.com","john@c.com"],
             ["Mary","mary@a.com"]]
    """
    from collections import defaultdict

    uf = UnionFind(len(accounts))
    email_to_id = {}  # Map email to account index

    # Build unions
    for i, account in enumerate(accounts):
        for email in account[1:]:  # Skip name
            if email in email_to_id:
                uf.union(i, email_to_id[email])
            else:
                email_to_id[email] = i

    # Group emails by root account
    root_to_emails = defaultdict(set)
    for email, account_id in email_to_id.items():
        root = uf.find(account_id)
        root_to_emails[root].add(email)

    # Build result
    result = []
    for root, emails in root_to_emails.items():
        name = accounts[root][0]
        result.append([name] + sorted(emails))

    return result
```

---

## Visual Example: Union-Find Operations

```
Initial state (5 elements):
  0   1   2   3   4
  ↓   ↓   ↓   ↓   ↓
  0   1   2   3   4    (each is its own parent)

union(0, 1):
  0   2   3   4
 / \
0   1

union(1, 2):
    0     3   4
   /|\
  0 1 2

union(3, 4):
    0       3
   /|\     / \
  0 1 2   3   4

union(1, 3):
      0
   / /|\ \
  0 1 2 3 4

All elements now in same set!
find(4) → 0 (with path compression, 4 now points directly to 0)
```

---

## Time & Space Complexity

**Without optimizations**:
- find(): O(n) worst case (linear chain)
- union(): O(n) (calls find twice)

**With path compression only**:
- find(): O(log n) amortized
- union(): O(log n) amortized

**With union by rank only**:
- find(): O(log n) worst case
- union(): O(log n) worst case

**With both optimizations** (path compression + union by rank):
- find(): O(α(n)) ≈ O(1) amortized
- union(): O(α(n)) ≈ O(1) amortized

Where α(n) is the **inverse Ackermann function**:
- α(n) ≤ 4 for any practical n (even n = 10^600)
- Effectively constant time!

**Space complexity**: O(n) for parent and rank arrays

---

## LeetCode Problems by Pattern

### Cycle Detection
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 684 | Redundant Connection | Medium | Classic cycle detection |
| 685 | Redundant Connection II | Hard | Directed graph version |
| 1319 | Number of Operations to Make Network Connected | Medium | Count components + extra edges |

### Connected Components
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 547 | Number of Provinces | Medium | Count connected components |
| 200 | Number of Islands | Medium | Can use UF or DFS |
| 323 | Number of Connected Components in Undirected Graph | Medium | Direct UF application |
| 1101 | The Earliest Moment When Everyone Become Friends | Medium | Union until single component |

### Path Existence
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 1971 | Find if Path Exists in Graph | Easy | Basic connectivity check |
| 990 | Satisfiability of Equality Equations | Medium | Equations as edges |

### Minimum Spanning Tree
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 1584 | Min Cost to Connect All Points | Medium | Kruskal's MST |
| 1168 | Optimize Water Distribution | Hard | Virtual source node |

### Account/Group Merging
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 721 | Accounts Merge | Medium | Group by common emails |
| 737 | Sentence Similarity II | Medium | Transitive similarity |
| 1202 | Smallest String With Swaps | Medium | Group indices by swappability |

### Grid Problems
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 200 | Number of Islands | Medium | DFS usually better |
| 305 | Number of Islands II | Hard | Dynamic island addition |
| 827 | Making A Large Island | Hard | Maximize island by flipping |
| 1559 | Detect Cycles in 2D Grid | Medium | 2D cycle detection |

### Advanced Applications
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 128 | Longest Consecutive Sequence | Medium | Can use UF (hash map better) |
| 924 | Minimize Malware Spread | Hard | Remove node to minimize spread |
| 959 | Regions Cut By Slashes | Medium | Grid partitioning |
| 1061 | Lexicographically Smallest Equivalent String | Medium | Character equivalence |

---

## Common Mistakes

### 1. Forgetting Path Compression

```python
# ❌ Wrong: No path compression
def find(self, x):
    while self.parent[x] != x:
        x = self.parent[x]
    return x

# ✓ Correct: With path compression
def find(self, x):
    if self.parent[x] != x:
        self.parent[x] = self.find(self.parent[x])
    return self.parent[x]
```

### 2. Not Using Union by Rank/Size

```python
# ❌ Wrong: Always attach y under x (can create linear chain)
def union(self, x, y):
    root_x = self.find(x)
    root_y = self.find(y)
    self.parent[root_y] = root_x

# ✓ Correct: Union by rank
def union(self, x, y):
    root_x = self.find(x)
    root_y = self.find(y)
    if self.rank[root_x] < self.rank[root_y]:
        self.parent[root_x] = root_y
    elif self.rank[root_x] > self.rank[root_y]:
        self.parent[root_y] = root_x
    else:
        self.parent[root_y] = root_x
        self.rank[root_x] += 1
```

### 3. Incrementing Rank Incorrectly

```python
# ❌ Wrong: Always increment rank
if self.rank[root_x] <= self.rank[root_y]:
    self.parent[root_y] = root_x
    self.rank[root_x] += 1  # WRONG!

# ✓ Correct: Only increment when ranks equal
else:  # ranks are equal
    self.parent[root_y] = root_x
    self.rank[root_x] += 1  # Only here!
```

### 4. Not Returning Boolean from union()

```python
# ❌ Wrong: No return value
def union(self, x, y):
    root_x = self.find(x)
    root_y = self.find(y)
    self.parent[root_x] = root_y

# ✓ Correct: Return whether merge happened
def union(self, x, y):
    root_x = self.find(x)
    root_y = self.find(y)
    if root_x == root_y:
        return False  # Already connected
    self.parent[root_x] = root_y
    return True  # Successfully merged
```

### 5. Confusing Node Index with Node Value

```python
# ❌ Wrong: If nodes are 1-indexed or have non-integer IDs
edges = [(1, 2), (2, 3)]  # 1-indexed nodes
uf = UnionFind(3)  # Only creates [0, 1, 2]
uf.union(1, 2)  # OK
uf.union(2, 3)  # ERROR! Index 3 out of bounds

# ✓ Correct: Map node IDs to indices or create UF with n+1
uf = UnionFind(4)  # Create [0, 1, 2, 3], ignore index 0
```

---

## Interview Tips

**When interviewer asks about graph connectivity**:
> "For undirected graphs with dynamic connectivity queries, Union-Find gives O(α(n)) ≈ O(1) per operation with path compression and union by rank."

**When to choose Union-Find over DFS/BFS**:
- Multiple connectivity queries → Union-Find
- Single source/destination check → BFS/DFS
- Need actual path → BFS/DFS
- Just checking connectivity → Union-Find

**Optimization discussion**:
> "Path compression flattens tree during find, making future operations faster. Union by rank keeps trees balanced by always attaching smaller tree under larger tree."

**Space-time tradeoff**:
- Union-Find: O(n) space, O(α(n)) queries
- Adjacency list + BFS: O(V + E) space, O(V + E) per query

**Pro tips**:
- Always implement both optimizations (path compression + union by rank)
- Consider returning boolean from union() for cycle detection
- Track component count with `self.count` for efficiency
- For grid problems, convert 2D coordinates to 1D: `idx = row * cols + col`
- Test edge cases: single node, all disconnected, all connected

---

## Advanced Variations

### 1. Weighted Union-Find

Track cumulative weights along paths (useful for equations).

```python
class WeightedUnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.weight = [0] * n  # Weight from node to parent

    def find(self, x):
        if self.parent[x] != x:
            original_parent = self.parent[x]
            self.parent[x] = self.find(original_parent)
            # Update weight: add parent's weight
            self.weight[x] += self.weight[original_parent]
        return self.parent[x]

    def union(self, x, y, w):
        """Union where weight[x] - weight[y] = w"""
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return
        self.parent[root_x] = root_y
        self.weight[root_x] = self.weight[y] - self.weight[x] + w
```

### 2. Union-Find with Rollback

Support undoing unions (useful for offline algorithms).

```python
class RollbackUnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.history = []  # Stack of operations

    def union(self, x, y):
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return

        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        # Save state before modification
        self.history.append((root_y, self.parent[root_y], self.rank[root_x]))

        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

    def rollback(self):
        """Undo last union operation"""
        if not self.history:
            return
        node, old_parent, old_rank = self.history.pop()
        self.parent[node] = old_parent
        if old_rank != self.rank[self.parent[node]]:
            self.rank[self.parent[node]] = old_rank
```

---

## Comparison with Other Approaches

| Approach | Build Time | Query Time | Space | Notes |
|----------|------------|------------|-------|-------|
| Union-Find | O(E × α(V)) | O(α(V)) | O(V) | Best for connectivity |
| DFS/BFS | - | O(V + E) | O(V) | Need actual path |
| Adjacency Matrix | O(V²) | O(1) | O(V²) | Direct lookup |
| Tarjan's SCC | O(V + E) | O(1) | O(V) | For strongly connected |

**When to use each**:
- **Union-Find**: Dynamic connectivity, cycle detection, MST
- **DFS/BFS**: Find path, topological sort, single source
- **Tarjan's**: Strongly connected components (directed graphs)

---

## Why Union-Find Works

**Intuition**:
- Each disjoint set is represented as a tree
- Root of tree is the "representative" of the set
- find(x) climbs to root → identifies which set x belongs to
- union(x, y) merges trees → connects sets

**Why optimizations matter**:
- Without optimizations: Trees can become linear chains → O(n) operations
- Path compression: Flattens trees → future operations faster
- Union by rank: Prevents long chains → keeps trees balanced
- Together: Amortized O(α(n)) ≈ O(1) — incredibly efficient!

---

## Related Algorithms

**Union-Find is used in**:
- Kruskal's minimum spanning tree
- Tarjan's offline LCA (lowest common ancestor)
- Dynamic connectivity problems
- Image segmentation (computer vision)

**Union-Find relates to**:
- **Graph traversal**: Alternative for connectivity queries
- **Segment trees**: Both handle range queries (different purposes)
- **Hashing**: Both provide fast equivalence checks

---

*Common interview follow-up*: "Can you optimize further?"
→ Path compression + union by rank is already optimal. Further optimization requires different data structure or problem-specific tricks.

*Follow-up*: "How to handle edge deletions?"
→ Union-Find doesn't support deletion efficiently. Need offline algorithm (process queries in reverse) or different structure (link-cut trees).
