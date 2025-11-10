"""
LC 70 - Climbing Stairs
Difficulty: Easy
Topics: Dynamic Programming, Memoization, Math
LeetCode 75: Yes (Fundamental DP problem)

You are climbing a staircase. It takes n steps to reach the top.
Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

Example 1:
Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps

Example 2:
Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step

Constraints:
- 1 <= n <= 45

Interview Context:
- THE most fundamental DP problem - often first DP question asked
- Tests understanding of recurrence relations
- Demonstrates memoization vs tabulation vs space optimization
- Shows connection between DP and Fibonacci sequence
- Common follow-up: "What if you can climb k steps at a time?"
- Asked at: Google, Facebook, Amazon, Microsoft, Apple
"""


def climbStairs_recursive(n: int) -> int:
    """
    Approach 1: Pure Recursion (Brute Force)

    Time: O(2^n) - exponential! Each call branches into 2 calls
    Space: O(n) - recursion call stack depth

    Problem: Recomputes same subproblems many times (overlapping subproblems)

    Recurrence relation:
    - ways(n) = ways(n-1) + ways(n-2)
    - Base cases: ways(0) = 1, ways(1) = 1

    Intuition: To reach step n, you either:
    1. Come from step n-1 (climb 1 step)
    2. Come from step n-2 (climb 2 steps)

    This is TOO SLOW for n > 30 - exponential time!
    """
    # Base cases
    if n == 0:
        return 1  # One way to stay at ground (do nothing)
    if n == 1:
        return 1  # Only one way: climb 1 step

    # Recursive case: sum of two previous steps
    return climbStairs_recursive(n - 1) + climbStairs_recursive(n - 2)


def climbStairs_memoization(n: int, memo=None) -> int:
    """
    Approach 2: Top-Down DP (Memoization)

    Time: O(n) - compute each subproblem once
    Space: O(n) - memo dictionary + O(n) recursion stack = O(n)

    Key insight: Cache computed results to avoid recomputation

    This is the FIRST optimization - turns O(2^n) into O(n)!
    """
    # Initialize memo dictionary
    if memo is None:
        memo = {}

    # Base cases
    if n == 0 or n == 1:
        return 1

    # Check if already computed
    if n in memo:
        return memo[n]

    # Compute and store in memo
    memo[n] = climbStairs_memoization(n - 1, memo) + climbStairs_memoization(n - 2, memo)

    return memo[n]


def climbStairs_tabulation(n: int) -> int:
    """
    Approach 3: Bottom-Up DP (Tabulation)

    Time: O(n) - single loop through n
    Space: O(n) - dp array of size n+1

    Key insight: Build solution iteratively from bottom up

    Why better than memoization?
    - No recursion overhead
    - More intuitive for some people
    - Easier to optimize space (next approach)
    """
    # Base cases
    if n == 0 or n == 1:
        return 1

    # Initialize DP table
    dp = [0] * (n + 1)
    dp[0] = 1  # 1 way to reach step 0
    dp[1] = 1  # 1 way to reach step 1

    # Fill table bottom-up
    for i in range(2, n + 1):
        # Ways to reach step i = ways from (i-1) + ways from (i-2)
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def climbStairs(n: int) -> int:
    """
    Approach 4: Space-Optimized DP (BEST for interviews!)

    Time: O(n) - single loop
    Space: O(1) - only two variables!

    Key insight: We only need last two values, not entire array

    This is THE solution to memorize for interviews!
    - Optimal time and space
    - Clean and simple code
    - Shows understanding of space optimization
    """
    # Base cases
    if n == 0 or n == 1:
        return 1

    # Only track last two values
    prev2 = 1  # ways to reach step 0
    prev1 = 1  # ways to reach step 1

    # Compute iteratively
    for i in range(2, n + 1):
        current = prev1 + prev2  # ways to reach step i
        prev2 = prev1  # Shift window
        prev1 = current

    return prev1


