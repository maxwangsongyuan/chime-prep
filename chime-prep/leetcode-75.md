# LeetCode 75 - Quick Pattern Reference

A curated list of 75 problems covering all essential patterns. Focus on understanding the pattern, not memorizing solutions.

## 🎯 Pattern Recognition Guide

| If Problem Mentions... | Think About... | Typical Complexity |
|------------------------|----------------|-------------------|
| "Sorted array" | Binary Search, Two Pointers | O(log n) or O(n) |
| "Subarray/Substring" | Sliding Window, Prefix Sum | O(n) |
| "Parentheses/Valid" | Stack | O(n) |
| "Next greater/smaller" | Monotonic Stack | O(n) |
| "Path/Connected" | DFS/BFS | O(V+E) |
| "Top K elements" | Heap | O(n log k) |
| "Optimize/Max/Min" | DP or Greedy | O(n) to O(n²) |

## 📊 75 Problems by Category

### Array / String (15 problems)

1. **Two Sum** (Easy) - Hash Map
   - Time: O(n), Space: O(n)
   - Pattern: Hash for complement lookup

2. **Best Time to Buy/Sell Stock** (Easy) - Single Pass
   - Time: O(n), Space: O(1)
   - Pattern: Track min and max profit

3. **Contains Duplicate** (Easy) - Hash Set
   - Time: O(n), Space: O(n)
   - Pattern: Set for duplicates

4. **Product of Array Except Self** (Medium) - Prefix/Suffix
   - Time: O(n), Space: O(1) excluding output
   - Pattern: Two passes (left→right, right→left)

5. **Maximum Subarray** (Medium) - Kadane's Algorithm
   - Time: O(n), Space: O(1)
   - Pattern: DP or greedy local max

6. **Maximum Product Subarray** (Medium) - Track Min/Max
   - Time: O(n), Space: O(1)
   - Pattern: Keep both min and max (negatives flip)

7. **Find Minimum in Rotated Sorted Array** (Medium) - Binary Search
   - Time: O(log n), Space: O(1)
   - Pattern: Modified binary search

8. **Search in Rotated Sorted Array** (Medium) - Binary Search
   - Time: O(log n), Space: O(1)
   - Pattern: Find pivot + search

9. **3Sum** (Medium) - Two Pointers
   - Time: O(n²), Space: O(1)
   - Pattern: Sort + fix one, two pointers for rest

10. **Container With Most Water** (Medium) - Two Pointers
    - Time: O(n), Space: O(1)
    - Pattern: Move shorter wall inward

### Two Pointers (5 problems)

11. **Valid Palindrome** (Easy) - Two Pointers
    - Time: O(n), Space: O(1)

12. **Two Sum II - Input Array Sorted** (Medium) - Two Pointers
    - Time: O(n), Space: O(1)

13. **3Sum Closest** (Medium) - Two Pointers
    - Time: O(n²), Space: O(1)

### Sliding Window (8 problems)

14. **Longest Substring Without Repeating Characters** (Medium)
    - Time: O(n), Space: O(min(n,m)) where m = charset size
    - Pattern: Expand right, shrink left when duplicate

15. **Longest Repeating Character Replacement** (Medium)
    - Time: O(n), Space: O(26) = O(1)
    - Pattern: Window + char frequency

16. **Minimum Window Substring** (Hard)
    - Time: O(n+m), Space: O(m)
    - Pattern: Expand until valid, shrink while valid

17. **Sliding Window Maximum** (Hard) - Monotonic Deque
    - Time: O(n), Space: O(k)
    - Pattern: Deque stores indices in decreasing order

### Stack (6 problems)

18. **Valid Parentheses** (Easy) - Stack
    - Time: O(n), Space: O(n)
    - Pattern: Push open, pop on close

19. **Min Stack** (Easy) - Two Stacks
    - Time: O(1) per op, Space: O(n)
    - Pattern: Second stack tracks minimums

20. **Daily Temperatures** (Medium) - Monotonic Stack
    - Time: O(n), Space: O(n)
    - Pattern: Stack of indices, pop when warmer found

