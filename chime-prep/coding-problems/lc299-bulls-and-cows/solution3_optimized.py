"""
Bulls and Cows - Approach 3: Optimized Single-Pass (Most Efficient)
Time: O(n), Space: O(1)

Uses single array with positive/negative counting.
This is the "wow" solution when interviewer asks for optimization.
"""

def getHint(secret: str, guess: str) -> str:
    """
    Optimal single-pass solution with one array.

    Key insight: Use positive values for secret digits,
                negative values for guess digits.

    Time: O(n) - one pass
    Space: O(1) - one array of size 10
    """
    bulls = cows = 0
    counts = [0] * 10  # Shared counter: +1 for secret, -1 for guess

    for i in range(len(secret)):
        s = int(secret[i])
        g = int(guess[i])

        if s == g:
            bulls += 1
        else:
            # If secret digit was seen in guess before (negative), it's a cow
            if counts[s] < 0:
                cows += 1
            # If guess digit was seen in secret before (positive), it's a cow
            if counts[g] > 0:
                cows += 1

            # Update counts: +1 for secret, -1 for guess
            counts[s] += 1
            counts[g] -= 1

    return f"{bulls}A{cows}B"


def getHint_explained(secret: str, guess: str) -> str:
    """
    Same algorithm with detailed explanation of the logic.
    """
    bulls = cows = 0
    counts = [0] * 10

    print(f"\nProcessing secret='{secret}' and guess='{guess}'")
    print("="*60)
    print("Counts array tracks: +ve = from secret, -ve = from guess")
    print()

    for i in range(len(secret)):
        s = int(secret[i])
        g = int(guess[i])

        if s == g:
            bulls += 1
            print(f"Pos {i}: {s}=={g} -> BULL (bulls={bulls})")
        else:
            print(f"Pos {i}: secret[{i}]={s}, guess[{i}]={g}")

            # Check if this secret digit matched a previous guess digit
            if counts[s] < 0:
                cows += 1
                print(f"  -> Secret digit {s} was in guess before! COW (cows={cows})")

            # Check if this guess digit matched a previous secret digit
            if counts[g] > 0:
                cows += 1
                print(f"  -> Guess digit {g} was in secret before! COW (cows={cows})")

            # Update counts
            counts[s] += 1  # Secret adds +1
            counts[g] -= 1  # Guess adds -1
            print(f"  -> Updated: counts[{s}]={counts[s]}, counts[{g}]={counts[g]}")

        print(f"  Counts: {counts}")
        print()

    result = f"{bulls}A{cows}B"
    print(f"Final result: {result}")
    return result


def getHint_comparison(secret: str, guess: str) -> str:
    """
    Visual comparison of why this works.
    """
    print(f"\nExample: secret='{secret}', guess='{guess}'")
    print("="*60)

    # Show position by position
    for i in range(len(secret)):
        s, g = secret[i], guess[i]
        if s == g:
            print(f"Position {i}: {s} == {g}  ← BULL")
        else:
            print(f"Position {i}: {s} != {g}  ← Need to check later")

    print("\nThe trick: When we see a non-bull:")
    print("  - If secret digit was -ve → a previous guess had it → COW")
    print("  - If guess digit was +ve → a previous secret had it → COW")
    print("\nThis lets us find cows in ONE PASS!")

    return getHint(secret, guess)


# Test cases
if __name__ == "__main__":
    test_cases = [
        ("1807", "7810", "1A3B"),
        ("1123", "0111", "1A1B"),
        ("1", "0", "0A0B"),
        ("1", "1", "1A0B"),
        ("1122", "1222", "3A0B"),
        ("1234", "4321", "0A4B"),
    ]

    print("Testing Optimized Single-Pass Solution:")
    for secret, guess, expected in test_cases:
        result = getHint(secret, guess)
        status = "✓" if result == expected else "✗"
        print(f"{status} secret={secret}, guess={guess} -> {result} (expected: {expected})")

    # Detailed walkthrough
    print("\n" + "="*60)
    print("DETAILED WALKTHROUGH")
    print("="*60)
    getHint_explained("1807", "7810")

    # Visual comparison
    print("\n" + "="*60)
    print("WHY THIS WORKS")
    print("="*60)
    getHint_comparison("1234", "4321")

    print("\n" + "="*60)
    print("Complexity Analysis:")
    print("="*60)
    print("Time Complexity: O(n)")
    print("  - Single pass through string: O(n)")
    print("  - All operations inside loop: O(1)")
    print("  - Total: O(n)")
    print("\nSpace Complexity: O(1)")
    print("  - One array of size 10: O(10) = O(1)")
    print("\nAdvantages over Approach 2:")
    print("  - Uses half the memory (1 array vs 2)")
    print("  - Slightly better cache performance")
    print("  - More elegant code")
    print("\nWhen to use this:")
    print("  - When interviewer asks 'can you optimize space?'")
    print("  - To show advanced problem-solving skills")
    print("  - In production for high-throughput systems")
