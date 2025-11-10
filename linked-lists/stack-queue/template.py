"""
Stack and Queue Template - Practice File

TODO: Implement stack and queue algorithms
- Stack implementation (list, deque, linked list)
- Queue implementation (deque, linked list)
- Monotonic stack pattern
- Valid parentheses
- Min/Max stack
- BFS pattern
- Expression evaluation
- Sliding window with deque
- Circular queue
"""


# ============================================================================
# PART 1: BASIC STACK IMPLEMENTATION
# ============================================================================


class StackList:
    """
    Stack using Python list.

    Pros: Simple, built-in
    Cons: Amortized O(1) for dynamic array resizing
    """

    def __init__(self):
        # TODO: Initialize empty list
        #     self.items = []
        pass

    def push(self, x):
        """Add element to top of stack."""
        # TODO: Append to list
        #     self.items.append(x)
        pass

    def pop(self):
        """Remove and return top element."""
        # TODO: Check if empty, then pop
        #     if self.is_empty():
        #         raise IndexError("pop from empty stack")
        #     return self.items.pop()
        pass

    def peek(self):
        """View top element without removing."""
        # TODO: Check if empty, return last element
        #     if self.is_empty():
        #         raise IndexError("peek from empty stack")
        #     return self.items[-1]
        pass

    def is_empty(self):
        """Check if stack is empty."""
        # TODO: Return True if length is 0
        #     return len(self.items) == 0
        pass

    def size(self):
        """Return number of elements."""
        # TODO: Return length
        #     return len(self.items)
        pass


class StackLinkedList:
    """
    Stack using linked list.

    Pros: True O(1) operations, no resizing
    Cons: Extra space for node pointers
    """

    class Node:
        def __init__(self, val, next=None):
            self.val = val
            self.next = next

    def __init__(self):
        # TODO: Initialize head pointer
        #     self.head = None
        #     self._size = 0
        pass

    def push(self, x):
        """Add element to top of stack."""
        # TODO: Create new node pointing to current head
        #     self.head = self.Node(x, self.head)
        #     self._size += 1
        pass

    def pop(self):
        """Remove and return top element."""
        # TODO: Check if empty, remove head
        #     if self.is_empty():
        #         raise IndexError("pop from empty stack")
        #     val = self.head.val
        #     self.head = self.head.next
        #     self._size -= 1
        #     return val
        pass

    def peek(self):
        """View top element without removing."""
        # TODO: Check if empty, return head value
        #     if self.is_empty():
        #         raise IndexError("peek from empty stack")
        #     return self.head.val
        pass

    def is_empty(self):
        """Check if stack is empty."""
        # TODO: Return True if head is None
        #     return self.head is None
        pass

    def size(self):
        """Return number of elements."""
        # TODO: Return size
        #     return self._size
        pass


# ============================================================================
# PART 2: BASIC QUEUE IMPLEMENTATION
# ============================================================================


class QueueDeque:
    """
    Queue using collections.deque (RECOMMENDED).

    Pros: O(1) operations on both ends
    Cons: None - this is the best choice for queue in Python!
    """

    def __init__(self):
        # TODO: Import deque and initialize
        #     from collections import deque
        #     self.items = deque()
        pass

    def enqueue(self, x):
        """Add element to rear of queue."""
        # TODO: Append to deque
        #     self.items.append(x)
        pass

    def dequeue(self):
        """Remove and return front element."""
        # TODO: Check if empty, then popleft
        #     if self.is_empty():
        #         raise IndexError("dequeue from empty queue")
        #     return self.items.popleft()
        pass

    def peek(self):
        """View front element without removing."""
        # TODO: Check if empty, return first element
        #     if self.is_empty():
        #         raise IndexError("peek from empty queue")
        #     return self.items[0]
        pass

    def is_empty(self):
        """Check if queue is empty."""
        # TODO: Return True if length is 0
        #     return len(self.items) == 0
        pass

    def size(self):
        """Return number of elements."""
        # TODO: Return length
        #     return len(self.items)
        pass