def climbStairs_verbose(n: int) -> int:
    """
    Verbose version with detailed step-by-step logging.
    Shows the progression of the DP solution.
    """
    print("=" * 60)
    print(f"Climbing Stairs: n = {n}")
    print("=" * 60)

    if n == 0 or n == 1:
        print(f"Base case: n = {n}, return 1")
        return 1

    # Show all four approaches
    print("\n1️⃣  APPROACH 1: Pure Recursion (Exponential Time)")
    print("-" * 60)
    print(f"Recurrence: ways({n}) = ways({n-1}) + ways({n-2})")
    print("Warning: Too slow for n > 30!")

    # Don't actually run recursive version for large n
    if n <= 10:
        result1 = climbStairs_recursive(n)
        print(f"Result: {result1} ways")
    else:
        print("Skipped (too slow for n > 10)")

    print("\n2️⃣  APPROACH 2: Top-Down DP (Memoization)")
    print("-" * 60)
    memo = {}

    def climb_memo_verbose(k):
        """Recursive helper with logging."""
        if k == 0 or k == 1:
            print(f"  Base case: ways({k}) = 1")
            return 1

        if k in memo:
            print(f"  Cache hit: ways({k}) = {memo[k]}")
            return memo[k]

        print(f"  Computing: ways({k}) = ways({k-1}) + ways({k-2})")
        memo[k] = climb_memo_verbose(k - 1) + climb_memo_verbose(k - 2)
        print(f"  Stored: memo[{k}] = {memo[k]}")
        return memo[k]

    result2 = climb_memo_verbose(n)
    print(f"Result: {result2} ways")
    print(f"Memo cache: {memo}")

    print("\n3️⃣  APPROACH 3: Bottom-Up DP (Tabulation)")
    print("-" * 60)

    # Initialize table
    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1
    print(f"Initial: dp[0] = 1, dp[1] = 1")

    # Build table
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        print(f"  dp[{i}] = dp[{i-1}] + dp[{i-2}] = {dp[i-1]} + {dp[i-2]} = {dp[i]}")

    print(f"DP table: {dp}")
    print(f"Result: {dp[n]} ways")

    print("\n4️⃣  APPROACH 4: Space-Optimized DP (BEST!)")
    print("-" * 60)

    prev2 = 1  # ways to reach step 0
    prev1 = 1  # ways to reach step 1
    print(f"Initial: prev2 = {prev2}, prev1 = {prev1}")

    for i in range(2, n + 1):
        current = prev1 + prev2
        print(f"  Step {i}: current = {prev1} + {prev2} = {current}")
        print(f"  Shift: prev2 = {prev1}, prev1 = {current}")
        prev2 = prev1
        prev1 = current

    print(f"Result: {prev1} ways")

    print("\n" + "=" * 60)
    print("Complexity Comparison:")
    print("=" * 60)
    print("| Approach      | Time       | Space      | Practical? |")
    print("|---------------|------------|------------|------------|")
    print("| Recursive     | O(2^n)     | O(n)       | No! ❌     |")
    print("| Memoization   | O(n)       | O(n)       | Yes ✓      |")
    print("| Tabulation    | O(n)       | O(n)       | Yes ✓      |")
    print("| Optimized     | O(n)       | O(1)       | Best! ⭐   |")

    return prev1


def climbStairs_k_steps(n: int, k: int) -> int:
    """
    Follow-up: What if you can climb 1, 2, ..., k steps at a time?

    Time: O(n × k) - for each step, try k possibilities
    Space: O(n) - DP array

    Recurrence relation:
    ways(i) = ways(i-1) + ways(i-2) + ... + ways(i-k)

    This is a common interview follow-up!
    """
    if n == 0:
        return 1

    # Initialize DP table
    dp = [0] * (n + 1)
    dp[0] = 1

    # Fill table
    for i in range(1, n + 1):
        # Sum ways from all possible previous steps
        for step in range(1, min(i, k) + 1):
            dp[i] += dp[i - step]

    return dp[n]


def climbStairs_k_steps_optimized(n: int, k: int) -> int:
    """
    Space-optimized version for k-steps problem.

    Time: O(n × k)
    Space: O(k) - only keep last k values

    Key insight: Only need last k values, not entire array
    """
    if n == 0:
        return 1

    # Keep track of last k values in a sliding window
    dp = [0] * k
    dp[0] = 1  # 1 way to reach step 0

    for i in range(1, n + 1):
        new_ways = sum(dp)  # Sum all values in window
        dp.pop(0)  # Remove oldest value
        dp.append(new_ways)  # Add new value

    return dp[-1]


