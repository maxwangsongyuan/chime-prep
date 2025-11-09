# Chime Interview Problem Index

## 🎯 Confirmed Problems (Directly Mentioned in Interview Reports)

### A. Must-Practice (100% Confirmed)

| Problem | LC # | Folder | Frequency | Difficulty | Key Topics |
|---------|------|--------|-----------|------------|------------|
| Design Browser History | 1472 | `lc1472-browser-history/` | ⭐⭐⭐⭐⭐ Very High | Medium | OOD, Stack/DLL, Back/Forward |
| Bulls and Cows (Secret & Guess) | 299 | `lc299-bulls-and-cows/` | ⭐⭐⭐⭐⭐ Very High | Medium | Hash Table, String, Counting |
| Credit Card System | Discuss | `credit-card-processor/` | ⭐⭐⭐⭐ High | Medium | OOD, Luhn, Validation, Map |
| Course Schedule II (Dependency) | 210 | `lc210-course-schedule-ii/` | ⭐⭐⭐⭐ High | Medium | Graph, Topo Sort, DFS/BFS |
| Minesweeper | 529 | `lc529-minesweeper/` | ⭐⭐⭐⭐ High | Medium | DFS/BFS, Grid, Simulation |

### B. Likely to Appear (80%+ Similar)

| Problem | LC # | Folder | Frequency | Difficulty | Key Topics |
|---------|------|--------|-----------|------------|------------|
| Missing Element in Sorted Array | 1060 | `lc1060-missing-element/` | ⭐⭐⭐ Medium | Medium | Binary Search, Math |
| Missing Number | 268 | `lc268-missing-number/` | ⭐⭐⭐ Medium | Easy | Bit, Math, XOR |
| Game of Life | 289 | `lc289-game-of-life/` | ⭐⭐⭐ Medium | Medium | Grid, In-place, State Encoding |
| Rotting Oranges | 994 | `lc994-rotting-oranges/` | ⭐⭐ Low | Medium | Multi-source BFS, Grid |
| Maximum Performance of Team | 1383 | `lc1383-max-performance/` | ⭐⭐ Low | Hard | Greedy, Heap, Sort |

---

## 📋 Interview Format Breakdown

### Phone Screen (45-60 min)
**Typical Pattern**: 1 coding problem (Medium)
- **High Frequency**: Bulls and Cows, Browser History, Credit Card
- **Style**: "Game-style" simulation, string/array manipulation
- **Follow-up**: "Can you solve it another way?" "What if scale is larger?"

### Onsite Round 1-2 (45 min each)
**Typical Pattern**: 1 coding problem (Medium-Hard)
- **Topics**: Graph (Course Schedule), Grid simulation (Minesweeper, Game of Life)
- **New Problems**: Custom game simulation (not in LC, but similar patterns)

### System Design (45-60 min)
**Typical Pattern**: Payment/Banking system
- **Focus**: Idempotency, consistency, transaction handling
- **Examples**: Account charging system, browser history with sync

---

## 🔍 Problem Sources & References

### 1. Design Browser History (LC 1472)
**Sources:**
- 1Point3Acres: "Browser History Design Coding Interview Question" (2024-2025 reports)
- Glassdoor: "How would you implement a browser history feature"
- Multiple reports across Q1-Q3 2025

**Why Confirmed:**
✓ Directly named in multiple Chime interview reports
✓ Appears in both phone screen and onsite
✓ Sometimes paired with system design discussion

### 2. Bulls and Cows / Secret & Guess (LC 299)
**Sources:**
- 面试攻略站: "LeetCode经典题目：Secret and Guess"
- 1Point3Acres: Multiple "Secret and Guess" mentions for Chime
- Consistently reported as second-round coding

**Why Confirmed:**
✓ Chinese interview prep sites specifically name this for Chime
✓ Problem name "Secret and Guess" directly maps to LC 299
✓ String manipulation + counting aligns with Chime's focus

### 3. Credit Card Command Processor (LC Discuss 1912135)
**Sources:**
- 1Point3Acres: "面的是 Credit card 那题，详情请看这个 LeetCode Discuss 链接"
- LeetCode Discuss: "Chime(bank) phone interview" thread
- Multiple reports mentioning "信用卡题"

**Why Confirmed:**
✓ Direct link to specific Discuss thread provided
✓ Domain-relevant (banking/payment)
✓ Includes Luhn validation (credit card specific)

**Problem Description:**
```
Implement credit card system with commands:
- Add <name> <card_number> <limit>
- Charge <name> <amount>
- Credit <name> <amount>

Must handle:
- Luhn checksum validation
- Credit limit enforcement
- Invalid card/name errors
```

### 4. Course Schedule II / Dependency (LC 210)
**Sources:**
- 1Point3Acres: "New Dependency Problem with Topological Sort"
- Description: "similar to Course Schedule 2"