class QueueLinkedList:
    """
    Queue using linked list.

    Pros: True O(1) operations
    Cons: Extra space for pointers
    """

    class Node:
        def __init__(self, val, next=None):
            self.val = val
            self.next = next

    def __init__(self):
        # TODO: Initialize head and tail pointers
        #     self.head = None
        #     self.tail = None
        #     self._size = 0
        pass

    def enqueue(self, x):
        """Add element to rear of queue."""
        # TODO: Create new node and update tail
        #     new_node = self.Node(x)
        #     if self.is_empty():
        #         self.head = self.tail = new_node
        #     else:
        #         self.tail.next = new_node
        #         self.tail = new_node
        #     self._size += 1
        pass

    def dequeue(self):
        """Remove and return front element."""
        # TODO: Check if empty, remove head
        #     if self.is_empty():
        #         raise IndexError("dequeue from empty queue")
        #     val = self.head.val
        #     self.head = self.head.next
        #     if self.head is None:
        #         self.tail = None
        #     self._size -= 1
        #     return val
        pass

    def peek(self):
        """View front element without removing."""
        # TODO: Check if empty, return head value
        #     if self.is_empty():
        #         raise IndexError("peek from empty queue")
        #     return self.head.val
        pass

    def is_empty(self):
        """Check if queue is empty."""
        # TODO: Return True if head is None
        #     return self.head is None
        pass

    def size(self):
        """Return number of elements."""
        # TODO: Return size
        #     return self._size
        pass


# ============================================================================
# PART 3: CIRCULAR QUEUE
# ============================================================================


class CircularQueue:
    """
    Fixed-size circular queue using array.

    Key insight: Use modulo for wraparound.
    """

    def __init__(self, k):
        # TODO: Initialize array and pointers
        #     self.queue = [0] * k
        #     self.head = 0
        #     self.tail = -1
        #     self.size = 0
        #     self.capacity = k
        pass

    def enQueue(self, value):
        """Insert element into circular queue."""
        # TODO: Check if full, update tail with modulo
        #     if self.isFull():
        #         return False
        #     self.tail = (self.tail + 1) % self.capacity
        #     self.queue[self.tail] = value
        #     self.size += 1
        #     return True
        pass

    def deQueue(self):
        """Delete element from circular queue."""
        # TODO: Check if empty, update head with modulo
        #     if self.isEmpty():
        #         return False
        #     self.head = (self.head + 1) % self.capacity
        #     self.size -= 1
        #     return True
        pass

    def Front(self):
        """Get front item."""
        # TODO: Check if empty, return element at head
        #     return -1 if self.isEmpty() else self.queue[self.head]
        pass

    def Rear(self):
        """Get rear item."""
        # TODO: Check if empty, return element at tail
        #     return -1 if self.isEmpty() else self.queue[self.tail]
        pass

    def isEmpty(self):
        """Check if queue is empty."""
        # TODO: Return True if size is 0
        #     return self.size == 0
        pass

    def isFull(self):
        """Check if queue is full."""
        # TODO: Return True if size equals capacity
        #     return self.size == self.capacity
        pass


# ============================================================================
# PART 4: MIN/MAX STACK
# ============================================================================


class MinStack:
    """
    Stack with O(1) getMin operation.

    Approach: Maintain parallel stack of minimums.
    """

    def __init__(self):
        # TODO: Initialize two stacks
        #     self.stack = []
        #     self.min_stack = []
        pass

    def push(self, val):
        """Push element onto stack."""
        # TODO: Push to both stacks
        #     self.stack.append(val)
        #     if not self.min_stack:
        #         self.min_stack.append(val)
        #     else:
        #         self.min_stack.append(min(val, self.min_stack[-1]))
        pass

    def pop(self):
        """Remove element from stack."""
        # TODO: Pop from both stacks
        #     self.stack.pop()
        #     self.min_stack.pop()
        pass

    def top(self):
        """Get top element."""
        # TODO: Return top of main stack
        #     return self.stack[-1]
        pass

    def getMin(self):
        """Get minimum element in O(1)."""
        # TODO: Return top of min stack
        #     return self.min_stack[-1]
        pass


