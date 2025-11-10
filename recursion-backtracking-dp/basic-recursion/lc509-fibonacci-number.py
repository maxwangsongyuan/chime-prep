"""
LC 509 - Fibonacci Number
Difficulty: Easy
Topics: Recursion, Dynamic Programming, Memoization
LeetCode 75: No (but fundamental recursion practice)

The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence,
such that each number is the sum of the two preceding ones, starting from 0 and 1.

That is: F(0) = 0, F(1) = 1, F(n) = F(n - 1) + F(n - 2) for n > 1.

Given n, calculate F(n).

Example 1:
Input: n = 2
Output: 1
Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1

Example 2:
Input: n = 3
Output: 2
Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2

Example 3:
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3

Constraints:
- 0 <= n <= 30

Interview Context:
- Perfect problem to demonstrate recursion vs memoization vs iteration trade-offs
- Shows exponential vs linear time complexity
- Common warm-up question to test understanding of recursion fundamentals
- Often followed by "can you optimize it?" question
- Foundation for understanding dynamic programming
"""


def fib_naive(n: int) -> int:
    """
    Naive recursive solution - DO NOT USE in production!

    Time: O(2^n) - exponential! Each call branches into 2 more calls
    Space: O(n) - maximum recursion depth

    Approach:
    - Direct translation of mathematical definition
    - Base cases: F(0) = 0, F(1) = 1
    - Recursive case: F(n) = F(n-1) + F(n-2)

    Problem: Massive redundant computation!
    F(5) calls F(4) and F(3)
    F(4) calls F(3) and F(2)
    F(3) is computed twice! And it gets exponentially worse...
    """
    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1

    # Recursive case - direct from definition
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n: int, memo: dict = None) -> int:
    """
    Memoized recursion - MUCH better!

    Time: O(n) - compute each value exactly once
    Space: O(n) - memo dict + recursion stack

    Approach:
    - Same recursive structure as naive
    - Cache computed values in dictionary
    - Check cache before computing

    Key insight: Eliminate redundant computation by remembering results!
    This transforms exponential to linear time.
    """
    # Initialize memo on first call
    if memo is None:
        memo = {}

    # Check if already computed
    if n in memo:
        return memo[n]

    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1

    # Compute and cache
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_lru_cache(n: int) -> int:
    """
    Using Python's built-in LRU cache decorator.

    Time: O(n) - same as manual memoization
    Space: O(n) - cache + recursion stack

    Approach:
    - @lru_cache decorator automatically handles memoization
    - Cleaner code than manual memo parameter
    - Python's standard way to memoize recursive functions
    """
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def helper(n):
        if n == 0:
            return 0
        if n == 1:
            return 1
        return helper(n - 1) + helper(n - 2)

    return helper(n)


def fib_iterative(n: int) -> int:
    """
    Iterative bottom-up solution.

    Time: O(n) - single loop
    Space: O(1) - only two variables!

    Approach:
    - Build up from base cases
    - Only keep track of last two values
    - No recursion stack needed

    Best solution for production code:
    - Same time as memoization
    - Better space (no stack or cache)
    - No risk of stack overflow
    """
    # Base cases
    if n == 0:
        return 0
    if n == 1:
        return 1

    # Build up from F(0) and F(1)
    prev2 = 0  # F(0)
    prev1 = 1  # F(1)

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1


