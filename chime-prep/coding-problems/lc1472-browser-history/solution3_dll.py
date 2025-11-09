"""
Browser History - Approach 3: Doubly-Linked List
Time: O(min(steps, n)) for back/forward, Space: O(n)

Uses DLL with current pointer for full bidirectional navigation.
"""

class Node:
    """Node in doubly-linked list."""
    def __init__(self, url: str):
        self.url = url
        self.prev = None
        self.next = None


class BrowserHistory:
    """
    DLL-based browser history with current pointer.

    Time: O(1) for visit, O(min(steps, n)) for back/forward
    Space: O(n) where n is number of unique pages visited
    """

    def __init__(self, homepage: str):
        self.current = Node(homepage)

    def visit(self, url: str) -> None:
        """Visit new URL, clear forward history."""
        new_node = Node(url)
        new_node.prev = self.current
        self.current.next = new_node
        self.current = new_node

    def back(self, steps: int) -> str:
        """Go back steps in history."""
        while steps > 0 and self.current.prev:
            self.current = self.current.prev
            steps -= 1
        return self.current.url

    def forward(self, steps: int) -> str:
        """Go forward steps in history."""
        while steps > 0 and self.current.next:
            self.current = self.current.next
            steps -= 1
        return self.current.url


class BrowserHistory_Verbose:
    """
    DLL solution with detailed logging.
    """

    def __init__(self, homepage: str):
        self.current = Node(homepage)
        print(f"\nInitialized with homepage: {homepage}")
        self._print_state()

    def _print_state(self):
        """Helper to print current state."""
        # Traverse to start
        node = self.current
        while node.prev:
            node = node.prev

        # Print entire list
        history = []
        while node:
            if node == self.current:
                history.append(f"[{node.url}]")  # Current page in brackets
            else:
                history.append(node.url)
            node = node.next

        print(f"History: {' <-> '.join(history)}")

    def visit(self, url: str) -> None:
        print(f"\n--- visit('{url}') ---")
        print(f"Before:")
        self._print_state()

        # Create new node and link
        new_node = Node(url)
        new_node.prev = self.current
        self.current.next = new_node
        self.current = new_node

        print(f"After:")
        self._print_state()

    def back(self, steps: int) -> str:
        print(f"\n--- back({steps}) ---")
        print(f"Before:")
        self._print_state()

        original_steps = steps
        while steps > 0 and self.current.prev:
            self.current = self.current.prev
            steps -= 1

        print(f"After (moved {original_steps - steps} steps):")
        self._print_state()
        return self.current.url

    def forward(self, steps: int) -> str:
        print(f"\n--- forward({steps}) ---")
        print(f"Before:")
        self._print_state()

        original_steps = steps
        while steps > 0 and self.current.next:
            self.current = self.current.next
            steps -= 1

        print(f"After (moved {original_steps - steps} steps):")
        self._print_state()
        return self.current.url


# Test cases
if __name__ == "__main__":
    print("Testing DLL Solution:")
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

    # Test 2: Boundary steps
    bh2 = BrowserHistory("home.com")
    bh2.visit("page1.com")
    bh2.visit("page2.com")
    assert bh2.back(100) == "home.com"  # More steps than history
    assert bh2.forward(100) == "page2.com"
    print("✓ Test 2: Boundary steps")

    # Test 3: Forward clearing on visit
    bh3 = BrowserHistory("start.com")
    bh3.visit("page1.com")
    bh3.visit("page2.com")
    bh3.back(1)  # At page1, page2 is ahead
    bh3.visit("page3.com")  # Should cut off page2
    assert bh3.forward(1) == "page3.com"  # Can't reach page2
    print("✓ Test 3: Forward clearing on visit")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    bh4 = BrowserHistory_Verbose("leetcode.com")
    bh4.visit("google.com")
    bh4.visit("facebook.com")
    bh4.back(1)
    bh4.forward(1)
    bh4.visit("youtube.com")
    bh4.back(2)
    bh4.forward(1)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  - __init__: O(1)")
    print("  - visit: O(1) - just create node and link")
    print("  - back: O(min(steps, n)) - traverse up to steps nodes")
    print("  - forward: O(min(steps, n)) - traverse up to steps nodes")
    print("\nSpace Complexity: O(n)")
    print("  - n = number of nodes in the list")
    print("  - Each node stores url + 2 pointers")
    print("\nKey Insights:")
    print("  - DLL preserves entire navigation structure")
    print("  - visit() automatically cuts off forward nodes")
    print("  - Pointers make bidirectional traversal natural")
    print("\nAdvantages:")
    print("  - Intuitive pointer-based navigation")
    print("  - Preserves full history structure")
    print("  - Good for explaining linked list skills")
    print("\nDisadvantages:")
    print("  - More code than array/stacks")
    print("  - back/forward are O(steps) not O(1)")
    print("\nWhen to use:")
    print("  - When asked for linked list approach")
    print("  - When emphasizing data structure design")
    print("  - Good follow-up to array solution")