21. **Largest Rectangle in Histogram** (Hard) - Monotonic Stack
    - Time: O(n), Space: O(n)
    - Pattern: Stack of increasing heights

### Binary Search (7 problems)

22. **Binary Search** (Easy)
    - Time: O(log n), Space: O(1)
    - Pattern: Classic divide and conquer

23. **Search Insert Position** (Easy)
    - Time: O(log n), Space: O(1)
    - Pattern: Binary search returns insertion point

24. **Find First and Last Position** (Medium)
    - Time: O(log n), Space: O(1)
    - Pattern: Two binary searches (lower/upper bound)

25. **Search a 2D Matrix** (Medium)
    - Time: O(log(m×n)), Space: O(1)
    - Pattern: Treat as 1D sorted array

### Linked List (7 problems)

26. **Reverse Linked List** (Easy) - Iterative/Recursive
    - Time: O(n), Space: O(1)/O(n)
    - Pattern: Prev, curr, next pointers

27. **Merge Two Sorted Lists** (Easy) - Two Pointers
    - Time: O(n+m), Space: O(1)

28. **Linked List Cycle** (Easy) - Floyd's Cycle Detection
    - Time: O(n), Space: O(1)
    - Pattern: Slow/fast pointers

29. **Reorder List** (Medium) - Find Mid + Reverse + Merge
    - Time: O(n), Space: O(1)

30. **Remove Nth Node From End** (Medium) - Two Pointers
    - Time: O(n), Space: O(1)
    - Pattern: Fast pointer n steps ahead

### Tree (15 problems)

31. **Maximum Depth of Binary Tree** (Easy) - DFS/BFS
    - Time: O(n), Space: O(h)
    - Pattern: 1 + max(left, right)

32. **Same Tree** (Easy) - DFS
    - Time: O(n), Space: O(h)

33. **Invert Binary Tree** (Easy) - DFS
    - Time: O(n), Space: O(h)

34. **Binary Tree Level Order Traversal** (Medium) - BFS
    - Time: O(n), Space: O(w) where w = max width

35. **Validate Binary Search Tree** (Medium) - DFS
    - Time: O(n), Space: O(h)
    - Pattern: Pass valid range [min, max] down

36. **Kth Smallest Element in BST** (Medium) - Inorder
    - Time: O(n), Space: O(h)

37. **Lowest Common Ancestor of BST** (Medium)
    - Time: O(h), Space: O(1)
    - Pattern: Use BST property

38. **Construct Binary Tree from Preorder/Inorder** (Medium)
    - Time: O(n), Space: O(n)

39. **Binary Tree Maximum Path Sum** (Hard) - DFS
    - Time: O(n), Space: O(h)
    - Pattern: Max at each node can include both children

### Graph (10 problems)

40. **Number of Islands** (Medium) - DFS/BFS/Union-Find
    - Time: O(m×n), Space: O(m×n)
    - Pattern: Mark visited cells

41. **Clone Graph** (Medium) - DFS/BFS + HashMap
    - Time: O(V+E), Space: O(V)

42. **Course Schedule** (Medium) - Topological Sort
    - Time: O(V+E), Space: O(V)
    - Pattern: Detect cycle in directed graph

43. **Pacific Atlantic Water Flow** (Medium) - DFS/BFS
    - Time: O(m×n), Space: O(m×n)
    - Pattern: DFS from edges

44. **Graph Valid Tree** (Medium) - Union-Find/DFS
    - Time: O(V+E), Space: O(V)
    - Pattern: n-1 edges + no cycles

45. **Word Ladder** (Hard) - BFS
    - Time: O(M² × N) where M=word length, N=words
    - Pattern: BFS shortest path

### Dynamic Programming (12 problems)

46. **Climbing Stairs** (Easy) - 1D DP
    - Time: O(n), Space: O(1)
    - Pattern: Fibonacci

47. **House Robber** (Medium) - 1D DP
    - Time: O(n), Space: O(1)
    - Pattern: rob[i] = max(rob[i-2]+nums[i], rob[i-1])

