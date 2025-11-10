# Basic Recursion

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What is Recursion?

Recursion is a **problem-solving technique** where a function calls itself to solve smaller instances of the same problem until reaching a base case.

**Key characteristics**:
- **Self-referential**: Function calls itself with different parameters
- **Base case**: Stopping condition to prevent infinite recursion
- **Recursive case**: Problem broken into smaller subproblems
- **Call stack**: Each call stored in memory until base case reached

## Core Components of Recursion

Every recursive solution has three essential parts:

### 1. Base Case
The stopping condition that prevents infinite recursion.

```python
def factorial(n):
    if n <= 1:  # Base case
        return 1
    # Recursive case below...
```

### 2. Recursive Case
Breaking problem into smaller subproblems.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)  # Recursive case
```

### 3. Progress Toward Base Case
Each recursive call must move closer to base case.

```python
def countdown(n):
    if n <= 0:  # Base case
        return
    print(n)
    countdown(n - 1)  # n decreases → approaches base case
```

---

## When to Use Recursion

✅ **Use Recursion when**:
- Problem can be broken into similar subproblems
- Problem has natural recursive structure (trees, graphs)
- Need to explore all possibilities (backtracking)
- Solution involves divide and conquer
- Working with recursive data structures (linked lists, trees)

❌ **Don't use Recursion when**:
- Simple iteration is more efficient
- Stack overflow risk (very deep recursion)
- Space complexity is critical (O(n) call stack)
- Problem doesn't have clear subproblem structure

---

## Recursion vs Iteration

| Aspect | Recursion | Iteration |
|--------|-----------|-----------|
| **Readability** | Often cleaner for tree/graph problems | Better for simple loops |
| **Space** | O(n) call stack | O(1) typically |
| **Performance** | Overhead from function calls | Generally faster |
| **Natural fit** | Trees, graphs, divide-and-conquer | Linear traversals |

**Rule of thumb**: If problem naturally recursive (trees/graphs), use recursion. Otherwise, consider iteration.

---

## Common Recursion Patterns

### Pattern 1: Linear Recursion (Single Recursive Call)

One recursive call per invocation.

```python
def sum_array(arr, index=0):
    """
    Sum array elements recursively.

    Time: O(n) - visit each element once
    Space: O(n) - call stack depth
    """
    # Base case: reached end
    if index == len(arr):
        return 0

    # Recursive case: current element + sum of rest
    return arr[index] + sum_array(arr, index + 1)
```

**Visual:**
```
sum_array([1, 2, 3], 0)
  ↓
  1 + sum_array([1, 2, 3], 1)
        ↓
        2 + sum_array([1, 2, 3], 2)
              ↓
              3 + sum_array([1, 2, 3], 3)
                    ↓
                    0 (base case)
              ↓
              3 + 0 = 3
        ↓
        2 + 3 = 5
  ↓
  1 + 5 = 6
```

### Pattern 2: Binary Recursion (Two Recursive Calls)

Two recursive calls per invocation (e.g., divide and conquer).

```python
def fibonacci(n):
    """
    Calculate nth Fibonacci number.

    Time: O(2^n) - exponential without memoization!
    Space: O(n) - maximum call stack depth
    """
    # Base cases
    if n <= 1:
        return n

    # Two recursive calls
    return fibonacci(n - 1) + fibonacci(n - 2)
```

**Visual (fibonacci(4)):**
```
                    fib(4)
                   /      \
              fib(3)        fib(2)
             /      \       /     \
        fib(2)   fib(1)  fib(1)  fib(0)
       /     \
   fib(1)  fib(0)
```

### Pattern 3: Multiple Recursion (N Recursive Calls)

More than two recursive calls (e.g., tree traversals).

```python
def count_tree_nodes(root):
    """
    Count nodes in binary tree.

    Time: O(n) - visit each node once
    Space: O(h) - height of tree (call stack)
    """
    # Base case: empty tree
    if not root:
        return 0

    # Multiple recursive calls (left + right subtrees)
    return 1 + count_tree_nodes(root.left) + count_tree_nodes(root.right)