class MaxStack:
    """
    Stack with O(1) getMax operation.

    Approach: Same as MinStack but track maximum.
    """

    def __init__(self):
        # TODO: Initialize two stacks
        #     self.stack = []
        #     self.max_stack = []
        pass

    def push(self, val):
        """Push element onto stack."""
        # TODO: Push to both stacks
        #     self.stack.append(val)
        #     if not self.max_stack:
        #         self.max_stack.append(val)
        #     else:
        #         self.max_stack.append(max(val, self.max_stack[-1]))
        pass

    def pop(self):
        """Remove element from stack."""
        # TODO: Pop from both stacks
        #     self.stack.pop()
        #     self.max_stack.pop()
        pass

    def top(self):
        """Get top element."""
        # TODO: Return top of main stack
        #     return self.stack[-1]
        pass

    def getMax(self):
        """Get maximum element in O(1)."""
        # TODO: Return top of max stack
        #     return self.max_stack[-1]
        pass


# ============================================================================
# PART 5: MONOTONIC STACK PATTERN
# ============================================================================


def next_greater_element(nums):
    """
    Find next greater element for each element.

    Time: O(n) - each element pushed and popped once
    Space: O(n) - stack size

    Key insight: Maintain stack of indices in decreasing order of values.
    """
    # TODO: Initialize result and stack
    #     result = [-1] * len(nums)
    #     stack = []  # Store indices

    # TODO: Process each element
    #     for i in range(len(nums)):
    #         # Pop elements smaller than current
    #         while stack and nums[stack[-1]] < nums[i]:
    #             idx = stack.pop()
    #             result[idx] = nums[i]
    #
    #         stack.append(i)

    # TODO: Return result
    #     return result

    pass


def next_greater_element_circular(nums):
    """
    Find next greater element in circular array.

    Time: O(n)
    Space: O(n)

    Key insight: Iterate twice to handle circular nature.
    """
    # TODO: Initialize result and stack
    #     n = len(nums)
    #     result = [-1] * n
    #     stack = []

    # TODO: Iterate twice
    #     for i in range(2 * n):
    #         idx = i % n
    #
    #         # Pop elements smaller than current
    #         while stack and nums[stack[-1]] < nums[idx]:
    #             result[stack.pop()] = nums[idx]
    #
    #         # Only push during first iteration
    #         if i < n:
    #             stack.append(idx)

    # TODO: Return result
    #     return result

    pass


def daily_temperatures(temperatures):
    """
    Find how many days until warmer temperature.

    Time: O(n)
    Space: O(n)

    Example: [73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]
    """
    # TODO: Initialize result and stack
    #     result = [0] * len(temperatures)
    #     stack = []  # Store indices

    # TODO: Process each day
    #     for i in range(len(temperatures)):
    #         # Pop colder days
    #         while stack and temperatures[stack[-1]] < temperatures[i]:
    #             idx = stack.pop()
    #             result[idx] = i - idx
    #
    #         stack.append(i)

    # TODO: Return result
    #     return result

    pass


# ============================================================================
# PART 6: VALID PARENTHESES PATTERN
# ============================================================================


def is_valid_parentheses(s):
    """
    Check if parentheses/brackets are valid.

    Time: O(n)
    Space: O(n)

    Example: "({[]})" → True, "([)]" → False
    """
    # TODO: Initialize stack and pairs mapping
    #     stack = []
    #     pairs = {'(': ')', '[': ']', '{': '}'}

    # TODO: Process each character
    #     for char in s:
    #         if char in pairs:  # Opening bracket
    #             stack.append(char)
    #         else:  # Closing bracket
    #             if not stack or pairs[stack.pop()] != char:
    #                 return False

    # TODO: Check if stack is empty
    #     return len(stack) == 0

    pass


