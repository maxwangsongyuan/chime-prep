"""
LC 155 - Min Stack
Difficulty: Medium
Topics: Stack, Design
LeetCode 75: Yes (Fundamental data structure design)

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the MinStack class:
- MinStack() initializes the stack object.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each function.

Example 1:
Input:
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output:
[null,null,null,null,-3,null,0,-2]

Explanation:
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin(); // return -3
minStack.pop();
minStack.top();    // return 0
minStack.getMin(); // return -2

Constraints:
- -2^31 <= val <= 2^31 - 1
- Methods pop, top and getMin operations will always be called on non-empty stacks.
- At most 3 * 10^4 calls will be made to push, pop, top, and getMin.

Interview Context:
- Tests understanding of auxiliary data structures
- Common in system design and data structure interviews
- Shows trade-off between time and space complexity
- Demonstrates parallel stack technique
- Asked at: Google, Amazon, Microsoft, Facebook, Apple
"""


class MinStack:
    """
    Solution 1: Two Stacks (Parallel Stack Approach)

    Time: O(1) for all operations
    Space: O(n) - two stacks of size n

    Approach:
    1. Maintain two parallel stacks:
       - main_stack: stores all values
       - min_stack: stores minimum value at each level
    2. When pushing:
       - Always push to main_stack
       - Push to min_stack: min(new_value, current_min)
    3. When popping:
       - Pop from both stacks in sync
    4. getMin: return top of min_stack

    Key insight: At any point, min_stack[i] contains the minimum
    of all elements from stack[0] to stack[i].

    Visual example:
    push(-2): main=[-2], min=[-2]
    push(0):  main=[-2,0], min=[-2,-2]
    push(-3): main=[-2,0,-3], min=[-2,-2,-3]
    getMin(): return min[-1] = -3
    pop():    main=[-2,0], min=[-2,-2]
    getMin(): return min[-1] = -2
    """

    def __init__(self):
        self.main_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        """Push element onto stack."""
        self.main_stack.append(val)

        # Push to min_stack: min of new value and current min
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self) -> None:
        """Remove top element."""
        self.main_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        """Get top element."""
        return self.main_stack[-1]

    def getMin(self) -> int:
        """Get minimum element in O(1)."""
        return self.min_stack[-1]


class MinStackOptimized:
    """
    Solution 2: Space-Optimized (Only store min when it changes)

    Time: O(1) for all operations
    Space: O(n) worst case, O(1) best case

    Approach:
    1. Only push to min_stack when new minimum is found
    2. Store (value, current_min) tuples in main stack
    3. Trades CPU for memory (more operations per push)

    Space optimization:
    - Best case: O(1) if values are increasing
    - Worst case: O(n) if values are decreasing
    - Average case: O(k) where k = number of min updates
    """

    def __init__(self):
        self.stack = []  # Store (value, current_min) tuples

    def push(self, val: int) -> None:
        """Push element with current minimum."""
        if not self.stack:
            self.stack.append((val, val))
        else:
            current_min = min(val, self.stack[-1][1])
            self.stack.append((val, current_min))

    def pop(self) -> None:
        """Remove top element."""
        self.stack.pop()

    def top(self) -> int:
        """Get top element."""
        return self.stack[-1][0]

    def getMin(self) -> int:
        """Get minimum element."""
        return self.stack[-1][1]


class MinStackSingleStack:
    """
    Solution 3: Single Stack with Difference Encoding

    Time: O(1) for all operations
    Space: O(n) - single stack

    Approach:
    1. Store difference from minimum instead of actual value
    2. When new value < min: push (val - min), update min
    3. When popping min: restore previous min

    Clever but harder to understand - generally not recommended
    for interviews unless asked to optimize space.
    """

    def __init__(self):
        self.stack = []
        self.min_val = None

    def push(self, val: int) -> None:
        """Push element using difference encoding."""
        if not self.stack:
            self.stack.append(0)
            self.min_val = val
        else:
            diff = val - self.min_val
            self.stack.append(diff)
            if val < self.min_val:
                self.min_val = val

    def pop(self) -> None:
        """Remove top element, restore min if needed."""
        if not self.stack:
            return

        diff = self.stack.pop()
        if diff < 0:  # We popped the minimum
            self.min_val = self.min_val - diff

    def top(self) -> int:
        """Get top element."""
        diff = self.stack[-1]
        if diff < 0:
            return self.min_val
        return self.min_val + diff

    def getMin(self) -> int:
        """Get minimum element."""
        return self.min_val