```

### Pattern 4: Tail Recursion

Recursive call is last operation (can be optimized by compiler).

```python
def factorial_tail(n, accumulator=1):
    """
    Tail-recursive factorial.

    Time: O(n)
    Space: O(n) in Python (O(1) if tail-call optimization exists)
    """
    # Base case
    if n <= 1:
        return accumulator

    # Tail recursive call (no operations after recursion)
    return factorial_tail(n - 1, n * accumulator)
```

**Note**: Python doesn't optimize tail recursion, but pattern is useful in other languages.

---

## Essential Recursion Templates

### Template 1: Basic Linear Recursion

```python
def linear_recursion(data, index=0):
    """
    Process elements one by one.

    Time: O(n)
    Space: O(n) call stack
    """
    # Base case: reached end
    if index >= len(data):
        return base_value

    # Recursive case: process current + recurse on rest
    current_result = process(data[index])
    rest_result = linear_recursion(data, index + 1)

    return combine(current_result, rest_result)
```

### Template 2: Divide and Conquer

```python
def divide_conquer(arr, left, right):
    """
    Split problem into halves.

    Time: O(n log n) typically
    Space: O(log n) call stack
    """
    # Base case: single element or empty
    if left >= right:
        return base_value

    # Divide: find middle
    mid = (left + right) // 2

    # Conquer: recursively solve subproblems
    left_result = divide_conquer(arr, left, mid)
    right_result = divide_conquer(arr, mid + 1, right)

    # Combine: merge results
    return merge(left_result, right_result)
```

### Template 3: Helper Function Pattern

When you need extra parameters not in original function signature.

```python
def public_function(data):
    """
    Public API - clean interface.
    """
    def helper(data, extra_params):
        """
        Helper with additional parameters for recursion.
        """
        # Base case
        if base_condition:
            return base_value

        # Recursive case
        return helper(modified_data, updated_params)

    # Initial call with default parameters
    return helper(data, initial_params)
```

**Example:**
```python
def reverse_string(s):
    """Clean interface without index parameter."""
    def helper(s, index):
        if index == len(s):
            return ""
        return helper(s, index + 1) + s[index]

    return helper(s, 0)
```

### Template 4: Multiple Base Cases

```python
def fibonacci(n):
    """
    Multiple base cases for different stopping conditions.

    Time: O(2^n) - needs memoization!
    Space: O(n) call stack
    """
    # Base case 1: n = 0
    if n == 0:
        return 0

    # Base case 2: n = 1
    if n == 1:
        return 1

    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)
```

---

## Recursion Tree Analysis

Understanding recursion trees helps analyze time/space complexity.

### Example: Fibonacci(4)

```
                    fib(4) [Work: 1]
                   /                \
          fib(3) [Work: 1]         fib(2) [Work: 1]
         /              \           /            \
    fib(2) [1]      fib(1) [1]  fib(1) [1]   fib(0) [1]
   /      \
fib(1)  fib(0)
 [1]      [1]

Levels: 4
Nodes at each level: 1, 2, 4, 7 → Total: 2^n nodes
Time: O(2^n)
Space: O(n) - maximum depth of call stack
```

### Example: Binary Search

```
                    search(arr, 0, 7)
                    /
        search(arr, 0, 3)
        /
search(arr, 0, 1)
/
search(arr, 0, 0) → found!

Levels: log n
Nodes at each level: 1
Time: O(log n)
Space: O(log n) call stack
```

---

## Time & Space Complexity

### Time Complexity Patterns

| Pattern | Time | Example |
|---------|------|---------|
| Linear recursion (single call) | O(n) | Sum array, reverse string |
| Binary recursion (two calls) | O(2^n) | Naive Fibonacci |
| Divide and conquer | O(n log n) | Merge sort, binary search tree |
| Tree traversal | O(n) | Count nodes, tree height |
| N-way recursion | O(b^d) | b = branching, d = depth |

### Space Complexity

**Call Stack Depth**:
- Linear recursion: O(n) - one call per element
- Binary search: O(log n) - halving each time
- Tree traversal: O(h) - height of tree
- Tail recursion: O(n) in Python (O(1) with optimization)

**Formula**: Space = O(maximum depth of recursion tree)

---

## Common Recursive Problems

### 1. Calculate Power

```python
def power(base, exp):
    """
    Calculate base^exp recursively.

    Time: O(exp) - naive approach
    Space: O(exp) - call stack
    """
    # Base case
    if exp == 0:
        return 1

    # Recursive case
    return base * power(base, exp - 1)


