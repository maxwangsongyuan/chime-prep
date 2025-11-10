"""
Dynamic Programming Template - Practice File

TODO: Implement dynamic programming algorithms
- 1D DP problems (Fibonacci, Climbing Stairs, House Robber)
- 2D DP problems (Unique Paths, Longest Common Subsequence)
- Knapsack problems (0/1 Knapsack, Coin Change)
- Subsequence problems (Longest Increasing Subsequence)
- State Machine DP (Stock problems)
"""


def fib_memoization(n, memo=None):
    """
    Fibonacci using memoization (top-down DP).

    Args:
        n: nth Fibonacci number to calculate
        memo: cache dictionary

    Returns:
        nth Fibonacci number
    """
    # TODO: Initialize memo if None
    #     if memo is None:
    #         memo = {}

    # TODO: Base cases
    #     if n <= 1:
    #         return n

    # TODO: Check if already computed
    #     if n in memo:
    #         return memo[n]

    # TODO: Compute and store in memo
    #     memo[n] = fib_memoization(n-1, memo) + fib_memoization(n-2, memo)
    #     return memo[n]

    pass


def fib_tabulation(n):
    """
    Fibonacci using tabulation (bottom-up DP).

    Args:
        n: nth Fibonacci number to calculate

    Returns:
        nth Fibonacci number
    """
    # TODO: Base cases
    #     if n <= 1:
    #         return n

    # TODO: Initialize DP table
    #     dp = [0] * (n + 1)
    #     dp[0], dp[1] = 0, 1

    # TODO: Fill table bottom-up
    #     for i in range(2, n + 1):
    #         dp[i] = dp[i-1] + dp[i-2]

    # TODO: Return final answer
    #     return dp[n]

    pass


def fib_space_optimized(n):
    """
    Fibonacci with O(1) space optimization.

    Args:
        n: nth Fibonacci number to calculate

    Returns:
        nth Fibonacci number
    """
    # TODO: Base cases
    #     if n <= 1:
    #         return n

    # TODO: Only keep track of last two values
    #     prev2, prev1 = 0, 1

    # TODO: Compute iteratively
    #     for i in range(2, n + 1):
    #         current = prev1 + prev2
    #         prev2 = prev1
    #         prev1 = current

    # TODO: Return result
    #     return prev1

    pass


def climb_stairs(n):
    """
    Climbing Stairs - LC 70 (Easy).
    You can climb 1 or 2 steps at a time.

    Args:
        n: number of steps

    Returns:
        number of ways to reach top
    """
    # TODO: Base cases
    #     if n <= 1:
    #         return 1

    # TODO: Initialize DP table
    #     dp = [0] * (n + 1)
    #     dp[0], dp[1] = 1, 1

    # TODO: Fill table (same as Fibonacci!)
    #     for i in range(2, n + 1):
    #         dp[i] = dp[i-1] + dp[i-2]

    # TODO: Return result
    #     return dp[n]

    pass


def climb_stairs_optimized(n):
    """
    Climbing Stairs with O(1) space.

    Args:
        n: number of steps

    Returns:
        number of ways to reach top
    """
    # TODO: Base cases
    #     if n <= 1:
    #         return 1

    # TODO: Only keep track of last two values
    #     prev2, prev1 = 1, 1

    # TODO: Compute iteratively
    #     for i in range(2, n + 1):
    #         current = prev1 + prev2
    #         prev2 = prev1
    #         prev1 = current

    # TODO: Return result
    #     return prev1

    pass


def house_robber(nums):
    """
    House Robber - LC 198 (Medium).
    Can't rob two adjacent houses.

    Args:
        nums: list of money in each house

    Returns:
        maximum money that can be robbed
    """
    # TODO: Handle edge cases
    #     if not nums:
    #         return 0
    #     if len(nums) == 1:
    #         return nums[0]

    # TODO: Initialize DP table
    #     # dp[i] = max money robbing houses 0..i
    #     dp = [0] * len(nums)
    #     dp[0] = nums[0]
    #     dp[1] = max(nums[0], nums[1])

    # TODO: Fill table
    #     for i in range(2, len(nums)):
    #         # Either rob current + i-2, or skip current (i-1)
    #         dp[i] = max(dp[i-1], dp[i-2] + nums[i])

    # TODO: Return result
    #     return dp[-1]

    pass