def minstack_verbose(operations, values):
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 60)
    print("Min Stack - Detailed Walkthrough")
    print("=" * 60)
    print(f"Operations: {operations}")
    print(f"Values: {values}")
    print("=" * 60)

    minStack = None
    results = []

    for i, (op, val) in enumerate(zip(operations, values)):
        print(f"\nStep {i + 1}: {op}{val if val else '()'}")
        print("-" * 40)

        if op == "MinStack":
            minStack = MinStack()
            results.append(None)
            print("✓ MinStack initialized")
            print(f"  main_stack: []")
            print(f"  min_stack:  []")

        elif op == "push":
            value = val[0]
            minStack.push(value)
            results.append(None)
            print(f"✓ Pushed {value}")
            print(f"  main_stack: {minStack.main_stack}")
            print(f"  min_stack:  {minStack.min_stack}")
            print(f"  Current min: {minStack.getMin()}")

        elif op == "pop":
            popped = minStack.top()
            minStack.pop()
            results.append(None)
            print(f"✓ Popped {popped}")
            print(f"  main_stack: {minStack.main_stack}")
            print(f"  min_stack:  {minStack.min_stack}")
            if minStack.main_stack:
                print(f"  Current min: {minStack.getMin()}")

        elif op == "top":
            result = minStack.top()
            results.append(result)
            print(f"✓ Top element: {result}")
            print(f"  main_stack: {minStack.main_stack}")

        elif op == "getMin":
            result = minStack.getMin()
            results.append(result)
            print(f"✓ Minimum element: {result}")
            print(f"  min_stack: {minStack.min_stack}")

    print("\n" + "=" * 60)
    print(f"Final results: {results}")
    print("=" * 60)

    return results