def power_optimized(base, exp):
    """
    Optimized using divide and conquer.

    Time: O(log exp) - halving exponent each time!
    Space: O(log exp) - call stack

    Key insight: base^8 = (base^4)^2 = ((base^2)^2)^2
    """
    # Base case
    if exp == 0:
        return 1

    # Divide: calculate half
    half = power_optimized(base, exp // 2)

    # Conquer: square the half
    if exp % 2 == 0:
        return half * half
    else:
        return base * half * half
```

### 2. Reverse String

```python
def reverse_string(s, index=0):
    """
    Reverse string recursively.

    Time: O(n)
    Space: O(n) - call stack + string concatenation
    """
    # Base case: reached end
    if index == len(s):
        return ""

    # Recursive case: reverse rest + current char
    return reverse_string(s, index + 1) + s[index]


# Example trace for "abc":
# reverse("abc", 0)
#   ↓
#   reverse("abc", 1) + "a"
#     ↓
#     reverse("abc", 2) + "b" + "a"
#       ↓
#       reverse("abc", 3) + "c" + "b" + "a"
#         ↓
#         "" + "c" + "b" + "a" = "cba"
```

### 3. Palindrome Check

```python
def is_palindrome(s, left=0, right=None):
    """
    Check if string is palindrome.

    Time: O(n/2) = O(n)
    Space: O(n/2) = O(n) call stack
    """
    # Initialize right pointer
    if right is None:
        right = len(s) - 1

    # Base case: pointers crossed (palindrome)
    if left >= right:
        return True

    # Check current characters
    if s[left] != s[right]:
        return False

    # Recursive case: check inner substring
    return is_palindrome(s, left + 1, right - 1)
```

### 4. Sum of Digits

```python
def sum_digits(n):
    """
    Sum digits of a number.

    Time: O(log n) - number of digits
    Space: O(log n) - call stack

    Example: sum_digits(123) → 1 + 2 + 3 = 6
    """
    # Base case: single digit
    if n < 10:
        return n

    # Recursive case: last digit + sum of remaining
    return (n % 10) + sum_digits(n // 10)


# Trace for 123:
# sum_digits(123) → 3 + sum_digits(12)
#                      ↓
#                      3 + (2 + sum_digits(1))
#                              ↓
#                              3 + (2 + 1) = 6
```

### 5. Array Max Element

```python
def find_max(arr, index=0):
    """
    Find maximum element in array.

    Time: O(n)
    Space: O(n) call stack
    """
    # Base case: last element
    if index == len(arr) - 1:
        return arr[index]

    # Recursive case: max of current vs rest
    rest_max = find_max(arr, index + 1)
    return max(arr[index], rest_max)


# Alternative: divide and conquer approach
def find_max_dc(arr, left, right):
    """
    Time: O(n) - still visit all elements
    Space: O(log n) - better! Balanced tree
    """
    # Base case: single element
    if left == right:
        return arr[left]

    # Divide
    mid = (left + right) // 2

    # Conquer
    left_max = find_max_dc(arr, left, mid)
    right_max = find_max_dc(arr, mid + 1, right)

    # Combine
    return max(left_max, right_max)
```

---

## LeetCode Problems by Pattern

### Linear Recursion
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 509 | Fibonacci Number | Easy | Classic example |
| 344 | Reverse String | Easy | Two pointers + recursion |
| 206 | Reverse Linked List | Easy | Fundamental recursion |
| 21 | Merge Two Sorted Lists | Easy | Two-pointer recursion |
| 203 | Remove Linked List Elements | Easy | Node removal |

### Binary Recursion
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 50 | Pow(x, n) | Medium | Divide and conquer optimization |
| 779 | K-th Symbol in Grammar | Medium | Pattern recognition |
| 894 | All Possible Full Binary Trees | Medium | Generate all possibilities |

### Tree Recursion
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 104 | Maximum Depth of Binary Tree | Easy | Tree height |
| 110 | Balanced Binary Tree | Easy | Check tree property |
| 226 | Invert Binary Tree | Easy | Tree manipulation |
| 100 | Same Tree | Easy | Tree comparison |
| 101 | Symmetric Tree | Easy | Mirror property |

### Divide and Conquer
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 53 | Maximum Subarray | Medium | Kadane's or D&C |
| 215 | Kth Largest Element | Medium | Quick Select |
| 241 | Different Ways to Add Parentheses | Medium | Split and combine |

### String Recursion
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 125 | Valid Palindrome | Easy | Two pointers |
| 680 | Valid Palindrome II | Easy | Allow one deletion |
| 394 | Decode String | Medium | Nested structure |

---

## Common Mistakes

### 1. Missing Base Case
```python
# ❌ Wrong: infinite recursion!
def countdown(n):
    print(n)
    countdown(n - 1)  # Never stops!

# ✓ Correct: add base case
def countdown(n):
    if n <= 0:  # Base case
        return
    print(n)
    countdown(n - 1)
```

### 2. Wrong Base Case
```python
# ❌ Wrong: doesn't handle n=0
def factorial(n):
    if n == 1:  # factorial(0) will recurse infinitely!
        return 1
    return n * factorial(n - 1)

# ✓ Correct: handle all edge cases
def factorial(n):
    if n <= 1:  # Handles both 0 and 1
        return 1
    return n * factorial(n - 1)
```

### 3. Not Making Progress
```python
# ❌ Wrong: doesn't approach base case
def bad_recursion(n):
    if n == 0:
        return
    bad_recursion(n)  # n never changes!

# ✓ Correct: each call moves toward base case
def good_recursion(n):
    if n == 0:
        return
    good_recursion(n - 1)  # n decreases
```

### 4. Modifying Global State
```python
# ❌ Wrong: side effects make debugging hard
result = []
def collect_values(node):
    if not node:
        return
    result.append(node.val)  # Modifying global!
    collect_values(node.left)

# ✓ Correct: return values, no side effects
def collect_values(node):
    if not node:
        return []
    return [node.val] + collect_values(node.left) + collect_values(node.right)
```

### 5. Stack Overflow (Too Deep)
```python
# ❌ Wrong: recursion too deep for large n
def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)  # Python limit ~1000 calls

# ✓ Correct: use iteration for deep recursion
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

# Or use formula: n * (n + 1) // 2
```

---

## Debugging Recursion

### Technique 1: Add Print Statements

```python
def factorial(n, depth=0):
    """Add depth tracking and prints."""
    indent = "  " * depth
    print(f"{indent}factorial({n}) called")

    if n <= 1:
        print(f"{indent}→ returning 1 (base case)")
        return 1

    result = n * factorial(n - 1, depth + 1)
    print(f"{indent}→ returning {n} * factorial({n-1}) = {result}")
    return result

# Output for factorial(4):
# factorial(4) called
#   factorial(3) called
#     factorial(2) called
#       factorial(1) called
#       → returning 1 (base case)
#     → returning 2 * factorial(1) = 2
#   → returning 3 * factorial(2) = 6
# → returning 4 * factorial(3) = 24
```

### Technique 2: Trace Call Stack

```python
def trace_calls(func):
    """Decorator to trace recursive calls."""
    def wrapper(*args, depth=0):
        indent = "  " * depth
        print(f"{indent}→ {func.__name__}{args}")
        result = func(*args, depth=depth+1)
        print(f"{indent}← {result}")
        return result
    return wrapper

@trace_calls
def fibonacci(n, depth=0):
    if n <= 1:
        return n
    return fibonacci(n-1, depth=depth) + fibonacci(n-2, depth=depth)
```

### Technique 3: Verify Base Case First

Always test base case before full recursion:
```python
# Test base cases first
assert factorial(0) == 1
assert factorial(1) == 1
# Then test recursive cases
assert factorial(4) == 24
```

---

## Optimization Techniques

### 1. Memoization (Top-Down DP)

Cache results to avoid recomputation.

```python
def fibonacci_memo(n, memo=None):
    """
    Optimized Fibonacci with memoization.

    Time: O(n) - compute each value once
    Space: O(n) - memo dict + call stack
    """
    if memo is None:
        memo = {}

    # Check cache
    if n in memo:
        return memo[n]

    # Base cases
    if n <= 1:
        return n

    # Compute and cache
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]