def remove_outer_parentheses(s):
    """
    Remove outermost parentheses from each primitive string.

    Time: O(n)
    Space: O(n)

    Example: "(()())(())" → "()()()"
    """
    # TODO: Initialize result and counter
    #     result = []
    #     count = 0

    # TODO: Process each character
    #     for char in s:
    #         if char == '(':
    #             if count > 0:  # Not outermost
    #                 result.append(char)
    #             count += 1
    #         else:  # char == ')'
    #             count -= 1
    #             if count > 0:  # Not outermost
    #                 result.append(char)

    # TODO: Return result
    #     return ''.join(result)

    pass


# ============================================================================
# PART 7: EXPRESSION EVALUATION
# ============================================================================


def eval_rpn(tokens):
    """
    Evaluate Reverse Polish Notation (postfix expression).

    Time: O(n)
    Space: O(n)

    Example: ["2","1","+","3","*"] → ((2+1)*3) = 9
    """
    # TODO: Initialize stack
    #     stack = []

    # TODO: Process each token
    #     for token in tokens:
    #         if token in ['+', '-', '*', '/']:
    #             # Pop two operands
    #             b = stack.pop()
    #             a = stack.pop()
    #
    #             # Compute and push result
    #             if token == '+':
    #                 stack.append(a + b)
    #             elif token == '-':
    #                 stack.append(a - b)
    #             elif token == '*':
    #                 stack.append(a * b)
    #             else:  # division
    #                 stack.append(int(a / b))  # Truncate toward zero
    #         else:
    #             stack.append(int(token))

    # TODO: Return result
    #     return stack[0]

    pass


def calculate_basic(s):
    """
    Basic calculator: addition and subtraction with parentheses.

    Time: O(n)
    Space: O(n)

    Example: "(1+(4+5+2)-3)+(6+8)" → 23
    """
    # TODO: Initialize stack and variables
    #     stack = []
    #     num = 0
    #     sign = 1
    #     result = 0

    # TODO: Process each character
    #     for char in s:
    #         if char.isdigit():
    #             num = num * 10 + int(char)
    #         elif char == '+':
    #             result += sign * num
    #             num = 0
    #             sign = 1
    #         elif char == '-':
    #             result += sign * num
    #             num = 0
    #             sign = -1
    #         elif char == '(':
    #             # Push current result and sign
    #             stack.append(result)
    #             stack.append(sign)
    #             result = 0
    #             sign = 1
    #         elif char == ')':
    #             result += sign * num
    #             num = 0
    #             # Pop sign and previous result
    #             result *= stack.pop()  # Sign before '('
    #             result += stack.pop()  # Result before '('

    # TODO: Add remaining number and return
    #     return result + sign * num

    pass


# ============================================================================
# PART 8: BFS PATTERN
# ============================================================================


def bfs_level_order(root):
    """
    Level-order traversal of binary tree.

    Time: O(n)
    Space: O(n)

    Returns: [[level0 values], [level1 values], ...]
    """
    # TODO: Import deque
    #     from collections import deque

    # TODO: Handle empty tree
    #     if not root:
    #         return []

    # TODO: Initialize queue and result
    #     queue = deque([root])
    #     result = []

    # TODO: Process each level
    #     while queue:
    #         level_size = len(queue)
    #         level_values = []
    #
    #         for _ in range(level_size):
    #             node = queue.popleft()
    #             level_values.append(node.val)
    #
    #             if node.left:
    #                 queue.append(node.left)
    #             if node.right:
    #                 queue.append(node.right)
    #
    #         result.append(level_values)

    # TODO: Return result
    #     return result

    pass