def fib_verbose(n: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    Shows recursion tree and memoization in action.
    """
    call_count = [0]  # Use list to allow modification in nested function
    memo = {}

    def helper(n, depth=0):
        call_count[0] += 1
        indent = "  " * depth

        print(f"{indent}Call #{call_count[0]}: fib({n})")

        # Check cache
        if n in memo:
            print(f"{indent}  → Found in cache: {memo[n]}")
            return memo[n]

        # Base cases
        if n == 0:
            print(f"{indent}  → Base case: F(0) = 0")
            return 0
        if n == 1:
            print(f"{indent}  → Base case: F(1) = 1")
            return 1

        # Recursive calls
        print(f"{indent}  → Computing: F({n}) = F({n-1}) + F({n-2})")

        print(f"{indent}  → Calling F({n-1})...")
        left = helper(n - 1, depth + 1)

        print(f"{indent}  → Calling F({n-2})...")
        right = helper(n - 2, depth + 1)

        result = left + right
        memo[n] = result

        print(f"{indent}  → F({n}) = {left} + {right} = {result}")
        print(f"{indent}  → Cached F({n}) = {result}")

        return result

    print("=" * 60)
    print(f"Computing Fibonacci F({n}) with Memoization")
    print("=" * 60)

    result = helper(n)

    print("\n" + "=" * 60)
    print(f"Final result: F({n}) = {result}")
    print(f"Total function calls: {call_count[0]}")
    print("=" * 60)

    return result


def fib_visualize_tree(n: int) -> int:
    """
    Visualize the recursion tree for naive Fibonacci.
    WARNING: Only use for small n (n <= 6)!
    """
    def helper(n, prefix="", is_tail=True):
        connector = "└── " if is_tail else "├── "
        print(f"{prefix}{connector}F({n})")

        if n <= 1:
            result = n
            print(f"{prefix}{'    ' if is_tail else '│   '}    = {result}")
            return result

        extension = "    " if is_tail else "│   "

        left = helper(n - 1, prefix + extension, False)
        right = helper(n - 2, prefix + extension, True)

        result = left + right
        print(f"{prefix}{extension}    = {result}")
        return result

    print("=" * 60)
    print(f"Recursion Tree for F({n}) - Naive Approach")
    print("=" * 60)
    print("Notice the redundant computation of same values!")
    print()

    result = helper(n)

    print("\n" + "=" * 60)
    print(f"Result: F({n}) = {result}")
    print("=" * 60)

    return result


# Test cases
if __name__ == "__main__":
    print("Testing Fibonacci Number Solutions:")
    print("=" * 60)

    # Test 1: Small values
    assert fib_naive(2) == 1
    assert fib_memo(2) == 1
    assert fib_iterative(2) == 1
    print("✓ Test 1: F(2) = 1")

    # Test 2: F(3)
    assert fib_naive(3) == 2
    assert fib_memo(3) == 2
    assert fib_iterative(3) == 2
    print("✓ Test 2: F(3) = 2")

    # Test 3: F(4)
    assert fib_naive(4) == 3
    assert fib_memo(4) == 3
    assert fib_iterative(4) == 3
    print("✓ Test 3: F(4) = 3")

    # Test 4: Base case F(0)
    assert fib_naive(0) == 0
    assert fib_memo(0) == 0
    assert fib_iterative(0) == 0
    print("✓ Test 4: F(0) = 0 (base case)")

    # Test 5: Base case F(1)
    assert fib_naive(1) == 1
    assert fib_memo(1) == 1
    assert fib_iterative(1) == 1
    print("✓ Test 5: F(1) = 1 (base case)")

    # Test 6: Larger value (naive would be too slow!)
    assert fib_memo(10) == 55
    assert fib_iterative(10) == 55
    print("✓ Test 6: F(10) = 55")

    # Test 7: Even larger
    assert fib_memo(20) == 6765
    assert fib_iterative(20) == 6765
    print("✓ Test 7: F(20) = 6765")

    # Test 8: LRU cache version
    assert fib_lru_cache(10) == 55
    print("✓ Test 8: LRU cache F(10) = 55")

    # Test 9: Maximum constraint
    assert fib_memo(30) == 832040
    assert fib_iterative(30) == 832040
    print("✓ Test 9: F(30) = 832040 (max constraint)")

    # Visual demonstrations
    print("\n" + "=" * 60)
    print("DEMONSTRATION: Recursion Tree Visualization")
    print("=" * 60)
    fib_visualize_tree(5)

    print("\n" + "=" * 60)
    print("DEMONSTRATION: Memoization Walkthrough")
    print("=" * 60)
    fib_verbose(6)

    print("\n" + "=" * 60)
    print("Performance Comparison")
    print("=" * 60)

    import time

    # Compare naive vs memoized for small n
    n = 20

    print(f"\nComputing F({n}):")
    print("-" * 60)

    # Memoized
    start = time.time()
    result_memo = fib_memo(n)
    time_memo = time.time() - start
    print(f"Memoized:  {result_memo:>10} in {time_memo*1000:>8.4f}ms")

    # Iterative
    start = time.time()
    result_iter = fib_iterative(n)
    time_iter = time.time() - start
    print(f"Iterative: {result_iter:>10} in {time_iter*1000:>8.4f}ms")

    # Naive (only for small values!)
    if n <= 15:
        start = time.time()
        result_naive = fib_naive(n)
        time_naive = time.time() - start
        print(f"Naive:     {result_naive:>10} in {time_naive*1000:>8.4f}ms")
        print(f"\nNaive is {time_naive/time_memo:.1f}x slower than memoized!")
    else:
        print(f"Naive:     (skipped - would take too long!)")

    print("\n" + "=" * 60)
    print("Complexity Analysis")
    print("=" * 60)
    print("Naive Recursion:")
    print("  Time:  O(2^n) - exponential!")
    print("  Space: O(n) - recursion stack depth")
    print("  Why so slow? Massive redundant computation.")
    print("  Example: F(5) calls F(3) twice, F(2) three times, F(1) five times!")
    print()
    print("Memoized Recursion:")
    print("  Time:  O(n) - compute each value once")
    print("  Space: O(n) - memo dict + recursion stack")
    print("  Key: Cache eliminates redundant computation")
    print()
    print("Iterative (Bottom-up):")
    print("  Time:  O(n) - single loop")
    print("  Space: O(1) - only two variables")
    print("  Best for production: same time, less space, no stack overflow risk")

    print("\n" + "=" * 60)
    print("Recursion Call Count Comparison")
    print("=" * 60)

    def count_calls_naive(n):
        count = [0]
        def helper(n):
            count[0] += 1
            if n <= 1:
                return n
            return helper(n-1) + helper(n-2)
        helper(n)
        return count[0]

    def count_calls_memo(n):
        count = [0]
        memo = {}
        def helper(n):
            count[0] += 1
            if n in memo:
                return memo[n]
            if n <= 1:
                return n
            memo[n] = helper(n-1) + helper(n-2)
            return memo[n]
        helper(n)
        return count[0]

    print("n  | Naive Calls | Memoized Calls | Ratio")
    print("---|-------------|----------------|-------")
    for n in [5, 10, 15, 20]:
        naive_calls = count_calls_naive(n)
        memo_calls = count_calls_memo(n)
        ratio = naive_calls / memo_calls
        print(f"{n:2} | {naive_calls:11} | {memo_calls:14} | {ratio:5.1f}x")

    print("\nNotice: Naive grows exponentially, memoized grows linearly!")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights")
    print("=" * 60)
    print("1. Overlapping Subproblems:")
    print("   - Same F(k) computed multiple times in naive recursion")
    print("   - This is THE signal to use memoization or DP")
    print()
    print("2. Optimal Substructure:")
    print("   - F(n) solution contains solutions to F(n-1) and F(n-2)")
    print("   - Can build optimal solution from optimal subproblem solutions")
    print()
    print("3. Top-down vs Bottom-up:")
    print("   - Top-down (memoization): Start from F(n), recurse down to base cases")
    print("   - Bottom-up (iteration): Start from F(0), F(1), build up to F(n)")
    print("   - Both O(n) time, but bottom-up has better O(1) space")
    print()
    print("4. When to Use Each:")
    print("   - Naive: Never in production! Only for learning/demonstrations")
    print("   - Memoized: When recursion is more natural to express problem")
    print("   - Iterative: When you want best space efficiency")

    print("\n" + "=" * 60)
    print("Common Mistakes")
    print("=" * 60)
    print("❌ Using naive recursion for n > 20 → takes forever!")
    print("✓ Always use memoization or iteration for Fibonacci")
    print()
    print("❌ Forgetting to initialize memo dict")
    print("✓ Check if memo is None, create new dict")
    print()
    print("❌ Not checking cache before recursive calls")
    print("✓ Always check 'if n in memo' first")
    print()
    print("❌ Initializing memo as default parameter memo={}")
    print("✓ Use memo=None, then if memo is None: memo = {}")
    print("   Why? Default dict is shared across calls!")
    print()
    print("❌ Forgetting base cases")
    print("✓ Always handle F(0) = 0 and F(1) = 1")
    print()
    print("❌ Off-by-one errors in loop range")
    print("✓ Use range(2, n+1) to compute F(2) through F(n)")

    print("\n" + "=" * 60)
    print("Interview Tips")
    print("=" * 60)
    print("• Always start by clarifying if n can be negative (usually no)")
    print("• Mention the trade-offs of each approach")
    print("• Draw the recursion tree to show redundant computation")
    print("• Explain why memoization transforms O(2^n) to O(n)")
    print("• Discuss when you'd use recursion vs iteration")
    print("• Point out that iterative has O(1) space advantage")
    print("• Mention that this is foundation for dynamic programming")
    print("• Be ready to code all three versions (naive, memo, iterative)")

    print("\n" + "=" * 60)
    print("Follow-up Questions")
    print("=" * 60)
    print("Q: Can you do it in O(1) space?")
    print("A: Yes! Iterative solution only needs two variables (prev1, prev2).")
    print()
    print("Q: What about very large n (n > 10^6)?")
    print("A: Use iterative to avoid stack overflow. Or matrix exponentiation for O(log n)!")
    print()
    print("Q: How would you handle negative n?")
    print("A: Could extend: F(-n) = (-1)^(n+1) * F(n). Or just return error.")
    print()
    print("Q: Can you compute F(n) mod m?")
    print("A: Yes, apply modulo at each step to prevent overflow:")
    print("   F(n) = (F(n-1) + F(n-2)) % m")
    print()
    print("Q: What if we need Fibonacci of multiple numbers?")
    print("A: Precompute all values up to max(n) once, then O(1) lookup.")
    print()
    print("Q: How to compute in O(log n) time?")
    print("A: Matrix exponentiation! Advanced technique.")
    print("   [[F(n+1), F(n)], [F(n), F(n-1)]] = [[1,1],[1,0]]^n")

    print("\n" + "=" * 60)
    print("Related Problems")
    print("=" * 60)
    print("• LC 70: Climbing Stairs (identical to Fibonacci!)")
    print("• LC 746: Min Cost Climbing Stairs (Fibonacci + costs)")
    print("• LC 1137: N-th Tribonacci Number (F(n) = F(n-1) + F(n-2) + F(n-3))")
    print("• LC 1646: Get Maximum in Generated Array (Fibonacci variant)")
    print("• LC 842: Split Array into Fibonacci Sequence (parsing + Fibonacci)")

    print("\n" + "=" * 60)
    print("Why This Problem Matters")
    print("=" * 60)
    print("✓ Perfect example of when to use memoization")
    print("✓ Shows exponential → linear optimization")
    print("✓ Foundation for dynamic programming")
    print("✓ Teaches recursion tree analysis")
    print("✓ Common warm-up in interviews")
    print("✓ Many DP problems reduce to Fibonacci-like recurrence")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