# Alternative: use @lru_cache decorator
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_cached(n):
    """Python's built-in memoization."""
    if n <= 1:
        return n
    return fibonacci_cached(n-1) + fibonacci_cached(n-2)
```

**Without memoization**: O(2^n)
**With memoization**: O(n)

### 2. Tail Recursion (When Possible)

Last operation is recursive call (can be optimized by compiler).

```python
def sum_array_tail(arr, index=0, accumulator=0):
    """
    Tail-recursive array sum.

    Time: O(n)
    Space: O(n) in Python, O(1) with tail-call optimization
    """
    # Base case
    if index == len(arr):
        return accumulator

    # Tail recursive call (no operations after)
    return sum_array_tail(arr, index + 1, accumulator + arr[index])
```

### 3. Convert to Iteration

For very deep recursion, convert to iteration.

```python
# Recursive (may overflow)
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


# Iterative (no stack overflow)
def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

---

## Interview Tips

**When asked about recursion**:
> "Recursion breaks a problem into smaller subproblems of the same type, with a base case to stop the recursion."

**Explaining your approach**:
1. Identify the base case(s)
2. Define the recursive relationship
3. Verify progress toward base case
4. Analyze time/space complexity

**Common follow-ups**:
- "What's the time/space complexity?" → Analyze recursion tree
- "Can you optimize this?" → Suggest memoization or iteration
- "What about stack overflow?" → Discuss recursion depth limits
- "Can you make it iterative?" → Show equivalent loop