def house_robber_optimized(nums):
    """
    House Robber with O(1) space.

    Args:
        nums: list of money in each house

    Returns:
        maximum money that can be robbed
    """
    # TODO: Handle edge cases
    #     if not nums:
    #         return 0
    #     if len(nums) == 1:
    #         return nums[0]

    # TODO: Only keep track of last two values
    #     prev2, prev1 = nums[0], max(nums[0], nums[1])

    # TODO: Compute iteratively
    #     for i in range(2, len(nums)):
    #         current = max(prev1, prev2 + nums[i])
    #         prev2 = prev1
    #         prev1 = current

    # TODO: Return result
    #     return prev1

    pass


def unique_paths(m, n):
    """
    Unique Paths - LC 62 (Medium).
    Grid m x n, can only move right or down.

    Args:
        m: number of rows
        n: number of columns

    Returns:
        number of unique paths from top-left to bottom-right
    """
    # TODO: Initialize 2D DP table
    #     dp = [[0] * n for _ in range(m)]

    # TODO: Base cases - first row and column
    #     for i in range(m):
    #         dp[i][0] = 1
    #     for j in range(n):
    #         dp[0][j] = 1

    # TODO: Fill table
    #     for i in range(1, m):
    #         for j in range(1, n):
    #             # Can come from top or left
    #             dp[i][j] = dp[i-1][j] + dp[i][j-1]

    # TODO: Return result
    #     return dp[m-1][n-1]

    pass


def unique_paths_optimized(m, n):
    """
    Unique Paths with O(n) space optimization.

    Args:
        m: number of rows
        n: number of columns

    Returns:
        number of unique paths
    """
    # TODO: Use 1D array (only need previous row)
    #     dp = [1] * n

    # TODO: Fill table row by row
    #     for i in range(1, m):
    #         for j in range(1, n):
    #             # dp[j] = dp[j] (from top) + dp[j-1] (from left)
    #             dp[j] += dp[j-1]

    # TODO: Return result
    #     return dp[n-1]

    pass


def longest_common_subsequence(text1, text2):
    """
    Longest Common Subsequence - LC 1143 (Medium).

    Args:
        text1: first string
        text2: second string

    Returns:
        length of longest common subsequence
    """
    # TODO: Initialize 2D DP table
    #     m, n = len(text1), len(text2)
    #     dp = [[0] * (n + 1) for _ in range(m + 1)]

    # TODO: Fill table
    #     for i in range(1, m + 1):
    #         for j in range(1, n + 1):
    #             if text1[i-1] == text2[j-1]:
    #                 # Characters match, extend previous LCS
    #                 dp[i][j] = dp[i-1][j-1] + 1
    #             else:
    #                 # Take max of skipping either character
    #                 dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # TODO: Return result
    #     return dp[m][n]

    pass


def coin_change(coins, amount):
    """
    Coin Change - LC 322 (Medium).
    Find minimum coins needed to make amount.

    Args:
        coins: list of coin denominations
        amount: target amount

    Returns:
        minimum number of coins needed, or -1 if impossible
    """
    # TODO: Initialize DP table with infinity
    #     dp = [float('inf')] * (amount + 1)
    #     dp[0] = 0  # Base case: 0 coins for amount 0

    # TODO: Fill table
    #     for i in range(1, amount + 1):
    #         for coin in coins:
    #             if coin <= i:
    #                 # Try using this coin
    #                 dp[i] = min(dp[i], dp[i - coin] + 1)

    # TODO: Return result
    #     return dp[amount] if dp[amount] != float('inf') else -1

    pass


def coin_change_2(coins, amount):
    """
    Coin Change II - LC 518 (Medium).
    Count number of ways to make amount (Unbounded Knapsack).

    Args:
        coins: list of coin denominations
        amount: target amount

    Returns:
        number of combinations to make amount
    """
    # TODO: Initialize DP table
    #     dp = [0] * (amount + 1)
    #     dp[0] = 1  # Base case: 1 way to make 0 (use no coins)

    # TODO: Fill table - iterate coins first (avoid duplicates)
    #     for coin in coins:
    #         for i in range(coin, amount + 1):
    #             # Add ways from using this coin
    #             dp[i] += dp[i - coin]

    # TODO: Return result
    #     return dp[amount]

    pass


