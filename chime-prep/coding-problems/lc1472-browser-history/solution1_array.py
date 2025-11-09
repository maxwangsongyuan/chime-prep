"""
Browser History - Approach 1: Dynamic Array with Pointer
Time: O(1) for all operations, Space: O(n)

Simplest approach using list and current index.
"""

class BrowserHistory:
    """
    Array-based browser history with current pointer.

    Time: O(1) for all operations
    Space: O(n) where n is number of unique pages visited
    """

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.current = 0

    def visit(self, url: str) -> None:
        """Visit new URL, clear forward history."""
        # Truncate everything after current
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

    def back(self, steps: int) -> str:
        """Go back steps in history."""
        self.current = max(0, self.current - steps)
        return self.history[self.current]

    def forward(self, steps: int) -> str:
        """Go forward steps in history."""
        self.current = min(len(self.history) - 1, self.current + steps)
        return self.history[self.current]


class BrowserHistory_Verbose:
    """
    Array-based solution with detailed logging.
    """

    def __init__(self, homepage: str):
        self.history = [homepage]
        self.current = 0
        print(f"\nInitialized with homepage: {homepage}")
        print(f"History: {self.history}")
        print(f"Current index: {self.current}")

    def visit(self, url: str) -> None:
        print(f"\n--- visit('{url}') ---")
        print(f"Before: history = {self.history}, current = {self.current}")

        # Clear forward history
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

        print(f"After: history = {self.history}, current = {self.current}")
        print(f"Current page: {self.history[self.current]}")

    def back(self, steps: int) -> str:
        print(f"\n--- back({steps}) ---")
        print(f"Before: current = {self.current} (at '{self.history[self.current]}')")

        self.current = max(0, self.current - steps)

        print(f"After: current = {self.current} (at '{self.history[self.current]}')")
        return self.history[self.current]

    def forward(self, steps: int) -> str:
        print(f"\n--- forward({steps}) ---")
        print(f"Before: current = {self.current} (at '{self.history[self.current]}')")

        self.current = min(len(self.history) - 1, self.current + steps)

        print(f"After: current = {self.current} (at '{self.history[self.current]}')")
        return self.history[self.current]


# Test cases
if __name__ == "__main__":
    print("Testing Array Solution:")
    print("=" * 60)

    # Test 1: Basic operations
    bh = BrowserHistory("leetcode.com")
    bh.visit("google.com")
    bh.visit("facebook.com")
    bh.visit("youtube.com")
    assert bh.back(1) == "facebook.com"
    assert bh.back(1) == "google.com"
    assert bh.forward(1) == "facebook.com"
    bh.visit("linkedin.com")
    assert bh.forward(2) == "linkedin.com"
    assert bh.back(2) == "google.com"
    assert bh.back(7) == "leetcode.com"
    print("✓ Test 1: Basic operations")

    # Test 2: Edge cases
    bh2 = BrowserHistory("home.com")
    assert bh2.back(10) == "home.com"  # Can't go back
    assert bh2.forward(10) == "home.com"  # Can't go forward
    bh2.visit("page1.com")
    bh2.visit("page2.com")
    assert bh2.back(1) == "page1.com"
    bh2.visit("page3.com")  # Clears page2.com
    assert bh2.forward(10) == "page3.com"  # page2.com is gone
    print("✓ Test 2: Edge cases")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    bh3 = BrowserHistory_Verbose("leetcode.com")
    bh3.visit("google.com")
    bh3.visit("facebook.com")
    bh3.back(1)
    bh3.visit("youtube.com")
    bh3.forward(2)
    bh3.back(2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  - __init__: O(1)")
    print("  - visit: O(1) amortized (list slice is O(current+1))")
    print("  - back: O(1)")
    print("  - forward: O(1)")
    print("\nSpace Complexity: O(n)")
    print("  - n = number of unique pages visited")
    print("  - Array stores all visited pages")
    print("\nAdvantages:")
    print("  - Simplest code")
    print("  - O(1) random access")
    print("  - Familiar list operations")
    print("\nWhen to use:")
    print("  - Default choice for interviews")
    print("  - When code clarity is priority")
    print("  - When you want to explain quickly")