**Pro tips**:
- Always start with base case
- Draw recursion tree for complex problems
- Use helper function pattern for extra parameters
- Test base cases thoroughly
- Consider memoization for overlapping subproblems

---

## Recursion Tree Visualization

### Example: Sum Array [1, 2, 3, 4]

```
sum([1,2,3,4], 0)
  ↓
  1 + sum([1,2,3,4], 1)
        ↓
        2 + sum([1,2,3,4], 2)
              ↓
              3 + sum([1,2,3,4], 3)
                    ↓
                    4 + sum([1,2,3,4], 4)
                          ↓
                          0 (base case)
                    ↓
                    4 + 0 = 4
              ↓
              3 + 4 = 7
        ↓
        2 + 7 = 9
  ↓
  1 + 9 = 10
```

### Example: Fibonacci(5)

```
                                fib(5)
                            /            \
                      fib(4)              fib(3)
                    /      \             /      \
              fib(3)      fib(2)    fib(2)    fib(1)
             /     \      /    \    /    \
        fib(2) fib(1) fib(1) fib(0) fib(1) fib(0)
       /    \
   fib(1) fib(0)

Notice: Many repeated calculations! → Use memoization
```

---

## Comparison: Recursion Patterns

| Pattern | Recursive Calls | Example | Time | Space |
|---------|----------------|---------|------|-------|
| Linear | 1 per call | Sum array | O(n) | O(n) |
| Binary | 2 per call | Fibonacci | O(2^n) | O(n) |
| Divide & Conquer | 2 per call | Binary search | O(log n) | O(log n) |
| Tree | N per call | Tree traversal | O(n) | O(h) |
| Tail | 1 per call | Tail factorial | O(n) | O(n)* |

*O(1) with tail-call optimization (not in Python)

---

## Related Concepts

**Recursion relates to**:
- **Dynamic Programming**: Recursion + memoization = top-down DP
- **Backtracking**: Recursion to explore all possibilities
- **Divide and Conquer**: Recursive problem splitting
- **Tree/Graph Traversal**: Natural recursive structure
- **Call Stack**: Understanding how recursion uses memory

**Difference from iteration**:
- Recursion: Function calls itself
- Iteration: Loop repeats code
- Trade-off: Recursion cleaner but uses more space

---

*Common interview follow-up*: "Can you convert this to an iterative solution?"
→ Use explicit stack to simulate call stack, or rewrite with loops if possible.
