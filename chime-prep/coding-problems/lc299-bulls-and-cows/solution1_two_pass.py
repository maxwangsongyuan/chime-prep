"""
Bulls and Cows - Approach 1: Two-Pass with Hash Maps
Time: O(n), Space: O(1)

This is the most intuitive approach for interviews.
"""

def getHint(secret: str, guess: str) -> str:
    """
    Two-pass solution:
    - Pass 1: Find bulls (exact position matches)
    - Pass 2: Count remaining digits and find cows

    Time: O(n) - two passes through the string
    Space: O(1) - hash maps limited to 10 digits
    """
    bulls = 0
    secret_counts = {}
    guess_counts = {}

    # Pass 1: Count bulls and build frequency maps for non-bulls
    for i in range(len(secret)):
        if secret[i] == guess[i]:
            bulls += 1
        else:
            # Store frequencies of non-matching digits
            secret_counts[secret[i]] = secret_counts.get(secret[i], 0) + 1
            guess_counts[guess[i]] = guess_counts.get(guess[i], 0) + 1

    # Pass 2: Count cows (digits that exist but wrong position)
    cows = 0
    for digit in guess_counts:
        if digit in secret_counts:
            # Cows = minimum of how many times digit appears in both
            cows += min(secret_counts[digit], guess_counts[digit])

    return f"{bulls}A{cows}B"


def getHint_verbose(secret: str, guess: str) -> str:
    """
    Same algorithm with detailed comments for understanding.
    """
    bulls = 0
    secret_remaining = {}  # Digits in secret not matched as bulls
    guess_remaining = {}   # Digits in guess not matched as bulls

    # Pass 1: Process each position
    for i in range(len(secret)):
        secret_digit = secret[i]
        guess_digit = guess[i]

        if secret_digit == guess_digit:
            # Exact match at this position
            bulls += 1
        else:
            # Not a bull, so track for potential cow matching
            # Increment count for this digit in secret
            if secret_digit not in secret_remaining:
                secret_remaining[secret_digit] = 0
            secret_remaining[secret_digit] += 1

            # Increment count for this digit in guess
            if guess_digit not in guess_remaining:
                guess_remaining[guess_digit] = 0
            guess_remaining[guess_digit] += 1

    # Pass 2: Find cows by matching remaining digits
    cows = 0
    for digit in guess_remaining:
        if digit in secret_remaining:
            # This digit exists in both remaining pools
            # Cows = min(how many in secret, how many in guess)
            cows += min(secret_remaining[digit], guess_remaining[digit])

    return f"{bulls}A{cows}B"


# Test cases
if __name__ == "__main__":
    test_cases = [
        ("1807", "7810", "1A3B"),
        ("1123", "0111", "1A1B"),
        ("1", "0", "0A0B"),
        ("1", "1", "1A0B"),
        ("1122", "1222", "3A0B"),
        ("1234", "4321", "0A4B"),
        ("1122", "2211", "0A4B"),
        ("1123", "1111", "2A0B"),
    ]

    print("Testing Two-Pass Solution:")
    for secret, guess, expected in test_cases:
        result = getHint(secret, guess)
        status = "✓" if result == expected else "✗"
        print(f"{status} secret={secret}, guess={guess} -> {result} (expected: {expected})")

    print("\n" + "="*60)
    print("Complexity Analysis:")
    print("="*60)
    print("Time Complexity: O(n)")
    print("  - First pass: O(n) to compare positions and build maps")
    print("  - Second pass: O(10) to count cows (max 10 digits)")
    print("  - Total: O(n + 10) = O(n)")
    print("\nSpace Complexity: O(1)")
    print("  - Two hash maps, each with at most 10 entries")
    print("  - O(10 + 10) = O(20) = O(1) (constant)")
