"""
Bulls and Cows - Approach 2: Single-Pass with Counter Arrays
Time: O(n), Space: O(1)

More efficient than two-pass, commonly used in production code.
"""

def getHint(secret: str, guess: str) -> str:
    """
    Single-pass solution using arrays for counting.

    Time: O(n) - one pass through the string
    Space: O(1) - two fixed-size arrays of 10
    """
    bulls = 0
    secret_counts = [0] * 10  # Count of each digit 0-9 in secret
    guess_counts = [0] * 10   # Count of each digit 0-9 in guess

    # Single pass: count bulls and track digit frequencies
    for i in range(len(secret)):
        s_digit = int(secret[i])
        g_digit = int(guess[i])

        if s_digit == g_digit:
            bulls += 1
        else:
            secret_counts[s_digit] += 1
            guess_counts[g_digit] += 1

    # Count cows: min of each digit's frequency in both
    cows = 0
    for digit in range(10):
        cows += min(secret_counts[digit], guess_counts[digit])

    return f"{bulls}A{cows}B"


def getHint_with_explanation(secret: str, guess: str) -> str:
    """
    Same solution with step-by-step explanation.
    """
    bulls = 0
    # Arrays to count non-bull digits
    secret_counts = [0] * 10
    guess_counts = [0] * 10

    print(f"\nProcessing secret='{secret}' and guess='{guess}'")
    print("="*60)

    # Process each position
    for i in range(len(secret)):
        s_digit = int(secret[i])
        g_digit = int(guess[i])

        if s_digit == g_digit:
            bulls += 1
            print(f"Position {i}: {s_digit}=={g_digit} -> BULL (total bulls: {bulls})")
        else:
            secret_counts[s_digit] += 1
            guess_counts[g_digit] += 1
            print(f"Position {i}: {s_digit}!={g_digit} -> Not bull, tracking...")

    # Count cows
    print("\nCounting cows:")
    cows = 0
    for digit in range(10):
        if secret_counts[digit] > 0 and guess_counts[digit] > 0:
            matches = min(secret_counts[digit], guess_counts[digit])
            cows += matches
            print(f"  Digit {digit}: secret has {secret_counts[digit]}, "
                  f"guess has {guess_counts[digit]} -> {matches} cow(s)")

    result = f"{bulls}A{cows}B"
    print(f"\nResult: {result}")
    return result


# Test cases
if __name__ == "__main__":
    test_cases = [
        ("1807", "7810", "1A3B"),
        ("1123", "0111", "1A1B"),
        ("1", "0", "0A0B"),
        ("1", "1", "1A0B"),
        ("1122", "1222", "3A0B"),
    ]

    print("Testing Single-Pass Solution:")
    for secret, guess, expected in test_cases:
        result = getHint(secret, guess)
        status = "✓" if result == expected else "✗"
        print(f"{status} secret={secret}, guess={guess} -> {result} (expected: {expected})")

    # Detailed walkthrough of one example
    print("\n" + "="*60)
    print("DETAILED WALKTHROUGH")
    print("="*60)
    getHint_with_explanation("1807", "7810")

    print("\n" + "="*60)
    print("Complexity Analysis:")
    print("="*60)
    print("Time Complexity: O(n)")
    print("  - Single loop through string: O(n)")
    print("  - Loop through 10 digits to count cows: O(10) = O(1)")
    print("  - Total: O(n)")
    print("\nSpace Complexity: O(1)")
    print("  - Two arrays of size 10: O(10 + 10) = O(1)")
    print("\nWhy is this better than two-pass?")
    print("  - Better cache locality (one scan)")
    print("  - Same asymptotic complexity but better constant factor")
