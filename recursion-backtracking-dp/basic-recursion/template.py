"""
Basic Recursion Template - Practice File

TODO: Implement recursion algorithms
- Factorial
- Fibonacci (naive and optimized)
- Power calculation (naive and optimized)
- String reversal
- Palindrome checking
- Sum of digits
- Array operations (sum, max, reverse)
- Helper function pattern
- Tail recursion
"""


def factorial(n):
    """
    Calculate factorial of n using recursion.

    Args:
        n: non-negative integer

    Returns:
        n! = n × (n-1) × ... × 2 × 1
    """
    # TODO: Base case - factorial of 0 or 1 is 1
    #     if n <= 1:
    #         return 1

    # TODO: Recursive case - n! = n × (n-1)!
    #     return n * factorial(n - 1)

    pass


def fibonacci(n):
    """
    Calculate nth Fibonacci number (naive - exponential time!).

    Args:
        n: index in Fibonacci sequence (0-indexed)

    Returns:
        nth Fibonacci number
    """
    # TODO: Base cases - fib(0) = 0, fib(1) = 1
    #     if n <= 1:
    #         return n

    # TODO: Recursive case - fib(n) = fib(n-1) + fib(n-2)
    #     return fibonacci(n - 1) + fibonacci(n - 2)

    pass


def fibonacci_memo(n, memo=None):
    """
    Calculate nth Fibonacci with memoization (optimized!).

    Args:
        n: index in Fibonacci sequence
        memo: dictionary to cache results

    Returns:
        nth Fibonacci number
    """
    # TODO: Initialize memo dictionary if needed
    #     if memo is None:
    #         memo = {}

    # TODO: Check if result already cached
    #     if n in memo:
    #         return memo[n]

    # TODO: Base cases
    #     if n <= 1:
    #         return n

    # TODO: Compute and cache result
    #     memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    #     return memo[n]

    pass


def power_naive(base, exp):
    """
    Calculate base^exp using naive recursion.

    Args:
        base: number to raise
        exp: non-negative exponent

    Returns:
        base^exp
    """
    # TODO: Base case - anything to power 0 is 1
    #     if exp == 0:
    #         return 1

    # TODO: Recursive case - base^exp = base × base^(exp-1)
    #     return base * power_naive(base, exp - 1)

    pass


def power_optimized(base, exp):
    """
    Calculate base^exp using divide and conquer (O(log n)!).

    Args:
        base: number to raise
        exp: non-negative exponent

    Returns:
        base^exp
    """
    # TODO: Base case
    #     if exp == 0:
    #         return 1

    # TODO: Divide - calculate half power
    #     half = power_optimized(base, exp // 2)

    # TODO: Conquer - square the half
    #     if exp % 2 == 0:
    #         return half * half  # Even exponent
    #     else:
    #         return base * half * half  # Odd exponent

    pass


def reverse_string(s, index=0):
    """
    Reverse string using recursion.

    Args:
        s: string to reverse
        index: current index (default 0)

    Returns:
        reversed string
    """
    # TODO: Base case - reached end of string
    #     if index == len(s):
    #         return ""

    # TODO: Recursive case - build from end to beginning
    #     return reverse_string(s, index + 1) + s[index]

    pass


def reverse_string_two_pointers(s, left=0, right=None):
    """
    Reverse string using two pointers recursion (in-place style).

    Args:
        s: list of characters (string converted to list)
        left: left pointer
        right: right pointer

    Returns:
        None (modifies s in-place)
    """
    # TODO: Initialize right pointer if needed
    #     if right is None:
    #         right = len(s) - 1

    # TODO: Base case - pointers crossed
    #     if left >= right:
    #         return

    # TODO: Swap characters
    #     s[left], s[right] = s[right], s[left]

    # TODO: Recursive case - move pointers inward
    #     reverse_string_two_pointers(s, left + 1, right - 1)

    pass