# Test cases
if __name__ == "__main__":
    print("Testing Climbing Stairs:")
    print("=" * 60)

    # Test 1: n = 2
    assert climbStairs(2) == 2
    print("✓ Test 1: n = 2 → 2 ways")

    # Test 2: n = 3
    assert climbStairs(3) == 3
    print("✓ Test 2: n = 3 → 3 ways")

    # Test 3: n = 1 (base case)
    assert climbStairs(1) == 1
    print("✓ Test 3: n = 1 → 1 way")

    # Test 4: n = 0 (base case)
    assert climbStairs(0) == 1
    print("✓ Test 4: n = 0 → 1 way")

    # Test 5: n = 5
    assert climbStairs(5) == 8
    print("✓ Test 5: n = 5 → 8 ways")

    # Test 6: n = 10
    assert climbStairs(10) == 89
    print("✓ Test 6: n = 10 → 89 ways")

    # Test 7: All approaches give same result
    n = 8
    assert climbStairs_recursive(n) == climbStairs_memoization(n) == climbStairs_tabulation(n) == climbStairs(n)
    print(f"✓ Test 7: All approaches agree for n = {n}")

    # Test 8: Large n (only optimized version)
    result = climbStairs(45)
    assert result == 1836311903
    print(f"✓ Test 8: n = 45 → {result} ways")

    # Test 9: k-steps variant (k=3)
    assert climbStairs_k_steps(4, 3) == 7
    print("✓ Test 9: n = 4, k = 3 → 7 ways")

    # Test 10: k-steps optimized matches standard
    assert climbStairs_k_steps(5, 3) == climbStairs_k_steps_optimized(5, 3)
    print("✓ Test 10: k-steps optimized matches standard")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    climbStairs_verbose(5)

    print("\n" + "=" * 60)
    print("Visual Representation for n = 4:")
    print("=" * 60)
    print("""
Step 0: ■ (ground)
        ↓
Step 1: ■ (1 way: [1])
        ↓↘
Step 2: ■ (2 ways: [1,1] or [2])
        ↓↘↘
Step 3: ■ (3 ways: [1,1,1] or [1,2] or [2,1])
        ↓↘↘↘
Step 4: ■ (5 ways: [1,1,1,1] or [1,1,2] or [1,2,1] or [2,1,1] or [2,2])

Pattern: This is the Fibonacci sequence!
- ways(0) = 1
- ways(1) = 1
- ways(2) = 2 = ways(1) + ways(0)
- ways(3) = 3 = ways(2) + ways(1)
- ways(4) = 5 = ways(3) + ways(2)
    """)

    print("=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Recurrence Relation:")
    print("   ways(n) = ways(n-1) + ways(n-2)")
    print("   This is exactly the Fibonacci recurrence!")
    print()
    print("2. Why It Works:")
    print("   To reach step n, you must come from either:")
    print("   • Step n-1 (then climb 1 step)")
    print("   • Step n-2 (then climb 2 steps)")
    print("   Total ways = ways from n-1 + ways from n-2")
    print()
    print("3. Base Cases:")
    print("   • ways(0) = 1 (one way to stay at ground)")
    print("   • ways(1) = 1 (only [1])")
    print("   Some people use ways(2) = 2 as base case too")
    print()
    print("4. Space Optimization:")
    print("   dp[i] only depends on dp[i-1] and dp[i-2]")
    print("   → Don't need entire array!")
    print("   → Only keep two variables (prev1, prev2)")
    print("   → O(n) space → O(1) space ✨")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Mistake 1: Forgetting base cases")
    print("   Must handle n = 0 and n = 1 explicitly")
    print()
    print("❌ Mistake 2: Off-by-one in loop")
    print("   Loop should be: for i in range(2, n + 1)")
    print("   Not: for i in range(2, n) → misses last step!")
    print()
    print("❌ Mistake 3: Wrong initialization")
    print("   dp[0] = 1, dp[1] = 1 (not dp[1] = 0!)")
    print()
    print("❌ Mistake 4: Using pure recursion")
    print("   O(2^n) time - will timeout for n > 30")
    print("   Always use memoization or tabulation")
    print()
    print("❌ Mistake 5: Not showing space optimization")
    print("   Interviewers want to see O(1) space solution")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("1. Start with Recursive Solution:")
    print("   • Draw the recursion tree for small n")
    print("   • Identify overlapping subproblems")
    print("   • Mention exponential time complexity")
    print()
    print("2. Optimize to Memoization:")
    print("   • Add memo dictionary to cache results")
    print("   • Reduces time from O(2^n) to O(n)")
    print()
    print("3. Convert to Tabulation:")
    print("   • Show bottom-up DP table")
    print("   • Easier to reason about for some people")
    print()
    print("4. Optimize Space:")
    print("   • This is what makes you stand out!")
    print("   • Show you only need two variables")
    print("   • Reduces space from O(n) to O(1)")
    print()
    print("5. Discuss Follow-ups:")
    print("   • What if k steps? (Generalizes to k)")
    print("   • What if stairs have weights? (Weighted DP)")
    print("   • What if you can skip stairs? (Different recurrence)")

    print("\n" + "=" * 60)
    print("Why This Problem Is Important:")
    print("=" * 60)
    print("✓ Simplest DP problem - teaches core concepts")
    print("✓ Shows progression: recursion → memoization → tabulation → optimization")
    print("✓ Connects DP to Fibonacci (famous sequence)")
    print("✓ Tests understanding of overlapping subproblems")
    print("✓ Tests understanding of optimal substructure")
    print("✓ Easy to extend to variations (k-steps, weighted, etc.)")
    print("✓ Shows importance of space optimization")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q1: What if you can climb k steps at a time?")
    print("A: Recurrence becomes: ways(n) = Σ ways(n-i) for i=1 to k")
    print("   Time: O(n×k), Space: O(n) or O(k) if optimized")
    print()
    print("Q2: What if stairs have different costs and you want minimum cost?")
    print("A: LC 746 - Min Cost Climbing Stairs")
    print("   dp[i] = cost[i] + min(dp[i-1], dp[i-2])")
    print()
    print("Q3: What if you want to count distinct ways with specific patterns?")
    print("A: Add constraints to recurrence relation")
    print("   E.g., no two consecutive 2-steps → more complex DP")
    print()
    print("Q4: Can you find the actual paths, not just count?")
    print("A: Use backtracking or store parent pointers in DP")
    print("   Space becomes O(n) for paths")
    print()
    print("Q5: What's the mathematical formula (no DP)?")
    print("A: ways(n) = Fibonacci(n+1)")
    print("   Can use matrix exponentiation for O(log n) time!")

    print("\n" + "=" * 60)
    print("Related LeetCode Problems:")
    print("=" * 60)
    print("• LC 509: Fibonacci Number (exact same recurrence)")
    print("• LC 746: Min Cost Climbing Stairs (weighted version)")
    print("• LC 91: Decode Ways (similar DP pattern)")
    print("• LC 198: House Robber (similar recurrence)")
    print("• LC 1137: N-th Tribonacci Number (3 previous values)")
    print("• LC 2466: Count Ways To Build Good Strings (similar pattern)")

    print("\n" + "=" * 60)
    print("Time Complexity Deep Dive:")
    print("=" * 60)
    print("Pure Recursion Tree for n=5:")
    print("""
                    climb(5)
                   /        \\
              climb(4)      climb(3)
              /      \\       /      \\
         climb(3) climb(2) climb(2) climb(1)
         /    \\    /    \\   /    \\
    climb(2)...  ...    ...  ...  ...

Total nodes ≈ 2^n → O(2^n) time!
Many duplicate computations (see climb(2) appears multiple times)
""")
    print("With Memoization:")
    print("  Each unique subproblem computed once")
    print("  Subproblems: climb(0), climb(1), ..., climb(n)")
    print("  Total: n+1 subproblems")
    print("  Each takes O(1) with memo")
    print("  → O(n) time! 🚀")

    print("\n" + "=" * 60)
    print("Space Complexity Deep Dive:")
    print("=" * 60)
    print("Memoization:")
    print("  • Recursion stack: O(n) depth")
    print("  • Memo dictionary: O(n) entries")
    print("  • Total: O(n) + O(n) = O(n)")
    print()
    print("Tabulation:")
    print("  • DP array: O(n) space")
    print("  • No recursion: O(1) stack")
    print("  • Total: O(n)")
    print()
    print("Space-Optimized:")
    print("  • Only 2 variables: O(1) space!")
    print("  • This is the key optimization")
    print("  • Works because dp[i] only needs dp[i-1] and dp[i-2]")

    print("\n" + "=" * 60)
    print("Pattern Recognition:")
    print("=" * 60)
    print("This problem teaches the 1D DP pattern:")
    print("1. State: dp[i] = answer for step i")
    print("2. Transition: dp[i] depends on fixed number of previous states")
    print("3. Base cases: dp[0], dp[1], ...")
    print("4. Final answer: dp[n]")
    print()
    print("This pattern applies to:")
    print("• Fibonacci sequence")
    print("• House Robber")
    print("• Decode Ways")
    print("• Jump Games")
    print("• Many other 1D DP problems!")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