# Test cases
if __name__ == "__main__":
    print("Testing Min Stack:")
    print("=" * 60)

    # Test 1: Example from problem
    print("\n✓ Test 1: Basic operations")
    minStack1 = MinStack()
    minStack1.push(-2)
    minStack1.push(0)
    minStack1.push(-3)
    assert minStack1.getMin() == -3
    minStack1.pop()
    assert minStack1.top() == 0
    assert minStack1.getMin() == -2
    print("  [-2,0,-3] → getMin=-3, pop, top=0, getMin=-2")

    # Test 2: Optimized version
    print("✓ Test 2: Optimized version")
    minStack2 = MinStackOptimized()
    minStack2.push(-2)
    minStack2.push(0)
    minStack2.push(-3)
    assert minStack2.getMin() == -3
    minStack2.pop()
    assert minStack2.getMin() == -2
    print("  Same behavior with tuple storage")

    # Test 3: All same values
    print("✓ Test 3: All same values")
    minStack3 = MinStack()
    minStack3.push(5)
    minStack3.push(5)
    minStack3.push(5)
    assert minStack3.getMin() == 5
    minStack3.pop()
    assert minStack3.getMin() == 5
    print("  [5,5,5] → getMin=5 always")

    # Test 4: Increasing values
    print("✓ Test 4: Increasing values")
    minStack4 = MinStack()
    minStack4.push(1)
    minStack4.push(2)
    minStack4.push(3)
    assert minStack4.getMin() == 1
    minStack4.pop()
    assert minStack4.getMin() == 1
    print("  [1,2,3] → getMin=1 always")

    # Test 5: Decreasing values
    print("✓ Test 5: Decreasing values")
    minStack5 = MinStack()
    minStack5.push(3)
    minStack5.push(2)
    minStack5.push(1)
    assert minStack5.getMin() == 1
    minStack5.pop()
    assert minStack5.getMin() == 2
    minStack5.pop()
    assert minStack5.getMin() == 3
    print("  [3,2,1] → getMin updates on each pop")

    # Test 6: Negative numbers
    print("✓ Test 6: Negative numbers")
    minStack6 = MinStack()
    minStack6.push(-5)
    minStack6.push(-10)
    minStack6.push(-3)
    assert minStack6.getMin() == -10
    minStack6.pop()
    assert minStack6.getMin() == -10
    print("  [-5,-10,-3] → getMin=-10")

    # Test 7: Single element
    print("✓ Test 7: Single element")
    minStack7 = MinStack()
    minStack7.push(42)
    assert minStack7.getMin() == 42
    assert minStack7.top() == 42
    print("  [42] → getMin=top=42")

    # Test 8: Push/pop/push pattern
    print("✓ Test 8: Push/pop/push pattern")
    minStack8 = MinStack()
    minStack8.push(1)
    minStack8.push(2)
    minStack8.pop()
    minStack8.push(3)
    assert minStack8.getMin() == 1
    assert minStack8.top() == 3
    print("  [1,2] → pop → [1,3] → getMin=1, top=3")

    # Test 9: Large numbers
    print("✓ Test 9: Large numbers")
    minStack9 = MinStack()
    minStack9.push(2147483647)  # INT_MAX
    minStack9.push(-2147483648)  # INT_MIN
    assert minStack9.getMin() == -2147483648
    minStack9.pop()
    assert minStack9.getMin() == 2147483647
    print("  [INT_MAX, INT_MIN] → handles edge values")

    # Test 10: Many operations
    print("✓ Test 10: Many operations")
    minStack10 = MinStack()
    for i in range(100):
        minStack10.push(i % 10)
    assert minStack10.getMin() == 0
    for _ in range(50):
        minStack10.pop()
    assert minStack10.getMin() == 0
    print("  100 pushes, 50 pops → maintains correctness")

    # Test 11: Alternating min updates
    print("✓ Test 11: Alternating min updates")
    minStack11 = MinStack()
    minStack11.push(5)
    minStack11.push(1)
    minStack11.push(10)
    minStack11.push(0)
    assert minStack11.getMin() == 0
    minStack11.pop()
    assert minStack11.getMin() == 1
    minStack11.pop()
    assert minStack11.getMin() == 1
    minStack11.pop()
    assert minStack11.getMin() == 5
    print("  [5,1,10,0] → min updates: 0→1→1→5")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    operations = ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
    values = [[], [-2], [0], [-3], [], [], [], []]
    minstack_verbose(operations, values)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Solution 1: Two Stacks (Recommended)")
    print("  Time: O(1) for all operations")
    print("    - push: O(1) - two array appends")
    print("    - pop: O(1) - two array pops")
    print("    - top: O(1) - array access")
    print("    - getMin: O(1) - array access")
    print("  Space: O(n) - two stacks of size n")
    print("    - main_stack: n elements")
    print("    - min_stack: n elements (worst case)")
    print("\nSolution 2: Optimized (Tuple Storage)")
    print("  Time: O(1) for all operations")
    print("  Space: O(n) - single stack with tuples")
    print("    - Same total space, different organization")
    print("\nSolution 3: Single Stack (Difference Encoding)")
    print("  Time: O(1) for all operations")
    print("  Space: O(n) - single stack")
    print("    - More complex, harder to debug")
    print("    - Not recommended for interviews")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Parallel Stack Technique:")
    print("   - Maintain auxiliary data structure in sync with main stack")
    print("   - Each level of min_stack stores min of all elements below")
    print("   - WHY it works: min_stack[i] = min of stack[0..i]")
    print("\n2. Push Operation:")
    print("   - Always push to main_stack")
    print("   - Push min(new_val, current_min) to min_stack")
    print("   - This ensures min_stack top is always current minimum")
    print("\n3. Pop Operation:")
    print("   - Pop from BOTH stacks in sync")
    print("   - This maintains the parallel structure")
    print("   - After pop, new top of min_stack is new minimum")
    print("\n4. Trade-offs:")
    print("   - Time vs Space: O(1) time costs O(n) extra space")
    print("   - Alternative: O(log n) time with single stack + find min")
    print("   - Our choice: Optimize for time (interview standard)")

    print("\n" + "=" * 60)
    print("Visual Example - Parallel Stacks:")
    print("=" * 60)
    print("Operation    main_stack    min_stack")
    print("-" * 40)
    print("push(-2)     [-2]          [-2]")
    print("push(0)      [-2,0]        [-2,-2]")
    print("push(-3)     [-2,0,-3]     [-2,-2,-3]")
    print("getMin()     [-2,0,-3]     [-2,-2,-3]  → return -3")
    print("pop()        [-2,0]        [-2,-2]")
    print("top()        [-2,0]        [-2,-2]     → return 0")
    print("getMin()     [-2,0]        [-2,-2]     → return -2")
    print("\nKey observation: min_stack[-1] always equals")
    print("min(main_stack[0..len-1])")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Only storing min when it changes → breaks on pop")
    print("✓ Store min at every level for correct pop behavior")
    print("\n❌ Using single variable for min → can't restore after pop")
    print("✓ Use stack to maintain history of minimums")
    print("\n❌ Comparing with <= instead of min() → duplicates break")
    print("✓ Use min(val, current_min) to handle duplicates")
    print("\n❌ Not handling empty stack in getMin → crash")
    print("✓ Problem guarantees non-empty, but check in real code")
    print("\n❌ Forgetting to pop from both stacks → stacks go out of sync")
    print("✓ Always pop from both in parallel")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start with two stacks approach (clearest solution)")
    print("• Explain the parallel stack technique clearly")
    print("• Draw the stacks side-by-side for visualization")
    print("• Mention O(1) time for all operations prominently")
    print("• Discuss space trade-off: O(n) extra for O(1) getMin")
    print("• Walk through push/pop maintaining sync carefully")
    print("• Test with edge cases: single element, all same, decreasing")
    print("• If asked to optimize: mention tuple approach")
    print("• Avoid difference encoding unless specifically asked")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: Can you optimize space usage?")
    print("A: Use tuple approach - only store (val, min) in single stack.")
    print("   Same worst-case space but better average case.")
    print("\nQ: What about MaxStack?")
    print("A: Identical approach with max_stack instead of min_stack.")
    print("   Replace min() with max() in push operation.")
    print("\nQ: Can you support getMax AND getMin?")
    print("A: Use three stacks: main, min_stack, max_stack.")
    print("   O(1) time, O(3n) = O(n) space.")
    print("\nQ: What if pop/top/getMin might be called on empty stack?")
    print("A: Add if not self.stack: raise IndexError('empty stack')")
    print("   But problem guarantees non-empty calls.")
    print("\nQ: How would you implement this with a linked list?")
    print("A: Each node stores (val, min). Push adds to head.")
    print("   Same time complexity, slightly more space overhead.")
    print("\nQ: Can you do better than O(n) space?")
    print("A: No, for O(1) worst-case time on all ops, need O(n) space.")
    print("   Could do O(1) space with O(n) getMin, but defeats purpose.")

    print("\n" + "=" * 60)
    print("Comparison: Different Approaches")
    print("=" * 60)
    print("| Approach           | Time (all ops) | Space | Complexity |")
    print("|--------------------|----------------|-------|------------|")
    print("| Two Stacks         | O(1)           | O(n)  | Low        |")
    print("| Tuple Storage      | O(1)           | O(n)  | Medium     |")
    print("| Difference Encode  | O(1)           | O(n)  | High       |")
    print("| Single Var Min     | O(1)/O(n)*     | O(1)  | Low        |")
    print("\n* Single variable min: O(n) getMin after pop, not acceptable")
    print("\nVerdict: Two stacks is the BEST interview solution!")
    print("  - Clearest to explain")
    print("  - Easiest to code")
    print("  - Meets all requirements")
    print("  - Standard approach taught in algorithms courses")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 716: Max Stack (same technique with max)")
    print("• LC 232: Implement Queue using Stacks (two stacks)")
    print("• LC 225: Implement Stack using Queues (reverse problem)")
    print("• LC 895: Maximum Frequency Stack (frequency tracking)")
    print("• LC 1381: Design a Stack With Increment Operation")
    print("• LC 146: LRU Cache (design problem with multiple ops)")

    print("\n" + "=" * 60)
    print("Why This Problem Matters:")
    print("=" * 60)
    print("✓ Fundamental data structure design pattern")
    print("✓ Teaches auxiliary data structure technique")
    print("✓ Common in real systems (monitoring, analytics)")
    print("✓ Tests understanding of time/space trade-offs")
    print("✓ Appears in 90% of coding interview question banks")
    print("✓ Building block for more complex designs")
    print("✓ Demonstrates the 'parallel state' design pattern")

    print("\n" + "=" * 60)
    print("Real-World Applications:")
    print("=" * 60)
    print("• Stock price monitoring (min/max tracking)")
    print("• Browser history with metadata")
    print("• Undo/redo with state snapshots")
    print("• Expression evaluation with error bounds")
    print("• Game state with score tracking")
    print("• Database query optimization (min/max statistics)")
