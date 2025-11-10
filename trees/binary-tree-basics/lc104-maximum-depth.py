"""
LC 104 - Maximum Depth of Binary Tree
Difficulty: Easy
Topics: Binary Tree, DFS, BFS, Recursion
LeetCode 75: Yes (Fundamental binary tree problem)

Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3
Explanation:
       3
      / \
     9  20
       /  \
      15   7
Max depth is 3 (path: 3 → 20 → 15 or 3 → 20 → 7)

Example 2:
Input: root = [1,null,2]
Output: 2

Example 3:
Input: root = []
Output: 0

Example 4:
Input: root = [0]
Output: 1

Constraints:
- The number of nodes in the tree is in the range [0, 10^4]
- -100 <= Node.val <= 100

Interview Context:
- One of the most fundamental binary tree problems
- Tests understanding of tree recursion and DFS
- Gateway problem to more complex tree algorithms
- Common warm-up question in interviews
- Foundation for problems like "Balanced Binary Tree" and "Diameter"
- Asked at: Amazon, Microsoft, Google, Facebook, Apple
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def maxDepth(root: TreeNode) -> int:
    """
    Bottom-up recursive DFS - Most elegant solution!

    Time: O(n) - visit each node once
    Space: O(h) - recursion stack where h is height
           - Best case (balanced): O(log n)
           - Worst case (skewed): O(n)

    Approach: Bottom-Up (Postorder-style)
    1. Base case: empty tree has depth 0
    2. Recursively get depths from left and right subtrees
    3. Combine: current depth = max(left_depth, right_depth) + 1

    Key insight: This is the CLASSIC bottom-up pattern
    - We collect information from children (their depths)
    - Then combine at parent level (max + 1)
    - This pattern works for many tree problems!
    """
    # Base case: empty tree
    if not root:
        return 0

    # Get depths from children
    left_depth = maxDepth(root.left)
    right_depth = maxDepth(root.right)

    # Combine: max of children + 1 for current node
    return max(left_depth, right_depth) + 1


def maxDepth_iterative_dfs(root: TreeNode) -> int:
    """
    Iterative DFS using stack with depth tracking.

    Time: O(n) - visit each node once
    Space: O(h) - stack size

    Approach: Use explicit stack instead of recursion
    - Store (node, depth) pairs in stack
    - Track maximum depth seen
    - This is preorder DFS (process root before children)
    """
    if not root:
        return 0

    stack = [(root, 1)]  # (node, depth) pairs
    max_depth = 0

    while stack:
        node, depth = stack.pop()

        # Update max depth
        max_depth = max(max_depth, depth)

        # Add children with incremented depth
        if node.right:
            stack.append((node.right, depth + 1))
        if node.left:
            stack.append((node.left, depth + 1))

    return max_depth


def maxDepth_bfs(root: TreeNode) -> int:
    """
    BFS (Level Order) using queue.

    Time: O(n) - visit each node once
    Space: O(w) - queue size where w is max width
           - Best case (skewed): O(1)
           - Worst case (perfect tree): O(n/2) = O(n)

    Approach: Level order traversal
    - Count number of levels
    - Each level increments depth by 1
    - This is more intuitive for "depth" as "number of levels"
    """
    if not root:
        return 0

    from collections import deque

    queue = deque([root])
    depth = 0

    while queue:
        depth += 1
        level_size = len(queue)  # Snapshot current level size

        # Process all nodes at current level
        for _ in range(level_size):
            node = queue.popleft()

            # Add children for next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return depth


def maxDepth_verbose(root: TreeNode) -> int:
    """
    Verbose version with detailed step-by-step logging.
    Demonstrates the bottom-up recursion pattern clearly.
    """
    call_count = [0]  # Track number of recursive calls

    def helper(node, depth_from_root=0):
        """Recursive helper with logging."""
        call_count[0] += 1
        indent = "  " * depth_from_root

        # Base case
        if not node:
            print(f"{indent}Node: None → depth = 0")
            return 0

        print(f"{indent}Node: {node.val} (depth from root: {depth_from_root})")

        # Recurse on children
        print(f"{indent}  Exploring left subtree of {node.val}...")
        left_depth = helper(node.left, depth_from_root + 1)

        print(f"{indent}  Exploring right subtree of {node.val}...")
        right_depth = helper(node.right, depth_from_root + 1)

        # Combine results
        current_depth = max(left_depth, right_depth) + 1
        print(f"{indent}  Node {node.val}: left_depth={left_depth}, right_depth={right_depth}")
        print(f"{indent}  → depth of subtree rooted at {node.val} = {current_depth}")

        return current_depth

    print("=" * 60)
    print("Maximum Depth - Detailed Walkthrough")
    print("=" * 60)
    print("Bottom-Up Recursion (Postorder-style):")
    print("- Process children first, then combine at parent")
    print("- Formula: depth = max(left_depth, right_depth) + 1")
    print("=" * 60)

    result = helper(root)

    print("=" * 60)
    print(f"Total recursive calls: {call_count[0]}")
    print(f"Maximum depth: {result}")
    print("=" * 60)

    return result


# Helper functions
def create_tree_from_list(values):
    """Create binary tree from level-order list."""
    if not values or values[0] is None:
        return None

    from collections import deque

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        # Add left child
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        # Add right child
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


def print_tree(root, level=0, prefix="Root: "):
    """Print tree structure."""
    if root is not None:
        print("  " * level + prefix + str(root.val))
        if root.left or root.right:
            if root.left:
                print_tree(root.left, level + 1, "L--- ")
            else:
                print("  " * (level + 1) + "L--- None")
            if root.right:
                print_tree(root.right, level + 1, "R--- ")
            else:
                print("  " * (level + 1) + "R--- None")


# Test cases
if __name__ == "__main__":
    print("Testing Maximum Depth of Binary Tree:")
    print("=" * 60)

    # Test 1: Standard tree (Example 1)
    tree1 = create_tree_from_list([3, 9, 20, None, None, 15, 7])
    assert maxDepth(tree1) == 3
    assert maxDepth_iterative_dfs(tree1) == 3
    assert maxDepth_bfs(tree1) == 3
    print("✓ Test 1: [3,9,20,null,null,15,7] → depth = 3")

    # Test 2: Skewed tree (Example 2)
    tree2 = create_tree_from_list([1, None, 2])
    assert maxDepth(tree2) == 2
    assert maxDepth_iterative_dfs(tree2) == 2
    assert maxDepth_bfs(tree2) == 2
    print("✓ Test 2: [1,null,2] → depth = 2")

    # Test 3: Empty tree
    tree3 = create_tree_from_list([])
    assert maxDepth(tree3) == 0
    assert maxDepth_iterative_dfs(tree3) == 0
    assert maxDepth_bfs(tree3) == 0
    print("✓ Test 3: Empty tree → depth = 0")

    # Test 4: Single node
    tree4 = create_tree_from_list([0])
    assert maxDepth(tree4) == 1
    assert maxDepth_iterative_dfs(tree4) == 1
    assert maxDepth_bfs(tree4) == 1
    print("✓ Test 4: Single node [0] → depth = 1")

    # Test 5: Perfect binary tree
    tree5 = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
    assert maxDepth(tree5) == 3
    assert maxDepth_iterative_dfs(tree5) == 3
    assert maxDepth_bfs(tree5) == 3
    print("✓ Test 5: Perfect tree [1,2,3,4,5,6,7] → depth = 3")

    # Test 6: Left-skewed tree
    tree6 = create_tree_from_list([1, 2, None, 3, None, None, None, 4])
    assert maxDepth(tree6) == 4
    assert maxDepth_iterative_dfs(tree6) == 4
    assert maxDepth_bfs(tree6) == 4
    print("✓ Test 6: Left-skewed tree → depth = 4")

    # Test 7: Right-skewed tree
    tree7 = create_tree_from_list([1, None, 2, None, None, None, 3])
    assert maxDepth(tree7) == 3
    assert maxDepth_iterative_dfs(tree7) == 3
    assert maxDepth_bfs(tree7) == 3
    print("✓ Test 7: Right-skewed tree → depth = 3")

    # Test 8: Unbalanced tree
    tree8 = create_tree_from_list([1, 2, 3, 4, None, None, None, 5])
    assert maxDepth(tree8) == 4
    assert maxDepth_iterative_dfs(tree8) == 4
    assert maxDepth_bfs(tree8) == 4
    print("✓ Test 8: Unbalanced tree → depth = 4")

    # Test 9: Two nodes (left child only)
    tree9 = create_tree_from_list([1, 2])
    assert maxDepth(tree9) == 2
    assert maxDepth_iterative_dfs(tree9) == 2
    assert maxDepth_bfs(tree9) == 2
    print("✓ Test 9: Two nodes (left child) → depth = 2")

    # Test 10: Two nodes (right child only)
    tree10 = create_tree_from_list([1, None, 2])
    assert maxDepth(tree10) == 2
    assert maxDepth_iterative_dfs(tree10) == 2
    assert maxDepth_bfs(tree10) == 2
    print("✓ Test 10: Two nodes (right child) → depth = 2")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)

    print("\nExample tree:")
    demo_tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
    print_tree(demo_tree)

    print("\nRecursive execution trace:")
    maxDepth_verbose(demo_tree)

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity: O(n)")
    print("  - Must visit every node exactly once")
    print("  - Each visit does O(1) work (compare two numbers)")
    print("  - Total: n nodes × O(1) = O(n)")
    print("\nSpace Complexity:")
    print("  Recursive DFS: O(h) where h = height")
    print("    - Best case (balanced tree): O(log n)")
    print("    - Worst case (skewed tree): O(n)")
    print("    - Space is recursion call stack")
    print("  Iterative DFS: O(h)")
    print("    - Best case: O(log n)")
    print("    - Worst case: O(n)")
    print("    - Space is explicit stack")
    print("  BFS: O(w) where w = max width")
    print("    - Best case (skewed tree): O(1)")
    print("    - Worst case (perfect tree): O(n/2) = O(n)")
    print("    - Space is queue size")

    print("\n" + "=" * 60)
    print("Key Algorithm Insights:")
    print("=" * 60)
    print("1. Bottom-Up Recursion Pattern:")
    print("   - This is the CLASSIC bottom-up pattern")
    print("   - Collect information from children first")
    print("   - Then combine at parent level")
    print("   - Formula: depth = max(left_depth, right_depth) + 1")
    print("\n2. Why Bottom-Up?")
    print("   - We need info from children to decide parent's value")
    print("   - Can't determine depth without knowing children's depths")
    print("   - This is postorder-style (Left → Right → Root)")
    print("\n3. Recursive Structure:")
    print("   - Base case: empty tree → depth 0")
    print("   - Recursive case: max(left, right) + 1")
    print("   - Each node adds 1 to the max of its children's depths")
    print("\n4. Three Approaches Comparison:")
    print("   - Recursive DFS: Most elegant, natural recursion")
    print("   - Iterative DFS: Explicit stack, avoids recursion overhead")
    print("   - BFS: Most intuitive (count levels directly)")

    print("\n" + "=" * 60)
    print("Common Mistakes:")
    print("=" * 60)
    print("❌ Returning 1 for empty node instead of 0")
    print("   Correct: if not root: return 0")
    print("\n❌ Forgetting to add 1 for current node")
    print("   Wrong: return max(left_depth, right_depth)")
    print("   Correct: return max(left_depth, right_depth) + 1")
    print("\n❌ Using min instead of max")
    print("   Wrong: return min(left_depth, right_depth) + 1")
    print("   Correct: return max(left_depth, right_depth) + 1")
    print("   (min is for minimum depth problem!)")
    print("\n❌ Not handling None children properly")
    print("   The base case handles this automatically")
    print("\n❌ Confusing depth with height")
    print("   - Depth: distance from root to node")
    print("   - Height: longest distance from node to leaf")
    print("   - This problem asks for max depth = height of root")

    print("\n" + "=" * 60)
    print("Interview Tips:")
    print("=" * 60)
    print("• Start with recursive solution (simplest)")
    print("• Explain bottom-up pattern clearly")
    print("• Mention this is foundation for many tree problems")
    print("• Discuss time/space complexity for all approaches")
    print("• Test with edge cases: empty, single node, skewed tree")
    print("• If asked for iterative, choose between DFS (stack) or BFS (queue)")
    print("• For follow-up, mention minimum depth problem (requires care!)")

    print("\n" + "=" * 60)
    print("Pattern Recognition:")
    print("=" * 60)
    print("This bottom-up pattern appears in:")
    print("• LC 110: Balanced Binary Tree (similar structure)")
    print("• LC 543: Diameter of Binary Tree (track global max)")
    print("• LC 111: Minimum Depth (careful with missing children!)")
    print("• LC 226: Invert Binary Tree (apply operation bottom-up)")
    print("• LC 572: Subtree of Another Tree (compare depths)")

    print("\n" + "=" * 60)
    print("Follow-up Questions:")
    print("=" * 60)
    print("Q: Can you solve it iteratively?")
    print("A: Yes! Use DFS with stack (preorder) or BFS with queue.")
    print("   DFS tracks (node, depth), BFS counts levels.")
    print("\nQ: What about minimum depth?")
    print("A: CAREFUL! Must handle missing children differently.")
    print("   If node has only one child, can't just use min.")
    print("   Must ensure we reach a LEAF node.")
    print("\nQ: What's the difference between depth and height?")
    print("A: Depth = distance from root (top-down)")
    print("   Height = distance to deepest leaf (bottom-up)")
    print("   Max depth = height of root node")
    print("\nQ: How would you find depth of a specific node?")
    print("A: Use top-down approach passing current depth.")
    print("   When found target, return accumulated depth.")
    print("\nQ: What if tree has cycles (not a valid tree)?")
    print("A: Would cause infinite recursion. Need visited set.")
    print("   But problem constraints guarantee valid tree.")

    print("\n" + "=" * 60)
    print("Comparison: DFS vs BFS for This Problem")
    print("=" * 60)
    print("| Approach      | Time  | Space (best) | Space (worst) | Intuition     |")
    print("|---------------|-------|--------------|---------------|---------------|")
    print("| Recursive DFS | O(n)  | O(log n)     | O(n)          | Most natural  |")
    print("| Iterative DFS | O(n)  | O(log n)     | O(n)          | No recursion  |")
    print("| BFS           | O(n)  | O(1)         | O(n)          | Count levels  |")
    print("\nWhen to use each:")
    print("• Recursive DFS: Default choice (cleanest code)")
    print("• Iterative DFS: Avoid recursion stack overflow")
    print("• BFS: When 'depth' = 'number of levels' is more intuitive")

    print("\n" + "=" * 60)
    print("Extension: Variations of This Problem")
    print("=" * 60)
    print("1. Minimum Depth (LC 111):")
    print("   - Must reach a LEAF node")
    print("   - Can't just use min of children")
    print("   - If one child is None, must go to the other")
    print("\n2. Balanced Binary Tree (LC 110):")
    print("   - Check if |left_depth - right_depth| <= 1")
    print("   - Use same bottom-up pattern")
    print("   - Return -1 as sentinel for unbalanced")
    print("\n3. Diameter of Binary Tree (LC 543):")
    print("   - Longest path between any two nodes")
    print("   - Path length = left_depth + right_depth")
    print("   - Track global max while computing depths")
    print("\n4. Maximum Depth of N-ary Tree (LC 559):")
    print("   - Same idea but iterate over all children")
    print("   - depth = max(all children depths) + 1")

    print("\n" + "=" * 60)
    print("Code Template for Bottom-Up Pattern:")
    print("=" * 60)
    print("""