def knapsack_01(weights, values, capacity):
    """
    0/1 Knapsack - can use each item at most once.

    Args:
        weights: list of item weights
        values: list of item values
        capacity: knapsack capacity

    Returns:
        maximum value that can be obtained
    """
    # TODO: Initialize 2D DP table
    #     n = len(weights)
    #     dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # TODO: Fill table
    #     for i in range(1, n + 1):
    #         for w in range(capacity + 1):
    #             # Option 1: Don't take item i-1
    #             dp[i][w] = dp[i-1][w]
    #
    #             # Option 2: Take item i-1 (if it fits)
    #             if weights[i-1] <= w:
    #                 dp[i][w] = max(dp[i][w],
    #                               dp[i-1][w - weights[i-1]] + values[i-1])

    # TODO: Return result
    #     return dp[n][capacity]

    pass


def knapsack_01_optimized(weights, values, capacity):
    """
    0/1 Knapsack with O(capacity) space.

    Args:
        weights: list of item weights
        values: list of item values
        capacity: knapsack capacity

    Returns:
        maximum value that can be obtained
    """
    # TODO: Initialize 1D DP array
    #     dp = [0] * (capacity + 1)

    # TODO: Fill table - MUST iterate backwards!
    #     for i in range(len(weights)):
    #         # Iterate backwards to avoid using updated values
    #         for w in range(capacity, weights[i] - 1, -1):
    #             dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    # TODO: Return result
    #     return dp[capacity]

    pass


def longest_increasing_subsequence(nums):
    """
    Longest Increasing Subsequence - LC 300 (Medium).

    Args:
        nums: list of integers

    Returns:
        length of longest increasing subsequence
    """
    # TODO: Handle edge cases
    #     if not nums:
    #         return 0

    # TODO: Initialize DP table
    #     # dp[i] = length of LIS ending at index i
    #     dp = [1] * len(nums)

    # TODO: Fill table
    #     for i in range(1, len(nums)):
    #         for j in range(i):
    #             if nums[j] < nums[i]:
    #                 # Can extend LIS ending at j
    #                 dp[i] = max(dp[i], dp[j] + 1)

    # TODO: Return maximum length
    #     return max(dp)

    pass


def max_subarray_sum(nums):
    """
    Maximum Subarray Sum - LC 53 (Medium) - Kadane's Algorithm.

    Args:
        nums: list of integers

    Returns:
        maximum sum of contiguous subarray
    """
    # TODO: Initialize variables
    #     current_max = global_max = nums[0]

    # TODO: Iterate through array
    #     for i in range(1, len(nums)):
    #         # Either extend current subarray or start new one
    #         current_max = max(nums[i], current_max + nums[i])
    #         global_max = max(global_max, current_max)

    # TODO: Return result
    #     return global_max

    pass


def max_product_subarray(nums):
    """
    Maximum Product Subarray - LC 152 (Medium).
    Need to track both max and min (negative × negative = positive).

    Args:
        nums: list of integers

    Returns:
        maximum product of contiguous subarray
    """
    # TODO: Initialize variables
    #     if not nums:
    #         return 0
    #
    #     max_prod = min_prod = result = nums[0]

    # TODO: Iterate through array
    #     for i in range(1, len(nums)):
    #         num = nums[i]
    #
    #         # Need to consider all three options
    #         candidates = (num, max_prod * num, min_prod * num)
    #
    #         max_prod = max(candidates)
    #         min_prod = min(candidates)
    #
    #         result = max(result, max_prod)

    # TODO: Return result
    #     return result

    pass


def word_break(s, word_dict):
    """
    Word Break - LC 139 (Medium).

    Args:
        s: string to break
        word_dict: list of valid words

    Returns:
        True if s can be segmented into words from dictionary
    """
    # TODO: Initialize DP table
    #     word_set = set(word_dict)
    #     dp = [False] * (len(s) + 1)
    #     dp[0] = True  # Empty string can be segmented

    # TODO: Fill table
    #     for i in range(1, len(s) + 1):
    #         for j in range(i):
    #             # Check if s[0:j] can be segmented AND s[j:i] is a word
    #             if dp[j] and s[j:i] in word_set:
    #                 dp[i] = True
    #                 break

    # TODO: Return result
    #     return dp[len(s)]

    pass