**Why Confirmed:**
✓ Explicitly mentioned as "similar to Course Schedule 2"
✓ Topological sort is called out
✓ "New" version suggests variation on LC 210

**Should Also Practice:**
- LC 207 (Course Schedule) - prerequisite checking
- Basic topological sort template

### 5. Minesweeper (LC 529)
**Sources:**
- 1Point3Acres: "mine scraper / 网格小游戏 / game-style coding"
- Multiple mentions of "棋盘游戏" (board game)
- Glassdoor: "complicated game" coding problems

**Why Highly Likely (not 100% confirmed):**
✓ Multiple "game simulation" reports
✓ Grid + DFS/BFS matches Chime's style
✓ Classic "reveal adjacent cells" game mechanic

### 6. Missing Element in Sorted Array (LC 1060)
**Sources:**
- 1Point3Acres: "find the missing number 地里有原題 part1: 输入是有序的"

**Why Likely:**
✓ "输入是有序的" (input is sorted) suggests LC 1060 over LC 268
✓ Uses index-value difference to find kth missing element
✓ More interesting than basic LC 268

### 7. Game of Life (LC 289)
**Sources:**
- Grouped with "棋盘游戏" (board game) category
- Similar to other grid simulation problems Chime asks

**Why Included:**
✓ Classic grid simulation with state transitions
✓ Tests in-place algorithm skills
✓ Similar pattern to Minesweeper/Rotting Oranges

### 8. Maximum Performance of Team (LC 1383)
**Sources:**
- 1Point3Acres: Early Chime report "第一题 LeetCode 题号：1383"

**Why Included:**
✓ Directly named in old interview report
✓ Less frequent in recent reports (2024-2025)
✓ Good to have for comprehensive prep

---

## 🎯 Priority Practice Order

### Week 1: Must-Have (Phone Screen Focus)
1. **LC 299 - Bulls and Cows** ✅ (Done)
2. **LC 1472 - Browser History** (TODO)
3. **Credit Card Processor** (TODO)
4. **LC 529 - Minesweeper** ✅ (Done)

### Week 2: High-Frequency Patterns
5. **LC 210 - Course Schedule II** (TODO)
6. **LC 1060 - Missing Element** (TODO)
7. **LC 289 - Game of Life** (TODO)

### Week 3: Rounding Out
8. **LC 994 - Rotting Oranges** (TODO)
9. **LC 268 - Missing Number** (TODO)
10. **LC 1383 - Max Performance** (if time)

---

## 💡 Key Patterns for Chime

### 1. String Manipulation + Counting
- Bulls and Cows, Missing Number
- Use: Hash maps, arrays for digit counting
- Complexity: Usually O(n) time, O(1) or O(k) space

### 2. Grid/Board Game Simulation
- Minesweeper, Game of Life, Rotting Oranges
- Use: DFS/BFS, multi-source BFS, state encoding
- Complexity: O(m×n) time and space

### 3. Graph Algorithms
- Course Schedule II
- Use: Topological sort (DFS + stack or Kahn's algorithm)
- Complexity: O(V+E) time, O(V) space

### 4. Data Structure Design
- Browser History, Credit Card
- Use: Stack, doubly-linked list, hash map
- Complexity: O(1) operations

### 5. Binary Search / Math
- Missing Element in Sorted Array
- Use: Index-value difference, binary search on answer
- Complexity: O(log n) time, O(1) space

---

## 🗣️ Interview Communication Tips

### When Asked: "Can you solve it another way?"

**For Browser History:**
> "I can use a stack-based approach or a doubly-linked list. Stack is simpler but loses 'forward' history on new visit. DLL maintains full navigation."

**For Bulls and Cows:**
> "I can do two-pass with hash maps for clarity, or single-pass with counter arrays for efficiency, or optimized single-pass with one array using +/- values."

**For Grid Problems:**
> "DFS is recursive and clean but risks stack overflow. BFS with queue is iterative and safer for large grids. Can optimize queue size by marking when adding vs. processing."

### Complexity Explanation Template
> "Time is O(n) because we visit each element once and do O(1) work per element. Space is O(1) for fixed-size data structures like arrays of size 10, or O(n) if we need a queue/stack that grows with input."

---

## 🔗 Related System Design Topics

Since Chime is a fintech company, these system design topics frequently appear:

1. **Payment Transaction System**
   - Idempotency keys
   - Double-entry bookkeeping
   - ACID transactions
   - Eventual consistency

2. **Account Balance Management**
   - Read-after-write consistency
   - Optimistic locking
   - Audit logs

3. **Fraud Detection**
   - Rate limiting
   - Anomaly detection
   - Real-time monitoring

See: [system-design/payment-system-template.md](system-design/payment-system-template.md)
