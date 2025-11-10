# 🧭 Master DSA Interview Concept Index

> **Purpose**: Complete roadmap of all Data Structures & Algorithms organized by category
>
> **How to use**: Each category links to a folder with explanation, template, and practice problems

---

## 📚 Category Overview

| # | Category | Folder | Key Topics | Interview Frequency |
|---|----------|--------|------------|-------------------|
| 1 | [Core Searching & Sorting](#1-core-searching--sorting) | `sorting-searching/` | Binary Search, Merge Sort, Quick Sort | ⭐⭐⭐⭐⭐ |
| 2 | [Arrays & Pointers](#2-arrays--pointers-techniques) | `arrays/`, `two-pointers/`, `sliding-window/` | Two Pointers, Sliding Window, Prefix Sum | ⭐⭐⭐⭐⭐ |
| 3 | [Linked Lists & Basic Structures](#3-linked-lists--basic-data-structures) | `linked-lists/`, `stacks-queues/` | LinkedList, Stack, Queue, Heap | ⭐⭐⭐⭐ |
| 4 | [Graphs & Traversal](#4-graphs--traversal) | `graphs/` | BFS, DFS, Topological Sort, Dijkstra | ⭐⭐⭐⭐⭐ |
| 5 | [Trees](#5-trees) | `trees/` | Binary Tree, BST, Heap, Traversals | ⭐⭐⭐⭐⭐ |
| 6 | [Recursion & Dynamic Programming](#6-recursion-backtracking--dp) | `dynamic-programming/`, `backtracking/`, `greedy/` | DP, Memoization, Backtracking | ⭐⭐⭐⭐⭐ |
| 7 | [Hashing & Maps](#7-hashing--maps) | `hash-tables/` | HashMap, HashSet, Frequency | ⭐⭐⭐⭐⭐ |
| 8 | [Tries & Strings](#8-tries--strings) | `strings/` | Trie, String Patterns, Sliding Window | ⭐⭐⭐ |
| 9 | [Advanced Graph Algorithms](#9-advanced-graph--optimization) | `graphs/advanced/` | Union-Find, Dijkstra, Bellman-Ford | ⭐⭐⭐ |
| 10 | [Bit Manipulation](#10-bit-manipulation) | `bit-manipulation/` | XOR, Bit Masking, Power of 2 | ⭐⭐⭐ |
| 11 | [Intervals & Ranges](#11-intervals) | `intervals/` | Merge Intervals, Meeting Rooms | ⭐⭐⭐ |

---

## 1️⃣ Core Searching & Sorting

> Foundation for optimization and algorithm complexity analysis

**Folder**: `sorting-searching/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Binary Search** | O(log n) | Divide sorted space in half |
| **Binary Search Variations** | O(log n) | Lower/upper bound, rotated array |
| **Merge Sort** | O(n log n) | Stable, divide & conquer |
| **Quick Sort** | O(n log n) avg | In-place, partition by pivot |
| **Selection Sort** | O(n²) | Simple baseline |

**Sub-folders**:
- `sorting-searching/binary-search/` - Classic + variations
- `sorting-searching/merge-sort/` - Divide & conquer
- `sorting-searching/quick-sort/` - Partition-based

**LeetCode 75 Problems**:
- LC 704 - Binary Search
- LC 33 - Search in Rotated Sorted Array
- LC 153 - Find Minimum in Rotated Sorted Array

**Typical Combo**: Binary Search → Rotated Array → Sort Analysis

---

## 2️⃣ Arrays & Pointers Techniques

> Appears in almost every array/string problem

**Folders**: `arrays/`, `two-pointers/`, `sliding-window/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Two Pointers** | O(n) | Move indices toward each other |
| **Sliding Window** | O(n) | Expand/shrink subarray |
| **Prefix Sum** | O(n) prep, O(1) query | Precompute cumulative sums |
| **Monotonic Stack** | O(n) | Maintain increasing/decreasing order |

**Sub-folders**:
- `two-pointers/` - Opposite direction, same direction
- `sliding-window/` - Fixed size, variable size
- `arrays/prefix-sum/` - Range queries
- `stacks-queues/monotonic-stack/` - Next greater element

**LeetCode 75 Problems**:
- LC 15 - 3Sum (Two Pointers)
- LC 3 - Longest Substring Without Repeating (Sliding Window)
- LC 560 - Subarray Sum Equals K (Prefix Sum + HashMap)
- LC 739 - Daily Temperatures (Monotonic Stack)

**Typical Combo**: Sliding Window + HashMap, Two Pointers + Sorting

---

## 3️⃣ Linked Lists & Basic Data Structures

> Tests pointer logic and structure manipulation

**Folders**: `linked-lists/`, `stacks-queues/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Linked List** | O(1) insert/delete | Pointer manipulation |
| **Fast & Slow Pointers** | O(n) | Cycle detection, middle node |
| **Stack** | O(1) ops | LIFO - parentheses, DFS |
| **Queue** | O(1) ops | FIFO - BFS, level order |
| **Heap / Priority Queue** | O(log n) | Min/Max in O(log n) |

**Sub-folders**:
- `linked-lists/basics/` - Reverse, merge, cycle
- `linked-lists/fast-slow-pointers/` - Cycle detection
- `stacks-queues/stack/` - Valid parentheses, evaluation
- `stacks-queues/queue/` - BFS, simulation
- `stacks-queues/heap/` - Top K, Kth largest

**LeetCode 75 Problems**:
- LC 206 - Reverse Linked List
- LC 141 - Linked List Cycle (Fast & Slow)
- LC 20 - Valid Parentheses (Stack)
- LC 215 - Kth Largest Element (Heap)

**Typical Combo**: Stack + DFS, Queue + BFS, Heap + Top-K

---

## 4️⃣ Graphs & Traversal

> Core to connectivity, shortest paths, and dependencies

**Folder**: `graphs/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **DFS** | O(V + E) | Explore deep (stack/recursion) |
| **BFS** | O(V + E) | Explore breadth (queue) |
| **Topological Sort** | O(V + E) | DAG ordering |
| **Union-Find (DSU)** | ~O(1) per op | Connected components |
| **Dijkstra** | O((V+E) log V) | Weighted shortest path |

**Sub-folders**:
- `graphs/bfs/` - Level order, shortest path
- `graphs/dfs/` - Connected components, cycles
- `graphs/topological-sort/` - Course schedule, dependencies
- `graphs/union-find/` - Connectivity, MST
- `graphs/dijkstra/` - Weighted shortest path

**LeetCode 75 Problems**:
- LC 200 - Number of Islands (DFS/BFS)
- LC 133 - Clone Graph (DFS/BFS)
- LC 207 - Course Schedule (Topological Sort)
- LC 743 - Network Delay Time (Dijkstra)
- LC 547 - Number of Provinces (Union-Find)

**Typical Combo**: BFS + Shortest Path, DFS + Backtracking, Topo Sort + Kahn's

---

## 5️⃣ Trees

> Almost every mid-level interview tests tree traversal + recursion

**Folder**: `trees/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Binary Tree DFS** | O(n) | Pre/In/Post order |
| **Binary Tree BFS** | O(n) | Level order traversal |
| **BST** | O(log n) avg | Left < root < right |
| **Heap** | O(log n) | Parent ≤ children |

**Sub-folders**:
- `trees/binary-tree/dfs/` - Pre/in/post traversal
- `trees/binary-tree/bfs/` - Level order
- `trees/bst/` - Search, validate, range
- `trees/heap/` - Priority queue implementation

**LeetCode 75 Problems**:
- LC 104 - Maximum Depth (DFS)
- LC 102 - Level Order Traversal (BFS)
- LC 98 - Validate BST
- LC 236 - Lowest Common Ancestor

**Typical Combo**: DFS + Recursion, BFS + Level Order, BST + In-order

---

## 6️⃣ Recursion, Backtracking & DP

> Logic reasoning and optimization problems

**Folders**: `dynamic-programming/`, `backtracking/`, `greedy/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Recursion** | Varies | Function calls itself |
| **Memoization (Top-Down)** | O(n) - O(n²) | Cache recursive results |
| **Tabulation (Bottom-Up)** | O(n) - O(n²) | Build iteratively |
| **Backtracking** | Exponential | Try → undo → try next |
| **Greedy** | O(n) - O(n log n) | Local best choice |

**Sub-folders**:
- `dynamic-programming/1d/` - Climbing stairs, house robber
- `dynamic-programming/2d/` - Grid, knapsack
- `backtracking/` - Permutations, N-Queens, subsets
- `greedy/` - Intervals, coin change

**LeetCode 75 Problems**:
- LC 70 - Climbing Stairs (DP)
- LC 322 - Coin Change (DP)
- LC 300 - Longest Increasing Subsequence (DP)
- LC 46 - Permutations (Backtracking)
- LC 435 - Non-overlapping Intervals (Greedy)

**Typical Combo**: Recursion → Memoization → DP Optimization

---

## 7️⃣ Hashing & Maps

> Almost every frequency/uniqueness problem

**Folder**: `hash-tables/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **HashMap** | O(1) avg | Key-value storage |
| **HashSet** | O(1) avg | Uniqueness check |
| **Prefix Sum + HashMap** | O(n) | Subarray sum = K |

**Sub-folders**:
- `hash-tables/basics/` - Two sum, frequency
- `hash-tables/prefix-sum/` - Subarray sum patterns

**LeetCode 75 Problems**:
- LC 1 - Two Sum
- LC 49 - Group Anagrams
- LC 560 - Subarray Sum Equals K

**Typical Combo**: HashMap + Prefix Sum, HashSet + Two Pointers

---

## 8️⃣ Tries & Strings

> String manipulation and prefix matching

**Folder**: `strings/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Trie** | O(L) | Prefix tree structure |
| **String Sliding Window** | O(n) | Substring patterns |
| **KMP** | O(n + m) | Pattern matching (rare) |

**Sub-folders**:
- `strings/trie/` - Autocomplete, word search
- `strings/sliding-window/` - Anagrams, longest substring
- `strings/patterns/` - KMP, Rabin-Karp

**LeetCode 75 Problems**:
- LC 208 - Implement Trie
- LC 3 - Longest Substring Without Repeating
- LC 438 - Find All Anagrams

**Typical Combo**: Trie + DFS, String + HashMap

---

## 9️⃣ Advanced Graph & Optimization

> Senior-level graph algorithms

**Folder**: `graphs/advanced/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Union-Find** | ~O(1) per op | Disjoint set union |
| **Dijkstra** | O((V+E) log V) | Shortest path (weighted) |
| **Bellman-Ford** | O(VE) | Handles negative weights |
| **MST (Kruskal/Prim)** | O(E log E) | Minimum spanning tree |

**Sub-folders**:
- `graphs/advanced/union-find/` - Connectivity, Kruskal
- `graphs/advanced/dijkstra/` - Shortest path
- `graphs/advanced/bellman-ford/` - Negative weights
- `graphs/advanced/mst/` - Minimum spanning tree

**LeetCode 75 Problems**:
- LC 547 - Number of Provinces (Union-Find)
- LC 743 - Network Delay Time (Dijkstra)
- LC 1584 - Min Cost to Connect Points (MST)

---

## 🔟 Bit Manipulation

> Fast logic tricks and optimization

**Folder**: `bit-manipulation/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **XOR Pattern** | O(1) | a ^ a = 0 |
| **Bit Masking** | O(1) | State tracking |
| **Power of 2** | O(1) | x & (x-1) == 0 |
| **Count Bits** | O(1) | Hamming weight |

**Sub-folders**:
- `bit-manipulation/xor/` - Single number, missing
- `bit-manipulation/masking/` - Subsets, states
- `bit-manipulation/tricks/` - Power of 2, count bits

**LeetCode 75 Problems**:
- LC 136 - Single Number (XOR)
- LC 268 - Missing Number (XOR)
- LC 338 - Counting Bits

**Typical Combo**: XOR + Set Logic, Bitmask DP

---

## 1️⃣1️⃣ Intervals & Ranges

> Merge, scheduling, range problems

**Folder**: `intervals/`

| Concept | Complexity | Key Insight |
|---------|-----------|-------------|
| **Merge Intervals** | O(n log n) | Sort by start, merge overlaps |
| **Meeting Rooms** | O(n log n) | Sort + scan or heap |
| **Insert Interval** | O(n) | Merge with existing |

**LeetCode 75 Problems**:
- LC 56 - Merge Intervals
- LC 252 - Meeting Rooms
- LC 435 - Non-overlapping Intervals

---

## 🧠 Typical Interview "Bundles"

*(Topics that often appear together)*

| Bundle | Example Problem |
|--------|----------------|
| **Array + HashMap** | Two Sum, Subarray Sum = K |
| **Sliding Window + HashMap** | Longest Substring Without Repeat |
| **DFS + Backtracking** | Permutations, Word Search |
| **BFS + Queue** | Level Order, Shortest Path |
| **DP + Recursion** | Climbing Stairs, Knapsack |
| **Union-Find + Graph** | Kruskal MST, Connected Components |
| **Heap + Greedy** | Top K, Meeting Rooms II |
| **Prefix Sum + HashMap** | Subarray Sum = K |
| **Monotonic Stack + Array** | Daily Temperatures, Next Greater |

---

## 🧾 Big-O Quick Reference

| Data Structure / Algorithm | Time | Space |
|----------------------------|------|-------|
| **Binary Search** | O(log n) | O(1) |
| **Merge/Quick Sort** | O(n log n) | O(n) / O(log n) |
| **BFS/DFS** | O(V + E) | O(V) |
| **Dijkstra** | O((V+E) log V) | O(V) |
| **Union-Find** | ~O(1) per op | O(n) |
| **Two Pointers / Sliding Window** | O(n) | O(1) |
| **DP** | O(n) - O(n²) | O(n) |
| **Backtracking** | Exponential | — |
| **HashMap / Trie** | O(1) / O(L) | O(n) |
| **Heap** | O(log n) | O(n) |

---

## 🎯 Interview Preparation Strategy

### Phase 1: Foundations (Week 1-2)
- Arrays, Two Pointers, Sliding Window
- HashMap, HashSet
- Basic Recursion

### Phase 2: Core Algorithms (Week 3-4)
- Binary Search + Variations
- Sorting Algorithms
- Stack, Queue, Heap

### Phase 3: Graphs & Trees (Week 5-6)
- BFS, DFS
- Binary Tree Traversals
- Topological Sort

### Phase 4: Advanced Topics (Week 7-8)
- Dynamic Programming
- Backtracking
- Union-Find, Dijkstra

### Phase 5: Practice & Polish (Week 9+)
- LeetCode 75 complete
- Mock interviews
- Speed optimization

---

*Last updated: 2025-11-09*