def edit_distance(word1, word2):
    """
    Edit Distance - LC 72 (Medium).
    Minimum operations (insert, delete, replace) to convert word1 to word2.

    Args:
        word1: first string
        word2: second string

    Returns:
        minimum edit distance
    """
    # TODO: Initialize 2D DP table
    #     m, n = len(word1), len(word2)
    #     dp = [[0] * (n + 1) for _ in range(m + 1)]

    # TODO: Base cases - converting to/from empty string
    #     for i in range(m + 1):
    #         dp[i][0] = i  # Delete all characters
    #     for j in range(n + 1):
    #         dp[0][j] = j  # Insert all characters

    # TODO: Fill table
    #     for i in range(1, m + 1):
    #         for j in range(1, n + 1):
    #             if word1[i-1] == word2[j-1]:
    #                 # Characters match, no operation needed
    #                 dp[i][j] = dp[i-1][j-1]
    #             else:
    #                 # Take minimum of insert, delete, replace
    #                 dp[i][j] = 1 + min(
    #                     dp[i][j-1],    # Insert
    #                     dp[i-1][j],    # Delete
    #                     dp[i-1][j-1]   # Replace
    #                 )

    # TODO: Return result
    #     return dp[m][n]

    pass


def max_profit_one_transaction(prices):
    """
    Best Time to Buy and Sell Stock - LC 121 (Easy).
    At most one transaction.

    Args:
        prices: list of stock prices

    Returns:
        maximum profit
    """
    # TODO: Track minimum price and maximum profit
    #     if not prices:
    #         return 0
    #
    #     min_price = float('inf')
    #     max_profit = 0

    # TODO: Iterate through prices
    #     for price in prices:
    #         min_price = min(min_price, price)
    #         max_profit = max(max_profit, price - min_price)

    # TODO: Return result
    #     return max_profit

    pass


def max_profit_unlimited_transactions(prices):
    """
    Best Time to Buy and Sell Stock II - LC 122 (Medium).
    Unlimited transactions.

    Args:
        prices: list of stock prices

    Returns:
        maximum profit
    """
    # TODO: Sum up all positive differences
    #     profit = 0
    #     for i in range(1, len(prices)):
    #         if prices[i] > prices[i-1]:
    #             profit += prices[i] - prices[i-1]

    # TODO: Return result
    #     return profit

    pass


def max_profit_two_transactions(prices):
    """
    Best Time to Buy and Sell Stock III - LC 123 (Hard).
    At most two transactions (State Machine DP).

    Args:
        prices: list of stock prices

    Returns:
        maximum profit
    """
    # TODO: Initialize states
    #     if not prices:
    #         return 0
    #
    #     buy1 = buy2 = float('-inf')
    #     sell1 = sell2 = 0

    # TODO: Update states for each price
    #     for price in prices:
    #         buy1 = max(buy1, -price)
    #         sell1 = max(sell1, buy1 + price)
    #         buy2 = max(buy2, sell1 - price)
    #         sell2 = max(sell2, buy2 + price)

    # TODO: Return result
    #     return sell2

    pass


