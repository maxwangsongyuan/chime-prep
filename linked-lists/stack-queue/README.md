# Stack & Queue

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High

## What are Stacks and Queues?

**Stack** and **Queue** are fundamental linear data structures that restrict how elements are added and removed.

**Stack (LIFO - Last In, First Out)**:
- Like a stack of plates: add to top, remove from top
- Operations: push (add), pop (remove), peek (view top)
- Use cases: function calls, undo/redo, expression evaluation

**Queue (FIFO - First In, First Out)**:
- Like a line at a store: add to back, remove from front
- Operations: enqueue (add), dequeue (remove), peek (view front)
- Use cases: task scheduling, BFS, message processing

**Key characteristics**:
- **Simple operations**: O(1) for all basic operations
- **Restricted access**: Can only access one end (stack) or two specific ends (queue)
- **Foundation for algorithms**: Used in DFS (stack), BFS (queue), recursion (stack)
- **Real-world applications**: Browser history, task queues, expression parsing

---

## Core Operations

### Stack Operations

| Operation | Description | Time | Space |
|-----------|-------------|------|-------|
| `push(x)` | Add element to top | O(1) | O(1) |
| `pop()` | Remove and return top element | O(1) | O(1) |
| `peek()` / `top()` | View top element without removing | O(1) | O(1) |
| `isEmpty()` | Check if stack is empty | O(1) | O(1) |
| `size()` | Get number of elements | O(1) | O(1) |

### Queue Operations

| Operation | Description | Time | Space |
|-----------|-------------|------|-------|
| `enqueue(x)` / `offer(x)` | Add element to rear | O(1) | O(1) |
| `dequeue()` / `poll()` | Remove and return front element | O(1) | O(1) |
| `peek()` / `front()` | View front element without removing | O(1) | O(1) |
| `isEmpty()` | Check if queue is empty | O(1) | O(1) |
| `size()` | Get number of elements | O(1) | O(1) |

---

## Implementation Methods

### Stack Implementation

**1. Using Python List**:
```python
stack = []
stack.append(x)    # push
x = stack.pop()    # pop
x = stack[-1]      # peek
len(stack)         # size
```

**2. Using collections.deque** (more efficient):
```python
from collections import deque
stack = deque()
stack.append(x)    # push
x = stack.pop()    # pop
x = stack[-1]      # peek
```

**3. Using Linked List** (custom implementation):
```python
class StackNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, val):
        node = StackNode(val)
        node.next = self.top
        self.top = node

    def pop(self):
        if not self.top:
            return None
        val = self.top.val
        self.top = self.top.next
        return val
```

### Queue Implementation

**1. Using collections.deque** (best choice):
```python
from collections import deque
queue = deque()
queue.append(x)       # enqueue (add to right)
x = queue.popleft()   # dequeue (remove from left)
x = queue[0]          # peek
```

**2. Using queue.Queue** (thread-safe):
```python
from queue import Queue
q = Queue()
q.put(x)       # enqueue
x = q.get()    # dequeue
```

**3. Using Linked List** (custom implementation):
```python
class QueueNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, val):
        node = QueueNode(val)
        if not self.rear:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        if not self.front:
            return None
        val = self.front.val
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return val
```

---

## When to Use Stack vs Queue

### Use Stack When:
✅ Need to reverse order (LIFO behavior)
✅ Backtracking (DFS, recursion simulation)
✅ Matching pairs (parentheses, brackets)
✅ Undo/redo operations
✅ Expression evaluation (infix, postfix)

### Use Queue When:
✅ Need to maintain order (FIFO behavior)
✅ Level-by-level processing (BFS)
✅ Task scheduling
✅ Request handling
✅ Sliding window problems

---

## Common Stack Patterns

### Pattern 1: Monotonic Stack

A stack that maintains elements in monotonically increasing or decreasing order.

**Use cases**:
- Next Greater Element
- Next Smaller Element
- Largest Rectangle in Histogram
- Trapping Rain Water