48. **Coin Change** (Medium) - 1D DP
    - Time: O(amount × coins), Space: O(amount)
    - Pattern: Unbounded knapsack

49. **Longest Increasing Subsequence** (Medium) - DP/Binary Search
    - Time: O(n²) or O(n log n), Space: O(n)

50. **Word Break** (Medium) - 1D DP
    - Time: O(n² × m), Space: O(n)
    - Pattern: dp[i] = any(dp[j] and s[j:i] in dict)

51. **Combination Sum** (Medium) - Backtracking
    - Time: O(2^n), Space: O(target)

52. **Unique Paths** (Medium) - 2D DP
    - Time: O(m×n), Space: O(m×n) or O(n)
    - Pattern: paths[i][j] = paths[i-1][j] + paths[i][j-1]

53. **Jump Game** (Medium) - Greedy/DP
    - Time: O(n), Space: O(1)

54. **Decode Ways** (Medium) - 1D DP
    - Time: O(n), Space: O(1)

### Intervals (4 problems)

55. **Merge Intervals** (Medium) - Sorting
    - Time: O(n log n), Space: O(n)
    - Pattern: Sort + merge overlapping

56. **Insert Interval** (Medium)
    - Time: O(n), Space: O(n)

57. **Non-overlapping Intervals** (Medium) - Greedy
    - Time: O(n log n), Space: O(1)
    - Pattern: Sort by end time

58. **Meeting Rooms II** (Medium) - Min Heap
    - Time: O(n log n), Space: O(n)
    - Pattern: Heap tracks active meetings

### Bit Manipulation (3 problems)

59. **Number of 1 Bits** (Easy)
    - Time: O(1), Space: O(1)
    - Pattern: n & (n-1) removes rightmost 1

60. **Counting Bits** (Easy) - DP
    - Time: O(n), Space: O(n)
    - Pattern: bits[i] = bits[i>>1] + (i&1)

61. **Missing Number** (Easy) - XOR
    - Time: O(n), Space: O(1)
    - Pattern: XOR all indices and values

### Math & Others (14 problems)

62. **Reverse Integer** (Medium)
    - Time: O(log n), Space: O(1)

63. **Palindrome Number** (Easy)
    - Time: O(log n), Space: O(1)

64. **Pow(x, n)** (Medium) - Binary Exponentiation
    - Time: O(log n), Space: O(1)

65. **Sqrt(x)** (Easy) - Binary Search
    - Time: O(log n), Space: O(1)

## 🎓 Study Order (4-Week Plan)

### Week 1: Foundations
- Days 1-2: Array/String + Two Pointers (#1-13)
- Days 3-4: Sliding Window (#14-17)
- Days 5-7: Stack + Binary Search (#18-25)

### Week 2: Data Structures
- Days 1-2: Linked List (#26-30)
- Days 3-5: Tree (BFS/DFS) (#31-39)
- Days 6-7: Review Week 1 + Week 2

### Week 3: Graphs & DP
- Days 1-3: Graph (#40-45)
- Days 4-7: Dynamic Programming (#46-54)

### Week 4: Advanced & Review
- Days 1-2: Intervals + Bit Manipulation (#55-61)
- Days 3-4: Math & Others (#62-65)
- Days 5-7: Mock interviews + weak areas

## 💡 Quick Complexity Reference

| Pattern | Typical Time | Typical Space |
|---------|-------------|---------------|
| Hash Lookup | O(1) | O(n) |
| Two Pointers | O(n) | O(1) |
| Sliding Window | O(n) | O(k) |
| Binary Search | O(log n) | O(1) |
| DFS/BFS | O(V+E) | O(V) |
| Sorting | O(n log n) | O(n) or O(1) |
| Heap Operations | O(log n) | O(n) |
| DP 1D | O(n) | O(n) or O(1) |
| DP 2D | O(n²) | O(n²) or O(n) |

---

**Tip**: Focus on patterns, not memorization. If you understand why each solution works, you can adapt to new problems.