def is_palindrome(s, left=0, right=None):
    """
    Check if string is palindrome using recursion.

    Args:
        s: string to check
        left: left pointer
        right: right pointer

    Returns:
        True if palindrome, False otherwise
    """
    # TODO: Initialize right pointer if needed
    #     if right is None:
    #         right = len(s) - 1

    # TODO: Base case - single character or empty
    #     if left >= right:
    #         return True

    # TODO: Check current characters
    #     if s[left] != s[right]:
    #         return False

    # TODO: Recursive case - check remaining substring
    #     return is_palindrome(s, left + 1, right - 1)

    pass


def sum_of_digits(n):
    """
    Calculate sum of digits using recursion.

    Args:
        n: non-negative integer

    Returns:
        sum of all digits
    """
    # TODO: Base case - single digit
    #     if n < 10:
    #         return n

    # TODO: Recursive case - last digit + sum of remaining
    #     return (n % 10) + sum_of_digits(n // 10)

    pass


def sum_array(arr, index=0):
    """
    Sum array elements using recursion.

    Args:
        arr: list of numbers
        index: current index

    Returns:
        sum of all elements
    """
    # TODO: Base case - reached end
    #     if index == len(arr):
    #         return 0

    # TODO: Recursive case - current element + sum of rest
    #     return arr[index] + sum_array(arr, index + 1)

    pass


def find_max(arr, index=0):
    """
    Find maximum element in array using recursion.

    Args:
        arr: list of numbers
        index: current index

    Returns:
        maximum element
    """
    # TODO: Base case - last element
    #     if index == len(arr) - 1:
    #         return arr[index]

    # TODO: Recursive case - max of current and max of rest
    #     return max(arr[index], find_max(arr, index + 1))

    pass


def reverse_array(arr, left=0, right=None):
    """
    Reverse array in-place using recursion.

    Args:
        arr: list to reverse
        left: left pointer
        right: right pointer

    Returns:
        None (modifies arr in-place)
    """
    # TODO: Initialize right pointer if needed
    #     if right is None:
    #         right = len(arr) - 1

    # TODO: Base case - pointers crossed
    #     if left >= right:
    #         return

    # TODO: Swap elements
    #     arr[left], arr[right] = arr[right], arr[left]

    # TODO: Recursive case - move pointers inward
    #     reverse_array(arr, left + 1, right - 1)

    pass


def binary_search(arr, target, left=0, right=None):
    """
    Binary search using recursion.

    Args:
        arr: sorted list
        target: value to find
        left: left boundary
        right: right boundary

    Returns:
        index of target, or -1 if not found
    """
    # TODO: Initialize right boundary if needed
    #     if right is None:
    #         right = len(arr) - 1

    # TODO: Base case - element not found
    #     if left > right:
    #         return -1

    # TODO: Calculate middle
    #     mid = (left + right) // 2

    # TODO: Check if target found
    #     if arr[mid] == target:
    #         return mid

    # TODO: Recursive case - search left or right half
    #     if arr[mid] > target:
    #         return binary_search(arr, target, left, mid - 1)
    #     else:
    #         return binary_search(arr, target, mid + 1, right)

    pass


def count_occurrences(arr, target, index=0):
    """
    Count occurrences of target in array using recursion.

    Args:
        arr: list to search
        target: value to count
        index: current index

    Returns:
        count of target occurrences
    """
    # TODO: Base case - reached end
    #     if index == len(arr):
    #         return 0

    # TODO: Recursive case - count current + count rest
    #     current_count = 1 if arr[index] == target else 0
    #     return current_count + count_occurrences(arr, target, index + 1)

    pass


def gcd(a, b):
    """
    Calculate greatest common divisor using Euclidean algorithm.

    Args:
        a: first number
        b: second number

    Returns:
        GCD of a and b
    """
    # TODO: Base case - b is 0
    #     if b == 0:
    #         return a

    # TODO: Recursive case - gcd(a, b) = gcd(b, a mod b)
    #     return gcd(b, a % b)

    pass


def print_numbers_ascending(n):
    """
    Print numbers 1 to n using recursion.

    Args:
        n: ending number

    Returns:
        None (prints to console)
    """
    # TODO: Base case - n is 0
    #     if n <= 0:
    #         return

    # TODO: Recursive case - print smaller numbers first
    #     print_numbers_ascending(n - 1)
    #     print(n, end=" ")

    pass