def bfs_shortest_path(grid):
    """
    Find shortest path in grid from top-left to bottom-right.

    Time: O(m * n)
    Space: O(m * n)

    Returns: shortest path length or -1 if no path
    """
    # TODO: Import deque
    #     from collections import deque

    # TODO: Handle edge cases
    #     if not grid or not grid[0] or grid[0][0] == 1:
    #         return -1

    # TODO: Initialize
    #     m, n = len(grid), len(grid[0])
    #     queue = deque([(0, 0, 1)])  # (row, col, distance)
    #     visited = {(0, 0)}
    #     directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    # TODO: BFS
    #     while queue:
    #         row, col, dist = queue.popleft()
    #
    #         # Check if reached destination
    #         if row == m - 1 and col == n - 1:
    #             return dist
    #
    #         # Explore neighbors
    #         for dr, dc in directions:
    #             r, c = row + dr, col + dc
    #
    #             if (0 <= r < m and 0 <= c < n and
    #                 grid[r][c] == 0 and (r, c) not in visited):
    #                 visited.add((r, c))
    #                 queue.append((r, c, dist + 1))

    # TODO: Return -1 if no path
    #     return -1

    pass


# ============================================================================
# PART 9: SLIDING WINDOW WITH DEQUE
# ============================================================================


def max_sliding_window(nums, k):
    """
    Find maximum in each sliding window of size k.

    Time: O(n) - each element added and removed once
    Space: O(k) - deque size

    Key insight: Maintain deque of indices in decreasing order of values.
    """
    # TODO: Import deque
    #     from collections import deque

    # TODO: Initialize
    #     result = []
    #     dq = deque()  # Store indices

    # TODO: Process each element
    #     for i in range(len(nums)):
    #         # Remove elements outside window
    #         if dq and dq[0] < i - k + 1:
    #             dq.popleft()
    #
    #         # Remove smaller elements (they'll never be max)
    #         while dq and nums[dq[-1]] < nums[i]:
    #             dq.pop()
    #
    #         dq.append(i)
    #
    #         # Add to result when window is full
    #         if i >= k - 1:
    #             result.append(nums[dq[0]])

    # TODO: Return result
    #     return result

    pass


def min_sliding_window(nums, k):
    """
    Find minimum in each sliding window of size k.

    Time: O(n)
    Space: O(k)

    Same as max_sliding_window but maintain increasing order.
    """
    # TODO: Import deque
    #     from collections import deque

    # TODO: Initialize
    #     result = []
    #     dq = deque()

    # TODO: Process each element
    #     for i in range(len(nums)):
    #         # Remove elements outside window
    #         if dq and dq[0] < i - k + 1:
    #             dq.popleft()
    #
    #         # Remove larger elements (maintain increasing order)
    #         while dq and nums[dq[-1]] > nums[i]:
    #             dq.pop()
    #
    #         dq.append(i)
    #
    #         # Add to result when window is full
    #         if i >= k - 1:
    #             result.append(nums[dq[0]])

    # TODO: Return result
    #     return result

    pass


# ============================================================================
# PART 10: IMPLEMENT QUEUE USING STACKS
# ============================================================================


class QueueUsingStacks:
    """
    Implement queue using two stacks.

    Approach: Use one stack for enqueue, another for dequeue.
    Amortized O(1) for all operations.
    """

    def __init__(self):
        # TODO: Initialize two stacks
        #     self.stack_in = []   # For enqueue
        #     self.stack_out = []  # For dequeue
        pass

    def push(self, x):
        """Enqueue element."""
        # TODO: Push to stack_in
        #     self.stack_in.append(x)
        pass

    def pop(self):
        """Dequeue element."""
        # TODO: Move elements if stack_out is empty
        #     self._move()
        #     return self.stack_out.pop()
        pass

    def peek(self):
        """Get front element."""
        # TODO: Move elements if stack_out is empty
        #     self._move()
        #     return self.stack_out[-1]
        pass

    def empty(self):
        """Check if queue is empty."""
        # TODO: Check both stacks
        #     return not self.stack_in and not self.stack_out
        pass

    def _move(self):
        """Move elements from stack_in to stack_out."""
        # TODO: Move if stack_out is empty
        #     if not self.stack_out:
        #         while self.stack_in:
        #             self.stack_out.append(self.stack_in.pop())
        pass


# ============================================================================
# PART 11: IMPLEMENT STACK USING QUEUES
# ============================================================================