def bottom_up_pattern(root):
    # Base case
    if not root:
        return base_value

    # Get info from children
    left_info = bottom_up_pattern(root.left)
    right_info = bottom_up_pattern(root.right)

    # Combine at current node
    current_info = combine(left_info, right_info, root)

    return current_info

Examples:
- Max Depth: combine = max(left, right) + 1
- Is Balanced: combine = check difference <= 1
- Diameter: combine = update global, return height
- LCA: combine = check if target in left or right
""")

    print("\n" + "=" * 60)
    print("Related Problems to Practice:")
    print("=" * 60)
    print("Easy:")
    print("• LC 104: Maximum Depth (this problem)")
    print("• LC 111: Minimum Depth (careful with leaves!)")
    print("• LC 559: Maximum Depth of N-ary Tree")
    print("\nMedium:")
    print("• LC 110: Balanced Binary Tree (uses depth check)")
    print("• LC 543: Diameter of Binary Tree (similar pattern)")
    print("• LC 124: Binary Tree Maximum Path Sum (harder variant)")
    print("\nPattern Practice:")
    print("• First master this problem (maximum depth)")
    print("• Then try minimum depth (trickier base case)")
    print("• Then balanced tree (depth + comparison)")
    print("• Finally diameter (depth + global state)")

    print("\n" + "=" * 60)
    print("Why This Problem is Important:")
    print("=" * 60)
    print("✓ Foundation for all tree recursion problems")
    print("✓ Classic example of bottom-up pattern")
    print("✓ Tests understanding of base case and recursive case")
    print("✓ Gateway to more complex tree problems")
    print("✓ Common warm-up in real interviews")
    print("✓ Pattern reusable in dozens of tree problems")

    print("\nAll tests passed! 🎉")