def max_profit_k_transactions(k, prices):
    """
    Best Time to Buy and Sell Stock IV - LC 188 (Hard).
    At most k transactions.

    Args:
        k: maximum number of transactions
        prices: list of stock prices

    Returns:
        maximum profit
    """
    # TODO: Handle edge cases
    #     if not prices or k == 0:
    #         return 0
    #
    #     # If k >= n/2, can do unlimited transactions
    #     if k >= len(prices) // 2:
    #         return max_profit_unlimited_transactions(prices)

    # TODO: Initialize DP table
    #     # dp[i][j] = max profit using at most i transactions by day j
    #     dp = [[0] * len(prices) for _ in range(k + 1)]

    # TODO: Fill table
    #     for i in range(1, k + 1):
    #         max_diff = -prices[0]  # Max of dp[i-1][j] - prices[j]
    #         for j in range(1, len(prices)):
    #             # Either don't trade on day j, or sell on day j
    #             dp[i][j] = max(dp[i][j-1], prices[j] + max_diff)
    #             max_diff = max(max_diff, dp[i-1][j] - prices[j])

    # TODO: Return result
    #     return dp[k][len(prices) - 1]

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Fibonacci
    assert fib_memoization(10) == 55
    assert fib_tabulation(10) == 55
    assert fib_space_optimized(10) == 55
    print("✓ Test 1: Fibonacci → 55")

    # Test 2: Climbing Stairs
    assert climb_stairs(5) == 8
    assert climb_stairs_optimized(5) == 8
    print("✓ Test 2: Climbing Stairs (n=5) → 8 ways")

    # Test 3: House Robber
    assert house_robber([2, 7, 9, 3, 1]) == 12  # Rob 2, 9, 1
    assert house_robber_optimized([2, 7, 9, 3, 1]) == 12
    print("✓ Test 3: House Robber → $12")

    # Test 4: Unique Paths
    assert unique_paths(3, 7) == 28
    assert unique_paths_optimized(3, 7) == 28
    print("✓ Test 4: Unique Paths (3×7) → 28 paths")

    # Test 5: Longest Common Subsequence
    assert longest_common_subsequence("abcde", "ace") == 3  # "ace"
    print("✓ Test 5: LCS → 3")

    # Test 6: Coin Change
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([2], 3) == -1  # Impossible
    print("✓ Test 6: Coin Change → 3 coins")

    # Test 7: Coin Change II
    assert coin_change_2([1, 2, 5], 5) == 4  # [5], [2,2,1], [2,1,1,1], [1,1,1,1,1]
    print("✓ Test 7: Coin Change II → 4 combinations")

    # Test 8: 0/1 Knapsack
    weights8 = [1, 3, 4, 5]
    values8 = [1, 4, 5, 7]
    assert knapsack_01(weights8, values8, 7) == 9  # Take items 2 and 3
    assert knapsack_01_optimized(weights8, values8, 7) == 9
    print("✓ Test 8: 0/1 Knapsack → value 9")

    # Test 9: Longest Increasing Subsequence
    assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # [2,3,7,101]
    print("✓ Test 9: LIS → 4")

    # Test 10: Maximum Subarray Sum
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4,-1,2,1]
    print("✓ Test 10: Max Subarray Sum → 6")

    # Test 11: Maximum Product Subarray
    assert max_product_subarray([2, 3, -2, 4]) == 6  # [2,3]
    print("✓ Test 11: Max Product Subarray → 6")

    # Test 12: Word Break
    assert word_break("leetcode", ["leet", "code"]) == True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) == False
    print("✓ Test 12: Word Break")

    # Test 13: Edit Distance
    assert edit_distance("horse", "ros") == 3  # horse -> rorse -> rose -> ros
    print("✓ Test 13: Edit Distance → 3")

    # Test 14: Stock - One Transaction
    assert max_profit_one_transaction([7, 1, 5, 3, 6, 4]) == 5  # Buy at 1, sell at 6
    print("✓ Test 14: Stock (1 transaction) → $5")

    # Test 15: Stock - Unlimited Transactions
    assert max_profit_unlimited_transactions([7, 1, 5, 3, 6, 4]) == 7  # (5-1) + (6-3)
    print("✓ Test 15: Stock (unlimited) → $7")

    # Test 16: Stock - Two Transactions
    assert max_profit_two_transactions([3, 3, 5, 0, 0, 3, 1, 4]) == 6  # Buy 0, sell 3, buy 1, sell 4
    print("✓ Test 16: Stock (2 transactions) → $6")

    # Test 17: Stock - K Transactions
    assert max_profit_k_transactions(2, [3, 2, 6, 5, 0, 3]) == 7  # Buy 2, sell 6, buy 0, sell 3
    print("✓ Test 17: Stock (k transactions) → $7")

    # Test 18: Edge cases
    assert fib_memoization(0) == 0
    assert climb_stairs(1) == 1
    assert house_robber([1]) == 1
    assert unique_paths(1, 1) == 1
    assert longest_common_subsequence("", "abc") == 0
    assert coin_change([1], 0) == 0
    assert knapsack_01([], [], 10) == 0
    assert longest_increasing_subsequence([]) == 0
    print("✓ Test 18: Edge cases")

    print("\nAll tests passed! 🎉")
