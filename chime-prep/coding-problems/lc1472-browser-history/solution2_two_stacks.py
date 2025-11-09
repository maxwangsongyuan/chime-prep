"""
Browser History - Approach 2: Two Stacks
Time: O(1) for all operations, Space: O(n)

Use back_stack for history, forward_stack for forward navigation.
"""

class BrowserHistory:
    """
    Two-stack solution for browser history.

    Time: O(1) for all operations
    Space: O(n) where n is number of unique pages visited
    """

    def __init__(self, homepage: str):
        self.back_stack = [homepage]
        self.forward_stack = []

    def visit(self, url: str) -> None:
        """Visit new URL, clear forward history."""
        self.back_stack.append(url)
        self.forward_stack.clear()

    def back(self, steps: int) -> str:
        """Go back steps in history."""
        while steps > 0 and len(self.back_stack) > 1:
            self.forward_stack.append(self.back_stack.pop())
            steps -= 1
        return self.back_stack[-1]

    def forward(self, steps: int) -> str:
        """Go forward steps in history."""
        while steps > 0 and self.forward_stack:
            self.back_stack.append(self.forward_stack.pop())
            steps -= 1
        return self.back_stack[-1]


class BrowserHistory_Verbose:
    """
    Two-stack solution with detailed logging.
    """

    def __init__(self, homepage: str):
        self.back_stack = [homepage]
        self.forward_stack = []
        print(f"\nInitialized with homepage: {homepage}")
        print(f"Back stack: {self.back_stack}")
        print(f"Forward stack: {self.forward_stack}")

    def visit(self, url: str) -> None:
        print(f"\n--- visit('{url}') ---")
        print(f"Before: back = {self.back_stack}, forward = {self.forward_stack}")

        self.back_stack.append(url)
        self.forward_stack.clear()

        print(f"After: back = {self.back_stack}, forward = {self.forward_stack}")
        print(f"Current page: {self.back_stack[-1]}")

    def back(self, steps: int) -> str:
        print(f"\n--- back({steps}) ---")
        print(f"Before: back = {self.back_stack}, forward = {self.forward_stack}")

        original_steps = steps
        while steps > 0 and len(self.back_stack) > 1:
            page = self.back_stack.pop()
            self.forward_stack.append(page)
            steps -= 1
            print(f"  Moved '{page}' from back to forward (steps left: {steps})")

        print(f"After: back = {self.back_stack}, forward = {self.forward_stack}")
        print(f"Moved {original_steps - steps} pages")
        return self.back_stack[-1]

    def forward(self, steps: int) -> str:
        print(f"\n--- forward({steps}) ---")
        print(f"Before: back = {self.back_stack}, forward = {self.forward_stack}")

        original_steps = steps
        while steps > 0 and self.forward_stack:
            page = self.forward_stack.pop()
            self.back_stack.append(page)
            steps -= 1
            print(f"  Moved '{page}' from forward to back (steps left: {steps})")

        print(f"After: back = {self.back_stack}, forward = {self.forward_stack}")
        print(f"Moved {original_steps - steps} pages")
        return self.back_stack[-1]


# Test cases
if __name__ == "__main__":
    print("Testing Two Stacks Solution:")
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

    # Test 2: Forward stack clearing
    bh2 = BrowserHistory("home.com")
    bh2.visit("page1.com")
    bh2.visit("page2.com")
    bh2.back(1)  # Forward stack has page2.com
    bh2.visit("page3.com")  # Should clear forward stack
    assert bh2.forward(10) == "page3.com"  # Can't go forward
    print("✓ Test 2: Forward stack clearing on visit")

    # Test 3: Boundary conditions
    bh3 = BrowserHistory("start.com")
    assert bh3.back(10) == "start.com"
    assert bh3.forward(10) == "start.com"
    print("✓ Test 3: Boundary conditions")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    bh4 = BrowserHistory_Verbose("leetcode.com")
    bh4.visit("google.com")
    bh4.visit("facebook.com")
    bh4.back(1)
    bh4.back(1)
    bh4.forward(1)
    bh4.visit("youtube.com")
    bh4.back(2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  - __init__: O(1)")
    print("  - visit: O(1)")
    print("  - back: O(1) per operation")
    print("  - forward: O(1) per operation")
    print("\nSpace Complexity: O(n)")
    print("  - n = total pages in both stacks")
    print("  - Worst case: all pages in back_stack")
    print("\nKey Insight:")
    print("  - back() moves pages from back_stack to forward_stack")
    print("  - forward() moves pages from forward_stack to back_stack")
    print("  - visit() clears forward_stack (like real browsers)")
    print("\nAdvantages:")
    print("  - Intuitive stack operations")
    print("  - Clear separation of back/forward")
    print("  - Familiar to developers")
    print("\nWhen to use:")
    print("  - When asked 'another way?' after array")
    print("  - When emphasizing stack data structure")
    print("  - Good for explaining browser behavior")
