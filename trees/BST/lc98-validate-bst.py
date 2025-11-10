"""
LC 98 - Validate Binary Search Tree
Difficulty: Medium
Topics: Tree, Binary Search Tree, DFS, Recursion
LeetCode 75: Yes (Fundamental BST validation)

Given the root of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys less than the node's key.
- The right subtree of a node contains only nodes with keys greater than the node's key.
- Both the left and right subtrees must also be binary search trees.

Example 1:
Input: root = [2,1,3]
    2
   / \
  1   3
Output: true

Example 2:
Input: root = [5,1,4,null,null,3,6]
    5
   / \
  1   4
     / \
    3   6
Output: false
Explanation: The root node's value is 5, but its right child's value is 4.
The 4 has a left child with value 3, which is less than 5 but in right subtree.

Constraints:
- The number of nodes in the tree is in the range [1, 10^4]
- -2^31 <= Node.val <= 2^31 - 1

Interview Context:
- Extremely common BST interview question (top 5 most asked)
- Tests understanding of BST property validation
- Common mistake: only checking immediate children (not entire subtrees)
- Shows difference between valid BST and just checking node.left < node < node.right
- Often extended with follow-ups about kth smallest, successor, etc.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isValidBST(root: TreeNode) -> bool:
    """
    Validate BST using range method - MOST EFFICIENT APPROACH!

    Time: O(n) - visit each node once
    Space: O(h) - recursion stack, h = height

    Approach:
    1. Each node must be in valid range [min, max]
    2. Left child: range becomes [min, node.val)
    3. Right child: range becomes (node.val, max]
    4. Use float('-inf') and float('inf') as initial bounds

    Key insight: MUST use range validation!
    Wrong approach: only checking node.left < node < node.right
    This fails for cases like:
        5
       / \
      1   4
         / \
        3   6
    Here 4 > 1 and 4 < 5, but 3 < 5 violates BST property!
    """

    def validate(node, min_val, max_val):
        # Empty tree is valid BST
        if not node:
            return True

        # Current node must be in valid range
        if not (min_val < node.val < max_val):
            return False

        # Validate left subtree: all values < node.val
        # Validate right subtree: all values > node.val
        return (validate(node.left, min_val, node.val) and
                validate(node.right, node.val, max_val))

    return validate(root, float('-inf'), float('inf'))


def isValidBST_inorder(root: TreeNode) -> bool:
    """
    Validate BST using inorder traversal.

    Time: O(n) - visit each node once
    Space: O(h) - recursion stack + list

    Approach:
    1. Perform inorder traversal (left → root → right)
    2. BST property: inorder traversal gives sorted order
    3. Check if inorder result is strictly increasing

    Advantage: Simple to understand
    Disadvantage: Uses O(n) extra space for list
    """
    result = []

    def inorder(node):
        if not node:
            return
        inorder(node.left)
        result.append(node.val)
        inorder(node.right)

    inorder(root)

    # Check if strictly increasing (no duplicates)
    for i in range(1, len(result)):
        if result[i] <= result[i - 1]:
            return False

    return True


def isValidBST_inorder_optimized(root: TreeNode) -> bool:
    """
    Validate BST using inorder traversal - OPTIMIZED (early stopping).

    Time: O(n) worst case, but can stop early
    Space: O(h) - recursion stack only (no list!)

    Approach:
    1. Track previous node value during inorder traversal
    2. Stop immediately if current <= previous
    3. No need to build entire list

    Advantage: O(h) space instead of O(n), can stop early
    """
    prev = [float('-inf')]  # Use list to allow modification in nested function

    def inorder(node):
        if not node:
            return True

        # Check left subtree
        if not inorder(node.left):
            return False

        # Check current node
        if node.val <= prev[0]:
            return False
        prev[0] = node.val

        # Check right subtree
        return inorder(node.right)

    return inorder(root)


def isValidBST_iterative(root: TreeNode) -> bool:
    """
    Validate BST using iterative inorder with stack.

    Time: O(n)
    Space: O(h) for stack

    Approach:
    1. Iterative inorder traversal using stack
    2. Track previous value
    3. Stop early if violation detected

    Advantage: No recursion, explicit stack management
    """
    stack = []
    prev = float('-inf')
    current = root

    while stack or current:
        # Go to leftmost node
        while current:
            stack.append(current)
            current = current.left

        # Process current node
        current = stack.pop()

        # Check BST property
        if current.val <= prev:
            return False

        prev = current.val

        # Move to right subtree
        current = current.right

    return True


def isValidBST_verbose(root: TreeNode) -> bool:
    """
    Verbose version with detailed step-by-step logging.
    """
    print("=" * 60)
    print("Validating Binary Search Tree - Range Method")
    print("=" * 60)

    def validate(node, min_val, max_val, depth=0):
        indent = "  " * depth

        if not node:
            print(f"{indent}Empty node → Valid ✓")
            return True

        print(f"{indent}Node {node.val}: checking range ({min_val}, {max_val})")

        # Check if current node is in valid range
        if not (min_val < node.val < max_val):
            print(f"{indent}  ✗ INVALID: {node.val} not in range ({min_val}, {max_val})")
            return False

        print(f"{indent}  ✓ Valid: {node.val} is in range ({min_val}, {max_val})")

        # Validate left subtree
        print(f"{indent}  Checking left subtree (must be < {node.val}):")
        left_valid = validate(node.left, min_val, node.val, depth + 1)

        if not left_valid:
            return False

        # Validate right subtree
        print(f"{indent}  Checking right subtree (must be > {node.val}):")
        right_valid = validate(node.right, node.val, max_val, depth + 1)

        return right_valid

    result = validate(root, float('-inf'), float('inf'), 0)

    print("\n" + "=" * 60)
    print(f"Final result: {'VALID BST ✓' if result else 'INVALID BST ✗'}")
    print("=" * 60)

    return result


# Helper functions
def build_tree_from_list(values):
    """Build binary tree from level-order list (None for missing nodes)."""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1

    while queue and i < len(values):
        node = queue.pop(0)

        # Left child
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        # Right child
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


def tree_to_list(root):
    """Convert tree to level-order list for easy comparison."""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    return result


def print_tree(root, label="Tree"):
    """Print tree structure."""
    if not root:
        print(f"{label}: (empty)")
        return

    print(f"{label}:")
    levels = []
    queue = [(root, 0)]

    while queue:
        node, level = queue.pop(0)
        if len(levels) <= level:
            levels.append([])

        if node:
            levels[level].append(str(node.val))
            queue.append((node.left, level + 1))
            queue.append((node.right, level + 1))
        else:
            levels[level].append("null")

    for i, level in enumerate(levels):
        print(f"  Level {i}: {' '.join(level)}")


# Test cases
if __name__ == "__main__":
    print("Testing Validate BST:")
    print("=" * 60)

    # Test 1: Valid BST (Example 1)
    root1 = build_tree_from_list([2, 1, 3])
    assert isValidBST(root1) == True
    print("✓ Test 1: [2,1,3] → Valid BST")

    # Test 2: Invalid BST (Example 2) - RIGHT CHILD 4 < ROOT 5
    root2 = build_tree_from_list([5, 1, 4, None, None, 3, 6])
    assert isValidBST(root2) == False
    print("✓ Test 2: [5,1,4,null,null,3,6] → Invalid BST")

    # Test 3: Single node
    root3 = build_tree_from_list([1])
    assert isValidBST(root3) == True
    print("✓ Test 3: Single node [1] → Valid BST")

    # Test 4: All left children (valid)
    root4 = build_tree_from_list([5, 3, None, 1, None])
    assert isValidBST(root4) == True
    print("✓ Test 4: Left-skewed [5,3,null,1,null] → Valid BST")

    # Test 5: All right children (valid)
    root5 = build_tree_from_list([1, None, 3, None, 5])
    assert isValidBST(root5) == True
    print("✓ Test 5: Right-skewed [1,null,3,null,5] → Valid BST")

    # Test 6: Invalid - left subtree has node > root
    root6 = build_tree_from_list([3, 1, 5, None, 4])
    assert isValidBST(root6) == False
    print("✓ Test 6: [3,1,5,null,4] → Invalid (4 in left subtree but > 3)")

    # Test 7: Invalid - equal values (BST requires strict inequality)
    root7 = build_tree_from_list([2, 2, 2])
    assert isValidBST(root7) == False
    print("✓ Test 7: [2,2,2] → Invalid (duplicates not allowed)")

    # Test 8: Valid BST with negative numbers
    root8 = build_tree_from_list([0, -5, 5])
    assert isValidBST(root8) == True
    print("✓ Test 8: [0,-5,5] → Valid BST (with negatives)")

    # Test 9: Invalid - subtle violation in deep subtree
    root9 = build_tree_from_list([10, 5, 15, None, None, 6, 20])
    assert isValidBST(root9) == False
    print("✓ Test 9: [10,5,15,null,null,6,20] → Invalid (6 < 10 but in right)")

    # Test 10: Valid larger BST
    root10 = build_tree_from_list([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13])
    assert isValidBST(root10) == True
    print("✓ Test 10: Larger valid BST → Valid")

    # Test 11: Test inorder method
    assert isValidBST_inorder(root1) == True
    assert isValidBST_inorder(root2) == False
    print("✓ Test 11: Inorder method works correctly")

    # Test 12: Test inorder optimized method
    assert isValidBST_inorder_optimized(root1) == True
    assert isValidBST_inorder_optimized(root2) == False
    print("✓ Test 12: Inorder optimized method works correctly")

    # Test 13: Test iterative method
    assert isValidBST_iterative(root1) == True
    assert isValidBST_iterative(root2) == False
    print("✓ Test 13: Iterative method works correctly")

    # Test 14: Edge case - INT_MIN value
    root14 = build_tree_from_list([-2147483648, None, 2147483647])
    assert isValidBST(root14) == True
    print("✓ Test 14: INT_MIN and INT_MAX values → Valid")

    # Test 15: Invalid - only checking immediate children would miss this
    root15 = build_tree_from_list([5, 4, 6, None, None, 3, 7])
    assert isValidBST(root15) == False
    print("✓ Test 15: [5,4,6,null,null,3,7] → Invalid (3 < 5 in right subtree)")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Valid BST")
    print("=" * 60)

    root_demo1 = build_tree_from_list([2, 1, 3])
    print_tree(root_demo1, "Input")
    isValidBST_verbose(root_demo1)

    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH - Invalid BST")
    print("=" * 60)

    root_demo2 = build_tree_from_list([5, 1, 4, None, None, 3, 6])
    print_tree(root_demo2, "Input")
    isValidBST_verbose(root_demo2)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Range Method (BEST):")
    print("  Time Complexity: O(n)")
    print("    - Visit each node exactly once")
    print("    - At each node, do O(1) comparison")
    print("  Space Complexity: O(h)")
    print("    - Recursion stack depth = tree height")
    print("    - Best case (balanced): O(log n)")
    print("    - Worst case (skewed): O(n)")
    print()
    print("Inorder Method:")
    print("  Time Complexity: O(n)")
    print("    - Build inorder list: O(n)")
    print("    - Check if sorted: O(n)")
    print("  Space Complexity: O(n)")
    print("    - Store entire inorder list: O(n)")
    print("    - Recursion stack: O(h)")
    print()
    print("Inorder Optimized Method:")
    print("  Time Complexity: O(n)")
    print("    - Visit each node, can stop early")
    print("  Space Complexity: O(h)")
    print("    - Only recursion stack (no list!)")
    print()
    print("Iterative Method:")
    print("  Time Complexity: O(n)")
    print("  Space Complexity: O(h)")
    print("    - Explicit stack instead of recursion")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Common Mistake - Only Checking Immediate Children:")
    print("   ❌ Wrong approach:")
    print("      def isValidBST(root):")
    print("          if not root:")
    print("              return True")
    print("          if root.left and root.left.val >= root.val:")
    print("              return False")
    print("          if root.right and root.right.val <= root.val:")
    print("              return False")
    print("          return isValidBST(root.left) and isValidBST(root.right)")
    print()
    print("   This FAILS for:")
    print("        5")
    print("       / \\")
    print("      1   4")
    print("         / \\")
    print("        3   6")
    print("   Here: 4 > 1 ✓, 4 < 5 ✓, but 3 < 5 violates BST!")
    print()
    print("2. Correct Approach - Range Validation:")
    print("   ✓ Each node must be in valid range [min, max]")
    print("   ✓ Left child: range [min, node.val)")
    print("   ✓ Right child: range (node.val, max]")
    print("   ✓ This ensures ALL nodes in left subtree < root")
    print("   ✓ This ensures ALL nodes in right subtree > root")
    print()
    print("3. Why Use float('-inf') and float('inf')?")
    print("   • Root node can have any value")
    print("   • Need unbounded initial range")
    print("   • Handles INT_MIN and INT_MAX correctly")
    print()
    print("4. BST Property: Strict Inequality")
    print("   • Left < node < right (NOT <=)")
    print("   • Duplicates violate BST property")
    print("   • Use < not <= in validation")

    print("\n" + "=" * 60)
    print("Comparison of Methods:")
    print("=" * 60)
    print("| Method              | Time  | Space | Early Stop | Best Use Case    |")
    print("|---------------------|-------|-------|------------|------------------|")
    print("| Range (Recursive)   | O(n)  | O(h)  | Yes        | Clean, efficient |")
    print("| Inorder (List)      | O(n)  | O(n)  | No         | Easy to debug    |")
    print("| Inorder (Optimized) | O(n)  | O(h)  | Yes        | Space-optimal    |")
    print("| Iterative Stack     | O(n)  | O(h)  | Yes        | No recursion     |")
    print()
    print("Verdict: Range method is BEST - clean code, optimal space, early stop!")

    print("\n" + "=" * 60)
    print("Common Edge Cases:")
    print("=" * 60)
    print("✓ Empty tree (None) → Valid (by definition)")
    print("✓ Single node → Valid")
    print("✓ All left children or all right children → Valid if sorted")
    print("✓ Negative numbers → Must handle correctly")
    print("✓ INT_MIN or INT_MAX values → Use float('-inf')/float('inf')")
    print("✓ Duplicate values → INVALID (BST requires strict inequality)")
    print("✓ Deep subtree violations → Range method catches these")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start by clarifying: does BST allow duplicates? (Usually NO)")
    print("• Explain why checking only immediate children is wrong")
    print("• Draw example to show range validation necessity")
    print("• Mention inorder traversal gives sorted order (alternative approach)")
    print("• Discuss trade-offs: range method vs inorder method")
    print("• Consider asking: validate on insert vs validate entire tree?")
    print("• Test with edge cases: single node, negatives, INT_MIN/MAX")
    print("• Explain recursion base case clearly")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: What if duplicates are allowed?")
    print("A: Need to clarify: left <= node < right OR left < node <= right?")
    print("   Change comparison from < to <= accordingly.")
    print()
    print("Q: Can you validate without recursion?")
    print("A: Yes! Use iterative inorder with explicit stack (shown above).")
    print()
    print("Q: What if tree is given as array (level-order)?")
    print("A: Build tree first, then validate. OR validate array properties.")
    print()
    print("Q: How to fix an invalid BST?")
    print("A: Depends on what's allowed. Options:")
    print("   1. Remove violating nodes")
    print("   2. Swap nodes to correct positions")
    print("   3. Rebuild tree from inorder traversal")
    print()
    print("Q: What's the minimum number of nodes to check?")
    print("A: Must check ALL nodes. Even one violation makes it invalid.")
    print()
    print("Q: Can you validate BST in O(1) space?")
    print("A: Not possible - need at least O(h) for recursion/stack.")
    print("   Morris traversal could achieve O(1) but modifies tree temporarily.")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Only checking immediate children (not full subtrees)")
    print("✓ Use range validation to check all ancestors")
    print()
    print("❌ Using <= instead of < (allows duplicates)")
    print("✓ BST requires strict inequality: left < node < right")
    print()
    print("❌ Not handling INT_MIN or INT_MAX correctly")
    print("✓ Use float('-inf') and float('inf') for initial bounds")
    print()
    print("❌ Forgetting to validate both subtrees")
    print("✓ Must validate both left AND right subtrees")
    print()
    print("❌ Not considering empty tree as valid")
    print("✓ Empty tree (None) is valid by definition")

    print("\n" + "=" * 60)
    print("Why This Problem Is Important:")
    print("=" * 60)
    print("1. Tests deep understanding of BST property")
    print("2. Shows difference between local vs global constraints")
    print("3. Common interview question (asked by FAANG companies)")
    print("4. Foundation for more complex BST problems")
    print("5. Demonstrates importance of choosing right approach")
    print("6. Tests ability to handle edge cases")
    print("7. Shows trade-offs between different algorithms")

    print("\n" + "=" * 60)
    print("Related Problems:")
    print("=" * 60)
    print("• LC 700: Search in a Binary Search Tree (easier)")
    print("• LC 701: Insert into a Binary Search Tree")
    print("• LC 450: Delete Node in a BST")
    print("• LC 230: Kth Smallest Element in a BST")
    print("• LC 235: Lowest Common Ancestor of a BST")
    print("• LC 108: Convert Sorted Array to Binary Search Tree")
    print("• LC 99: Recover Binary Search Tree (harder - fix invalid BST)")
    print("• LC 173: Binary Search Tree Iterator")
    print("• LC 538: Convert BST to Greater Tree")

    print("\n" + "=" * 60)
    print("Pattern Recognition:")
    print("=" * 60)
    print("This problem teaches the 'Valid Range' pattern:")
    print("• Track valid range for each node: [min, max]")
    print("• Update range when recursing to children")
    print("• Left child: [min, node.val)")
    print("• Right child: (node.val, max]")
    print()
    print("This pattern extends to:")
    print("• Validating other tree properties")
    print("• Constraint propagation in recursion")
    print("• Range queries in trees")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)