def print_numbers_descending(n):
    """
    Print numbers n to 1 using recursion.

    Args:
        n: starting number

    Returns:
        None (prints to console)
    """
    # TODO: Base case - n is 0
    #     if n <= 0:
    #         return

    # TODO: Recursive case - print current then smaller
    #     print(n, end=" ")
    #     print_numbers_descending(n - 1)

    pass


def helper_function_example(arr):
    """
    Example using helper function pattern.
    Main function sets up, helper does recursion.

    Args:
        arr: list to process

    Returns:
        processed result
    """
    # TODO: Define helper function
    #     def helper(index, accumulator):
    #         # Base case
    #         if index == len(arr):
    #             return accumulator
    #
    #         # Recursive case with accumulator
    #         return helper(index + 1, accumulator + arr[index])

    # TODO: Call helper with initial values
    #     return helper(0, 0)

    pass


def tail_recursive_factorial(n, accumulator=1):
    """
    Factorial using tail recursion pattern.
    Note: Python doesn't optimize tail calls, but pattern is useful.

    Args:
        n: number to calculate factorial
        accumulator: running product

    Returns:
        n!
    """
    # TODO: Base case - return accumulator
    #     if n <= 1:
    #         return accumulator

    # TODO: Recursive case - tail call with updated accumulator
    #     return tail_recursive_factorial(n - 1, n * accumulator)

    pass


def remove_duplicates_string(s, index=0, result=""):
    """
    Remove consecutive duplicates from string using recursion.

    Args:
        s: input string
        index: current index
        result: accumulated result

    Returns:
        string with duplicates removed
    """
    # TODO: Base case - processed all characters
    #     if index == len(s):
    #         return result

    # TODO: Check if current char different from last in result
    #     if not result or s[index] != result[-1]:
    #         return remove_duplicates_string(s, index + 1, result + s[index])
    #     else:
    #         return remove_duplicates_string(s, index + 1, result)

    pass