**Template**:
```python
def next_greater_element(nums):
    """
    Find next greater element for each element.

    Time: O(n) - each element pushed and popped once
    Space: O(n) - stack size
    """
    result = [-1] * len(nums)
    stack = []  # Store indices

    for i in range(len(nums)):
        # Pop elements smaller than current
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)

    return result
```

**Key insight**: Monotonic stack eliminates O(n²) nested loops by maintaining useful information.

### Pattern 2: Valid Parentheses

Check if parentheses/brackets are balanced.

**Template**:
```python
def is_valid(s):
    """
    Check if parentheses are valid.

    Time: O(n)
    Space: O(n)
    """
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}

    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False

    return len(stack) == 0
```

### Pattern 3: Min/Max Stack

Stack that supports getting min/max in O(1).

**Template**:
```python
class MinStack:
    """
    Stack with O(1) min operation.

    Approach: Maintain parallel stack of minimums
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        # Push current min
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self):
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
```

### Pattern 4: Expression Evaluation

Evaluate mathematical expressions.

**Use cases**:
- Reverse Polish Notation (postfix)
- Infix to postfix conversion
- Basic calculator

**Template (Postfix Evaluation)**:
```python
def eval_rpn(tokens):
    """
    Evaluate Reverse Polish Notation.

    Example: ["2", "1", "+", "3", "*"] → ((2 + 1) * 3) = 9

    Time: O(n)
    Space: O(n)
    """
    stack = []
    operators = {'+', '-', '*', '/'}

    for token in tokens:
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            else:  # '/'
                stack.append(int(a / b))
        else:
            stack.append(int(token))

    return stack[0]
```

---

## Common Queue Patterns

### Pattern 1: Sliding Window Maximum

Find maximum in each sliding window.

**Template (Using Deque)**:
```python
from collections import deque

def max_sliding_window(nums, k):
    """
    Find max in each window of size k.

    Time: O(n) - each element added and removed once
    Space: O(k) - deque size

    Key insight: Maintain deque of indices in decreasing order of values
    """
    result = []
    dq = deque()  # Store indices

    for i in range(len(nums)):
        # Remove elements outside window
        if dq and dq[0] < i - k + 1:
            dq.popleft()

        # Remove smaller elements (they'll never be max)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Add to result when window is full
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
```

### Pattern 2: BFS Using Queue

Level-order traversal (trees, graphs).

**Template**:
```python
from collections import deque

def bfs(start):
    """
    Level-by-level BFS traversal.

    Time: O(V + E)
    Space: O(V)
    """
    queue = deque([start])
    visited = {start}

    while queue:
        # Process entire level
        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()

            # Process node
            print(node)

            # Add neighbors
            for neighbor in get_neighbors(node):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
```

### Pattern 3: Circular Queue

Fixed-size queue with wraparound.

**Template**:
```python
class CircularQueue:
    """
    Fixed-size queue using array.

    Key insight: Use modulo for wraparound
    """
    def __init__(self, k):
        self.queue = [0] * k
        self.head = 0
        self.tail = -1
        self.size = 0
        self.capacity = k

    def enQueue(self, value):
        if self.isFull():
            return False
        self.tail = (self.tail + 1) % self.capacity
        self.queue[self.tail] = value
        self.size += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return True

    def Front(self):
        return -1 if self.isEmpty() else self.queue[self.head]

    def Rear(self):
        return -1 if self.isEmpty() else self.queue[self.tail]

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.capacity
```

---

## Deque (Double-Ended Queue)

A deque allows insertion and removal from both ends.

**Python Implementation**:
```python
from collections import deque

dq = deque()
dq.append(x)       # Add to right
dq.appendleft(x)   # Add to left
dq.pop()           # Remove from right
dq.popleft()       # Remove from left
dq[0]              # Peek left
dq[-1]             # Peek right
```

**Use cases**:
- Sliding window problems
- Monotonic queue
- Palindrome checking
- Implement stack or queue

---

## Priority Queue (Heap)

A queue where elements are served based on priority, not insertion order.

**Python Implementation**:
```python
import heapq

# Min heap (default)
heap = []
heapq.heappush(heap, x)    # Add element
x = heapq.heappop(heap)    # Remove smallest
x = heap[0]                # Peek smallest

# Max heap (negate values)
heap = []
heapq.heappush(heap, -x)
x = -heapq.heappop(heap)
```