class StackUsingQueues:
    """
    Implement stack using single queue.

    Approach: Rotate queue after each push to maintain LIFO order.
    """

    def __init__(self):
        # TODO: Import deque and initialize
        #     from collections import deque
        #     self.queue = deque()
        pass

    def push(self, x):
        """Push element onto stack."""
        # TODO: Add to queue and rotate
        #     self.queue.append(x)
        #     # Rotate queue to put new element at front
        #     for _ in range(len(self.queue) - 1):
        #         self.queue.append(self.queue.popleft())
        pass

    def pop(self):
        """Remove element from stack."""
        # TODO: Pop from front
        #     return self.queue.popleft()
        pass

    def top(self):
        """Get top element."""
        # TODO: Return front element
        #     return self.queue[0]
        pass

    def empty(self):
        """Check if stack is empty."""
        # TODO: Check queue length
        #     return len(self.queue) == 0
        pass


# ============================================================================
# TEST CASES
# ============================================================================


if __name__ == "__main__":
    print("Testing Stack and Queue Implementations:")
    print("=" * 60)

    # Test 1: Stack (list)
    stack = StackList()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.pop() == 3
    assert stack.peek() == 2
    assert stack.size() == 2
    print("✓ Test 1: Stack (list) basic operations")

    # Test 2: Stack (linked list)
    stack_ll = StackLinkedList()
    stack_ll.push(1)
    stack_ll.push(2)
    stack_ll.push(3)
    assert stack_ll.pop() == 3
    assert stack_ll.peek() == 2
    assert stack_ll.size() == 2
    print("✓ Test 2: Stack (linked list) basic operations")

    # Test 3: Queue (deque)
    queue = QueueDeque()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    assert queue.dequeue() == 1
    assert queue.peek() == 2
    assert queue.size() == 2
    print("✓ Test 3: Queue (deque) basic operations")

    # Test 4: Queue (linked list)
    queue_ll = QueueLinkedList()
    queue_ll.enqueue(1)
    queue_ll.enqueue(2)
    queue_ll.enqueue(3)
    assert queue_ll.dequeue() == 1
    assert queue_ll.peek() == 2
    assert queue_ll.size() == 2
    print("✓ Test 4: Queue (linked list) basic operations")

    # Test 5: Circular Queue
    cq = CircularQueue(3)
    assert cq.enQueue(1) == True
    assert cq.enQueue(2) == True
    assert cq.enQueue(3) == True
    assert cq.enQueue(4) == False  # Full
    assert cq.Rear() == 3
    assert cq.isFull() == True
    assert cq.deQueue() == True
    assert cq.enQueue(4) == True
    assert cq.Rear() == 4
    print("✓ Test 5: Circular Queue")

    # Test 6: MinStack
    min_stack = MinStack()
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    assert min_stack.getMin() == -3
    min_stack.pop()
    assert min_stack.top() == 0
    assert min_stack.getMin() == -2
    print("✓ Test 6: MinStack")

    # Test 7: MaxStack
    max_stack = MaxStack()
    max_stack.push(5)
    max_stack.push(1)
    max_stack.push(8)
    assert max_stack.getMax() == 8
    max_stack.pop()
    assert max_stack.top() == 1
    assert max_stack.getMax() == 5
    print("✓ Test 7: MaxStack")

    # Test 8: Next Greater Element
    nums8 = [2, 1, 2, 4, 3]
    result8 = next_greater_element(nums8)
    assert result8 == [4, 2, 4, -1, -1]
    print("✓ Test 8: Next Greater Element → [4,2,4,-1,-1]")

    # Test 9: Next Greater Element Circular
    nums9 = [1, 2, 1]
    result9 = next_greater_element_circular(nums9)
    assert result9 == [2, -1, 2]
    print("✓ Test 9: Next Greater Element Circular → [2,-1,2]")

    # Test 10: Daily Temperatures
    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    result10 = daily_temperatures(temps)
    assert result10 == [1, 1, 4, 2, 1, 1, 0, 0]
    print("✓ Test 10: Daily Temperatures → [1,1,4,2,1,1,0,0]")

    # Test 11: Valid Parentheses
    assert is_valid_parentheses("()[]{}") == True
    assert is_valid_parentheses("([)]") == False
    assert is_valid_parentheses("{[]}") == True
    print("✓ Test 11: Valid Parentheses")

    # Test 12: Remove Outer Parentheses
    assert remove_outer_parentheses("(()())(())") == "()()()"
    assert remove_outer_parentheses("(()())(())(()(()))") == "()()()()(())"
    print("✓ Test 12: Remove Outer Parentheses")

    # Test 13: Evaluate RPN
    tokens13 = ["2", "1", "+", "3", "*"]
    assert eval_rpn(tokens13) == 9
    tokens13b = ["4", "13", "5", "/", "+"]
    assert eval_rpn(tokens13b) == 6
    print("✓ Test 13: Evaluate RPN → 9, 6")

    # Test 14: Basic Calculator
    assert calculate_basic("1 + 1") == 2
    assert calculate_basic("(1+(4+5+2)-3)+(6+8)") == 23
    print("✓ Test 14: Basic Calculator → 2, 23")

    # Test 15: Max Sliding Window
    nums15 = [1, 3, -1, -3, 5, 3, 6, 7]
    result15 = max_sliding_window(nums15, 3)
    assert result15 == [3, 3, 5, 5, 6, 7]
    print("✓ Test 15: Max Sliding Window → [3,3,5,5,6,7]")

    # Test 16: Min Sliding Window
    nums16 = [1, 3, -1, -3, 5, 3, 6, 7]
    result16 = min_sliding_window(nums16, 3)
    assert result16 == [-1, -3, -3, -3, 3, 3]
    print("✓ Test 16: Min Sliding Window → [-1,-3,-3,-3,3,3]")

    # Test 17: Queue Using Stacks
    q = QueueUsingStacks()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() == False
    print("✓ Test 17: Queue Using Stacks")

    # Test 18: Stack Using Queues
    s = StackUsingQueues()
    s.push(1)
    s.push(2)
    assert s.top() == 2
    assert s.pop() == 2
    assert s.empty() == False
    print("✓ Test 18: Stack Using Queues")

    # Test 19: Empty stack pop error
    try:
        empty_stack = StackList()
        empty_stack.pop()
        assert False, "Should raise IndexError"
    except IndexError:
        print("✓ Test 19: Empty stack pop raises error")

    # Test 20: Empty queue dequeue error
    try:
        empty_queue = QueueDeque()
        empty_queue.dequeue()
        assert False, "Should raise IndexError"
    except IndexError:
        print("✓ Test 20: Empty queue dequeue raises error")

    # Test 21: Circular queue full
    cq21 = CircularQueue(2)
    cq21.enQueue(1)
    cq21.enQueue(2)
    assert cq21.enQueue(3) == False
    print("✓ Test 21: Circular queue full")

    # Test 22: Valid parentheses edge cases
    assert is_valid_parentheses("") == True
    assert is_valid_parentheses("(") == False
    assert is_valid_parentheses(")") == False
    print("✓ Test 22: Valid parentheses edge cases")

    # Test 23: Next greater with all same
    nums23 = [5, 5, 5, 5]
    result23 = next_greater_element(nums23)
    assert result23 == [-1, -1, -1, -1]
    print("✓ Test 23: Next greater with all same → all -1")

    # Test 24: Daily temperatures all decreasing
    temps24 = [5, 4, 3, 2, 1]
    result24 = daily_temperatures(temps24)
    assert result24 == [0, 0, 0, 0, 0]
    print("✓ Test 24: Daily temperatures all decreasing → all 0")

    # Test 25: Max sliding window k=1
    nums25 = [1, 3, -1]
    result25 = max_sliding_window(nums25, 1)
    assert result25 == [1, 3, -1]
    print("✓ Test 25: Max sliding window k=1 → same array")

    print("\nAll tests passed! 🎉")