def flatten_nested_list(nested_list):
    """
    Flatten nested list using recursion.

    Args:
        nested_list: list containing integers and/or nested lists

    Returns:
        flattened list
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Process each element
    #     for element in nested_list:
    #         if isinstance(element, list):
    #             # Recursive case - flatten nested list
    #             result.extend(flatten_nested_list(element))
    #         else:
    #             # Base case - add integer
    #             result.append(element)

    # TODO: Return flattened result
    #     return result

    pass


def generate_parentheses_count(n):
    """
    Count valid parentheses combinations (Catalan number).

    Args:
        n: number of pairs

    Returns:
        count of valid combinations
    """
    # TODO: Base cases
    #     if n <= 1:
    #         return 1

    # TODO: Recursive case - Catalan number formula
    #     # C(n) = sum of C(i) * C(n-1-i) for i from 0 to n-1
    #     count = 0
    #     for i in range(n):
    #         count += generate_parentheses_count(i) * generate_parentheses_count(n - 1 - i)
    #     return count

    pass


# Test your implementation
if __name__ == "__main__":
    # Test 1: Factorial
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    print("✓ Test 1: Factorial → 5! = 120")

    # Test 2: Fibonacci (naive)
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(6) == 8  # 0,1,1,2,3,5,8
    print("✓ Test 2: Fibonacci → fib(6) = 8")

    # Test 3: Fibonacci (memoized)
    assert fibonacci_memo(10) == 55
    assert fibonacci_memo(20) == 6765
    print("✓ Test 3: Fibonacci memoized → fib(20) = 6765")

    # Test 4: Power (naive)
    assert power_naive(2, 0) == 1
    assert power_naive(2, 3) == 8
    assert power_naive(5, 2) == 25
    print("✓ Test 4: Power naive → 2^3 = 8")

    # Test 5: Power (optimized)
    assert power_optimized(2, 10) == 1024
    assert power_optimized(3, 4) == 81
    print("✓ Test 5: Power optimized → 2^10 = 1024")

    # Test 6: Reverse string
    assert reverse_string("hello") == "olleh"
    assert reverse_string("a") == "a"
    assert reverse_string("") == ""
    print("✓ Test 6: Reverse string → 'hello' → 'olleh'")

    # Test 7: Reverse string (two pointers)
    s7 = list("hello")
    reverse_string_two_pointers(s7)
    assert "".join(s7) == "olleh"
    print("✓ Test 7: Reverse string (two pointers) → 'hello' → 'olleh'")

    # Test 8: Is palindrome
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False
    assert is_palindrome("a") == True
    assert is_palindrome("") == True
    print("✓ Test 8: Is palindrome → 'racecar' = True")

    # Test 9: Sum of digits
    assert sum_of_digits(123) == 6
    assert sum_of_digits(0) == 0
    assert sum_of_digits(9) == 9
    print("✓ Test 9: Sum of digits → 123 → 6")

    # Test 10: Sum array
    assert sum_array([1, 2, 3, 4, 5]) == 15
    assert sum_array([]) == 0
    assert sum_array([10]) == 10
    print("✓ Test 10: Sum array → [1,2,3,4,5] → 15")

    # Test 11: Find max
    assert find_max([1, 5, 3, 9, 2]) == 9
    assert find_max([10]) == 10
    assert find_max([-5, -1, -10]) == -1
    print("✓ Test 11: Find max → [1,5,3,9,2] → 9")

    # Test 12: Reverse array
    arr12 = [1, 2, 3, 4, 5]
    reverse_array(arr12)
    assert arr12 == [5, 4, 3, 2, 1]
    print("✓ Test 12: Reverse array → [1,2,3,4,5] → [5,4,3,2,1]")

    # Test 13: Binary search
    arr13 = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(arr13, 7) == 3
    assert binary_search(arr13, 1) == 0
    assert binary_search(arr13, 13) == 6
    assert binary_search(arr13, 4) == -1
    print("✓ Test 13: Binary search → found 7 at index 3")

    # Test 14: Count occurrences
    assert count_occurrences([1, 2, 3, 2, 2, 4], 2) == 3
    assert count_occurrences([1, 2, 3], 5) == 0
    print("✓ Test 14: Count occurrences → 2 appears 3 times")

    # Test 15: GCD
    assert gcd(48, 18) == 6
    assert gcd(100, 50) == 50
    assert gcd(17, 13) == 1
    print("✓ Test 15: GCD → gcd(48, 18) = 6")

    # Test 16: Print ascending
    print("✓ Test 16: Print 1 to 5: ", end="")
    print_numbers_ascending(5)
    print()

    # Test 17: Print descending
    print("✓ Test 17: Print 5 to 1: ", end="")
    print_numbers_descending(5)
    print()

    # Test 18: Helper function
    assert helper_function_example([1, 2, 3, 4]) == 10
    print("✓ Test 18: Helper function → sum = 10")

    # Test 19: Tail recursive factorial
    assert tail_recursive_factorial(5) == 120
    assert tail_recursive_factorial(0) == 1
    print("✓ Test 19: Tail recursive factorial → 5! = 120")

    # Test 20: Remove duplicates
    assert remove_duplicates_string("aabbcc") == "abc"
    assert remove_duplicates_string("aaaa") == "a"
    assert remove_duplicates_string("abcd") == "abcd"
    print("✓ Test 20: Remove duplicates → 'aabbcc' → 'abc'")

    # Test 21: Flatten nested list
    nested = [1, [2, 3], [4, [5, 6]], 7]
    assert flatten_nested_list(nested) == [1, 2, 3, 4, 5, 6, 7]
    print("✓ Test 21: Flatten nested list → [1,2,3,4,5,6,7]")

    # Test 22: Catalan number (parentheses)
    assert generate_parentheses_count(0) == 1
    assert generate_parentheses_count(1) == 1  # ()
    assert generate_parentheses_count(2) == 2  # (()), ()()
    assert generate_parentheses_count(3) == 5
    print("✓ Test 22: Catalan number → C(3) = 5")

    # Test 23: Edge case - empty string reverse
    assert reverse_string("") == ""
    print("✓ Test 23: Empty string reverse")

    # Test 24: Edge case - single element array
    assert find_max([42]) == 42
    print("✓ Test 24: Single element max")

    # Test 25: Edge case - power of 0
    assert power_optimized(10, 0) == 1
    print("✓ Test 25: Any number to power 0 = 1")

    print("\nAll tests passed! 🎉")