**Use cases**:
- Find kth largest/smallest
- Merge k sorted lists
- Task scheduling with priorities
- Dijkstra's algorithm

---

## LeetCode Problems

### Stack - Basic
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 20 | Valid Parentheses | Easy | Matching pairs |
| 155 | Min Stack | Medium | Design |
| 232 | Implement Queue using Stacks | Easy | Design |
| 225 | Implement Stack using Queues | Easy | Design |
| 150 | Evaluate Reverse Polish Notation | Medium | Expression eval |

### Stack - Monotonic Stack
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 496 | Next Greater Element I | Easy | Monotonic stack |
| 503 | Next Greater Element II | Medium | Circular array |
| 739 | Daily Temperatures | Medium | Next greater |
| 42 | Trapping Rain Water | Hard | Monotonic stack |
| 84 | Largest Rectangle in Histogram | Hard | Monotonic stack |
| 85 | Maximal Rectangle | Hard | 2D histogram |

### Stack - Expression & Calculation
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 224 | Basic Calculator | Hard | Infix evaluation |
| 227 | Basic Calculator II | Medium | With operators |
| 772 | Basic Calculator III | Hard | With parentheses |
| 394 | Decode String | Medium | Nested encoding |

### Queue - Basic
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 933 | Number of Recent Calls | Easy | Time window |
| 622 | Design Circular Queue | Medium | Fixed size |
| 346 | Moving Average from Data Stream | Easy | Sliding window |
| 641 | Design Circular Deque | Medium | Double-ended |

### Queue - BFS
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 102 | Binary Tree Level Order Traversal | Medium | Level-by-level |
| 107 | Binary Tree Level Order Traversal II | Medium | Bottom-up |
| 103 | Binary Tree Zigzag Level Order | Medium | Alternating |
| 199 | Binary Tree Right Side View | Medium | Rightmost node |
| 200 | Number of Islands | Medium | Grid BFS |
| 127 | Word Ladder | Hard | Graph BFS |

### Deque - Sliding Window
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 239 | Sliding Window Maximum | Hard | Monotonic deque |
| 862 | Shortest Subarray with Sum at Least K | Hard | Monotonic deque |

### Priority Queue (Heap)
| # | Problem | Difficulty | Pattern |
|---|---------|------------|---------|
| 215 | Kth Largest Element in an Array | Medium | Top K |
| 347 | Top K Frequent Elements | Medium | Frequency |
| 295 | Find Median from Data Stream | Hard | Two heaps |
| 23 | Merge k Sorted Lists | Hard | K-way merge |

---

## Time & Space Complexity

### Stack Operations
| Operation | Array Implementation | Linked List |
|-----------|---------------------|-------------|
| Push | O(1) amortized* | O(1) |
| Pop | O(1) | O(1) |
| Peek | O(1) | O(1) |
| Space | O(n) | O(n) |

*Amortized O(1) because array may need to resize occasionally (O(n)), but happens rarely.

### Queue Operations
| Operation | Array (Circular) | Linked List | Deque |
|-----------|------------------|-------------|-------|
| Enqueue | O(1) | O(1) | O(1) |
| Dequeue | O(1) | O(1) | O(1) |
| Peek | O(1) | O(1) | O(1) |
| Space | O(n) | O(n) | O(n) |

### Why Not Use List for Queue?
```python
# ❌ DON'T DO THIS - O(n) dequeue!
queue = []
queue.append(x)      # O(1)
queue.pop(0)         # O(n) - shifts all elements!

# ✓ USE THIS - O(1) dequeue
from collections import deque
queue = deque()
queue.append(x)      # O(1)
queue.popleft()      # O(1)
```

---

## Common Patterns Summary

| Pattern | Data Structure | Key Insight | Use Case |
|---------|---------------|-------------|----------|
| Monotonic Stack | Stack | Maintain increasing/decreasing order | Next greater/smaller element |
| Matching Pairs | Stack | Push opening, pop on closing | Valid parentheses |
| Min/Max Stack | Two Stacks | Parallel stack tracks min/max | O(1) min/max query |
| DFS | Stack (explicit or recursion) | LIFO explores depth-first | Tree/graph traversal |
| BFS | Queue | FIFO explores level-by-level | Shortest path, level order |
| Sliding Window Max | Deque | Maintain decreasing order | Window extremes |
| Task Scheduling | Priority Queue | Serve by priority | Process management |
| Expression Eval | Stack | Process operators by precedence | Calculator |

---

## Interview Tips

**When interviewer says "stack"**:
> Think: LIFO, backtracking, matching pairs, monotonic patterns

**When interviewer says "queue"**:
> Think: FIFO, BFS, level-order, sliding window

**Key questions to ask**:
- Can I use built-in data structures (deque, heapq)?
- Do I need to implement from scratch?
- Is there a size limit (circular queue)?
- Are elements comparable (priority queue)?

**Implementation tips**:
- For Python: use `deque` for both stack and queue
- Check empty before pop/dequeue (avoid IndexError)
- Monotonic stack/queue: think about what to maintain
- BFS: process level-by-level with `len(queue)` snapshot

---

## Common Mistakes

### Mistake 1: Using List for Queue
```python
# ❌ Wrong: O(n) dequeue
queue = []
queue.pop(0)  # Shifts all elements!

# ✓ Correct: O(1) dequeue
from collections import deque
queue = deque()
queue.popleft()
```

### Mistake 2: Not Checking Empty
```python
# ❌ Wrong: crashes on empty stack
x = stack.pop()

# ✓ Correct: check first
if stack:
    x = stack.pop()
```

### Mistake 3: Monotonic Stack - Wrong Comparison
```python
# ❌ Wrong: doesn't maintain monotonic property
while stack and stack[-1] < nums[i]:  # Should be <=
    stack.pop()

# ✓ Correct: use <= to remove equal elements
while stack and stack[-1] <= nums[i]:
    stack.pop()
```

### Mistake 4: BFS - Processing Nodes Incorrectly
```python
# ❌ Wrong: doesn't process level-by-level
while queue:
    node = queue.popleft()
    for child in node.children:
        queue.append(child)

# ✓ Correct: snapshot level size
while queue:
    level_size = len(queue)  # Process one level
    for _ in range(level_size):
        node = queue.popleft()
        # Process node
```

### Mistake 5: Valid Parentheses - Not Checking Stack Empty
```python
# ❌ Wrong: doesn't check if stack is empty
if pairs[stack.pop()] != char:
    return False

# ✓ Correct: check empty first
if not stack or pairs[stack.pop()] != char:
    return False
```

---

## Why These Data Structures are ESSENTIAL

**Foundation for everything**:
- Recursion is implemented using a stack (call stack)
- BFS/level-order uses queue
- Graph algorithms (DFS, BFS) rely on stack/queue
- Expression evaluation, parsing use stacks
- Operating systems use queues for scheduling

**Interview frequency**:
- Stack/Queue problems: ~15-20% of coding interviews
- Often combined with other topics (trees, graphs)
- Design questions test understanding of operations

**Real-world applications**:
- Browser back/forward (stack)
- Undo/redo (stack)
- Task scheduling (queue/priority queue)
- Message queues (RabbitMQ, Kafka)
- Call center systems (queue)

---

## Related Concepts

**Stack relates to**:
- **Recursion**: Recursion uses implicit stack (call stack)
- **DFS**: Depth-first search uses stack (or recursion)
- **Backtracking**: Explore and backtrack using stack
- **Expression Trees**: Build from postfix using stack

**Queue relates to**:
- **BFS**: Breadth-first search uses queue
- **Level Order**: Process tree level-by-level
- **Sliding Window**: Deque for window extremes
- **Producer-Consumer**: Task queues

**Deque relates to**:
- **Sliding Window**: Monotonic deque for max/min
- **Palindrome**: Check from both ends
- **Undo/Redo**: Bidirectional history

---

*Pro tip*: Master these basic structures first. They're building blocks for trees, graphs, and dynamic programming!
