"""
Binary Tree Basics Template - Practice File

TODO: Implement binary tree algorithms
- TreeNode class
- DFS traversals (preorder, inorder, postorder)
- BFS level order traversal
- Common algorithms (depth, balanced, diameter, path sum, etc.)
- Both recursive and iterative approaches
"""


class TreeNode:
    """Binary tree node definition."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ============================================================================
# DFS TRAVERSALS - RECURSIVE
# ============================================================================

def preorder_recursive(root):
    """
    Preorder traversal: Root → Left → Right

    Args:
        root: TreeNode, root of binary tree

    Returns:
        list of node values in preorder
    """
    # TODO: Base case - empty tree
    #     if not root:
    #         return []

    # TODO: Process root, then left, then right
    #     result = []
    #     result.append(root.val)  # Root first
    #     result.extend(preorder_recursive(root.left))   # Then left
    #     result.extend(preorder_recursive(root.right))  # Then right
    #     return result

    pass


def inorder_recursive(root):
    """
    Inorder traversal: Left → Root → Right

    Args:
        root: TreeNode, root of binary tree

    Returns:
        list of node values in inorder
    """
    # TODO: Base case
    #     if not root:
    #         return []

    # TODO: Process left, then root, then right
    #     result = []
    #     result.extend(inorder_recursive(root.left))    # Left first
    #     result.append(root.val)  # Then root
    #     result.extend(inorder_recursive(root.right))   # Then right
    #     return result

    pass


def postorder_recursive(root):
    """
    Postorder traversal: Left → Right → Root

    Args:
        root: TreeNode, root of binary tree

    Returns:
        list of node values in postorder
    """
    # TODO: Base case
    #     if not root:
    #         return []

    # TODO: Process left, then right, then root
    #     result = []
    #     result.extend(postorder_recursive(root.left))   # Left first
    #     result.extend(postorder_recursive(root.right))  # Then right
    #     result.append(root.val)  # Then root (after children)
    #     return result

    pass


# ============================================================================
# DFS TRAVERSALS - ITERATIVE
# ============================================================================

def preorder_iterative(root):
    """
    Preorder traversal using stack (iterative).

    Args:
        root: TreeNode

    Returns:
        list of node values in preorder
    """
    # TODO: Handle empty tree
    #     if not root:
    #         return []

    # TODO: Initialize result and stack
    #     result = []
    #     stack = [root]

    # TODO: Process stack
    #     while stack:
    #         node = stack.pop()
    #         result.append(node.val)
    #
    #         # Push right first (so left is processed first)
    #         if node.right:
    #             stack.append(node.right)
    #         if node.left:
    #             stack.append(node.left)

    # TODO: Return result
    #     return result

    pass


def inorder_iterative(root):
    """
    Inorder traversal using stack (iterative).

    Args:
        root: TreeNode

    Returns:
        list of node values in inorder
    """
    # TODO: Initialize result and stack
    #     result = []
    #     stack = []
    #     current = root

    # TODO: Process nodes
    #     while current or stack:
    #         # Go all the way left
    #         while current:
    #             stack.append(current)
    #             current = current.left
    #
    #         # Process node
    #         current = stack.pop()
    #         result.append(current.val)
    #
    #         # Go right
    #         current = current.right

    # TODO: Return result
    #     return result

    pass


def postorder_iterative(root):
    """
    Postorder traversal using stack (iterative).
    Trick: Do reverse preorder (Root → Right → Left), then reverse result.

    Args:
        root: TreeNode

    Returns:
        list of node values in postorder
    """
    # TODO: Handle empty tree
    #     if not root:
    #         return []

    # TODO: Initialize result and stack
    #     result = []
    #     stack = [root]

    # TODO: Do reverse preorder
    #     while stack:
    #         node = stack.pop()
    #         result.append(node.val)
    #
    #         # Push left first (so right is processed first)
    #         if node.left:
    #             stack.append(node.left)
    #         if node.right:
    #             stack.append(node.right)

    # TODO: Reverse to get postorder
    #     return result[::-1]

    pass


# ============================================================================
# BFS TRAVERSAL
# ============================================================================

def level_order(root):
    """
    Level order traversal (BFS) - basic version.

    Args:
        root: TreeNode

    Returns:
        list of node values in level order
    """
    # TODO: Handle empty tree
    #     if not root:
    #         return []

    # TODO: Import deque
    #     from collections import deque

    # TODO: Initialize result and queue
    #     result = []
    #     queue = deque([root])

    # TODO: Process queue
    #     while queue:
    #         node = queue.popleft()
    #         result.append(node.val)
    #
    #         # Add children to queue
    #         if node.left:
    #             queue.append(node.left)
    #         if node.right:
    #             queue.append(node.right)

    # TODO: Return result
    #     return result

    pass


def level_order_grouped(root):
    """
    Level order traversal - grouped by level.

    Args:
        root: TreeNode

    Returns:
        list of lists, each sublist contains nodes at one level
    """
    # TODO: Handle empty tree
    #     if not root:
    #         return []

    # TODO: Import deque
    #     from collections import deque

    # TODO: Initialize result and queue
    #     result = []
    #     queue = deque([root])

    # TODO: Process level by level
    #     while queue:
    #         level_size = len(queue)  # Snapshot current level size
    #         level_nodes = []
    #
    #         # Process all nodes at current level
    #         for _ in range(level_size):
    #             node = queue.popleft()
    #             level_nodes.append(node.val)
    #
    #             # Add children for next level
    #             if node.left:
    #                 queue.append(node.left)
    #             if node.right:
    #                 queue.append(node.right)
    #
    #         result.append(level_nodes)

    # TODO: Return result
    #     return result

    pass


# ============================================================================
# COMMON ALGORITHMS - BOTTOM-UP
# ============================================================================

def max_depth(root):
    """
    Find maximum depth (height) of tree.
    Bottom-up approach: collect heights from children.

    Args:
        root: TreeNode

    Returns:
        int, maximum depth
    """
    # TODO: Base case - empty tree has depth 0
    #     if not root:
    #         return 0

    # TODO: Get depths from children
    #     left_depth = max_depth(root.left)
    #     right_depth = max_depth(root.right)

    # TODO: Combine - max of children + 1
    #     return max(left_depth, right_depth) + 1

    pass


def min_depth(root):
    """
    Find minimum depth (shortest path to leaf).
    Be careful: must be path to LEAF (node with no children).

    Args:
        root: TreeNode

    Returns:
        int, minimum depth
    """
    # TODO: Base case - empty tree
    #     if not root:
    #         return 0

    # TODO: If one child is None, can't use it (not a leaf path)
    #     if not root.left:
    #         return min_depth(root.right) + 1
    #     if not root.right:
    #         return min_depth(root.left) + 1

    # TODO: Both children exist - take minimum
    #     left_depth = min_depth(root.left)
    #     right_depth = min_depth(root.right)
    #     return min(left_depth, right_depth) + 1

    pass


def is_balanced(root):
    """
    Check if tree is balanced (heights differ by at most 1).
    Bottom-up with early exit using -1 sentinel.

    Args:
        root: TreeNode

    Returns:
        bool, True if balanced
    """
    # TODO: Helper function that returns height or -1 if unbalanced
    #     def height(node):
    #         if not node:
    #             return 0
    #
    #         # Get children heights
    #         left_height = height(node.left)
    #         right_height = height(node.right)
    #
    #         # Early exit if unbalanced
    #         if left_height == -1 or right_height == -1:
    #             return -1
    #         if abs(left_height - right_height) > 1:
    #             return -1
    #
    #         # Return height if balanced
    #         return max(left_height, right_height) + 1

    # TODO: Check if tree is balanced
    #     return height(root) != -1

    pass


def diameter(root):
    """
    Find diameter of tree (longest path between any two nodes).
    Bottom-up with global state.

    Args:
        root: TreeNode

    Returns:
        int, diameter (number of edges)
    """
    # TODO: Use list to allow modification in nested function
    #     diameter_val = [0]

    # TODO: Helper function to calculate height and update diameter
    #     def height(node):
    #         if not node:
    #             return 0
    #
    #         left_height = height(node.left)
    #         right_height = height(node.right)
    #
    #         # Update diameter (path through current node)
    #         diameter_val[0] = max(diameter_val[0], left_height + right_height)
    #
    #         # Return height for parent
    #         return max(left_height, right_height) + 1

    # TODO: Calculate and return diameter
    #     height(root)
    #     return diameter_val[0]

    pass


# ============================================================================
# COMMON ALGORITHMS - TOP-DOWN
# ============================================================================

def has_path_sum(root, target_sum):
    """
    Check if root-to-leaf path exists with sum = targetSum.
    Top-down approach: pass remaining sum down.

    Args:
        root: TreeNode
        target_sum: int, target sum

    Returns:
        bool, True if such path exists
    """
    # TODO: Base case - empty tree
    #     if not root:
    #         return False

    # TODO: Check if leaf with matching sum
    #     if not root.left and not root.right:
    #         return root.val == target_sum

    # TODO: Recursively check children with remaining sum
    #     remaining = target_sum - root.val
    #     return (has_path_sum(root.left, remaining) or
    #             has_path_sum(root.right, remaining))

    pass


def all_paths_sum(root, target_sum):
    """
    Find all root-to-leaf paths with sum = targetSum.

    Args:
        root: TreeNode
        target_sum: int

    Returns:
        list of lists, each list is a path
    """
    # TODO: Initialize result
    #     result = []

    # TODO: Helper function with current path
    #     def dfs(node, remaining, path):
    #         if not node:
    #             return
    #
    #         # Add current node to path
    #         path.append(node.val)
    #
    #         # Check if leaf with target sum
    #         if not node.left and not node.right and remaining == node.val:
    #             result.append(path[:])  # Copy path
    #
    #         # Recursively check children
    #         dfs(node.left, remaining - node.val, path)
    #         dfs(node.right, remaining - node.val, path)
    #
    #         # Backtrack
    #         path.pop()

    # TODO: Start DFS
    #     dfs(root, target_sum, [])
    #     return result

    pass


# ============================================================================
# TREE MANIPULATION
# ============================================================================

def invert_tree(root):
    """
    Mirror the tree (swap all left and right children).

    Args:
        root: TreeNode

    Returns:
        TreeNode, root of inverted tree
    """
    # TODO: Base case
    #     if not root:
    #         return None

    # TODO: Recursively invert subtrees
    #     left = invert_tree(root.left)
    #     right = invert_tree(root.right)

    # TODO: Swap children
    #     root.left = right
    #     root.right = left

    # TODO: Return root
    #     return root

    pass


def is_same_tree(p, q):
    """
    Check if two trees are identical.

    Args:
        p: TreeNode, first tree
        q: TreeNode, second tree

    Returns:
        bool, True if identical
    """
    # TODO: Both empty - identical
    #     if not p and not q:
    #         return True

    # TODO: One empty, one not - not identical
    #     if not p or not q:
    #         return False

    # TODO: Values must match and subtrees must match
    #     return (p.val == q.val and
    #             is_same_tree(p.left, q.left) and
    #             is_same_tree(p.right, q.right))

    pass


def is_symmetric(root):
    """
    Check if tree is symmetric (mirror of itself).

    Args:
        root: TreeNode

    Returns:
        bool, True if symmetric
    """
    # TODO: Helper function to check if two trees are mirrors
    #     def is_mirror(left, right):
    #         if not left and not right:
    #             return True
    #         if not left or not right:
    #             return False
    #
    #         return (left.val == right.val and
    #                 is_mirror(left.left, right.right) and
    #                 is_mirror(left.right, right.left))

    # TODO: Check if left and right subtrees are mirrors
    #     if not root:
    #         return True
    #     return is_mirror(root.left, root.right)

    pass


# ============================================================================
# LOWEST COMMON ANCESTOR
# ============================================================================

def lowest_common_ancestor(root, p, q):
    """
    Find lowest common ancestor of two nodes.
    Bottom-up approach.

    Args:
        root: TreeNode
        p: TreeNode, first node
        q: TreeNode, second node

    Returns:
        TreeNode, LCA of p and q
    """
    # TODO: Base case - found one of nodes or reached null
    #     if not root or root == p or root == q:
    #         return root

    # TODO: Search in left and right subtrees
    #     left = lowest_common_ancestor(root.left, p, q)
    #     right = lowest_common_ancestor(root.right, p, q)

    # TODO: Both found in different subtrees - current node is LCA
    #     if left and right:
    #         return root

    # TODO: One found - return it (propagate up)
    #     return left if left else right

    pass


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def create_tree_from_list(values):
    """
    Create binary tree from level-order list.
    None represents missing node.

    Args:
        values: list, level-order values (None for missing nodes)

    Returns:
        TreeNode, root of created tree
    """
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


def tree_to_list(root):
    """
    Convert tree to level-order list.

    Args:
        root: TreeNode

    Returns:
        list, level-order values (None for missing nodes)
    """
    if not root:
        return []

    from collections import deque

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing Nones
    while result and result[-1] is None:
        result.pop()

    return result


def print_tree(root, level=0, prefix="Root: "):
    """
    Print tree structure (rotated 90 degrees).

    Args:
        root: TreeNode
        level: int, current level
        prefix: str, prefix for this node
    """
    if root is not None:
        print(" " * (level * 4) + prefix + str(root.val))
        if root.left is not None or root.right is not None:
            if root.left:
                print_tree(root.left, level + 1, "L--- ")
            else:
                print(" " * ((level + 1) * 4) + "L--- None")
            if root.right:
                print_tree(root.right, level + 1, "R--- ")
            else:
                print(" " * ((level + 1) * 4) + "R--- None")


# ============================================================================
# TEST CASES
# ============================================================================

if __name__ == "__main__":
    print("Testing Binary Tree Algorithms:")
    print("=" * 60)

    # Create test tree:
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    tree1 = create_tree_from_list([1, 2, 3, 4, 5])

    print("\nTest Tree 1:")
    print_tree(tree1)

    # Test 1: Preorder traversal (recursive)
    result1 = preorder_recursive(tree1)
    assert result1 == [1, 2, 4, 5, 3]
    print("✓ Test 1: Preorder (recursive) → [1, 2, 4, 5, 3]")

    # Test 2: Inorder traversal (recursive)
    result2 = inorder_recursive(tree1)
    assert result2 == [4, 2, 5, 1, 3]
    print("✓ Test 2: Inorder (recursive) → [4, 2, 5, 1, 3]")

    # Test 3: Postorder traversal (recursive)
    result3 = postorder_recursive(tree1)
    assert result3 == [4, 5, 2, 3, 1]
    print("✓ Test 3: Postorder (recursive) → [4, 5, 2, 3, 1]")

    # Test 4: Preorder traversal (iterative)
    result4 = preorder_iterative(tree1)
    assert result4 == [1, 2, 4, 5, 3]
    print("✓ Test 4: Preorder (iterative) → [1, 2, 4, 5, 3]")

    # Test 5: Inorder traversal (iterative)
    result5 = inorder_iterative(tree1)
    assert result5 == [4, 2, 5, 1, 3]
    print("✓ Test 5: Inorder (iterative) → [4, 2, 5, 1, 3]")

    # Test 6: Postorder traversal (iterative)
    result6 = postorder_iterative(tree1)
    assert result6 == [4, 5, 2, 3, 1]
    print("✓ Test 6: Postorder (iterative) → [4, 5, 2, 3, 1]")

    # Test 7: Level order traversal
    result7 = level_order(tree1)
    assert result7 == [1, 2, 3, 4, 5]
    print("✓ Test 7: Level order → [1, 2, 3, 4, 5]")

    # Test 8: Level order grouped
    result8 = level_order_grouped(tree1)
    assert result8 == [[1], [2, 3], [4, 5]]
    print("✓ Test 8: Level order grouped → [[1], [2, 3], [4, 5]]")

    # Test 9: Max depth
    depth = max_depth(tree1)
    assert depth == 3
    print("✓ Test 9: Max depth → 3")

    # Test 10: Min depth
    min_d = min_depth(tree1)
    assert min_d == 2  # Path: 1 → 3
    print("✓ Test 10: Min depth → 2")

    # Test 11: Is balanced
    balanced = is_balanced(tree1)
    assert balanced == True
    print("✓ Test 11: Is balanced → True")

    # Test 12: Diameter
    diam = diameter(tree1)
    assert diam == 3  # Path: 4 → 2 → 5 (3 edges)
    print("✓ Test 12: Diameter → 3")

    # Create test tree for path sum:
    #       5
    #      / \
    #     4   8
    #    /   / \
    #   11  13  4
    #  /  \      \
    # 7    2      1
    tree2 = create_tree_from_list([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])

    print("\nTest Tree 2:")
    print_tree(tree2)

    # Test 13: Has path sum
    has_sum = has_path_sum(tree2, 22)  # Path: 5 → 4 → 11 → 2
    assert has_sum == True
    print("✓ Test 13: Has path sum (22) → True")

    # Test 14: All paths with sum
    paths = all_paths_sum(tree2, 22)
    assert [5, 4, 11, 2] in paths
    print("✓ Test 14: All paths with sum (22) → [[5, 4, 11, 2]]")

    # Test 15: Invert tree
    tree3 = create_tree_from_list([1, 2, 3])
    inverted = invert_tree(tree3)
    assert tree_to_list(inverted) == [1, 3, 2]
    print("✓ Test 15: Invert tree [1,2,3] → [1,3,2]")

    # Test 16: Is same tree
    tree4 = create_tree_from_list([1, 2, 3])
    tree5 = create_tree_from_list([1, 2, 3])
    same = is_same_tree(tree4, tree5)
    assert same == True
    print("✓ Test 16: Is same tree → True")

    # Test 17: Is symmetric
    tree6 = create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
    symmetric = is_symmetric(tree6)
    assert symmetric == True
    print("✓ Test 17: Is symmetric → True")

    # Test 18: Lowest common ancestor
    tree7 = create_tree_from_list([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    # Find nodes with values 5 and 1
    def find_node(root, val):
        if not root:
            return None
        if root.val == val:
            return root
        left = find_node(root.left, val)
        if left:
            return left
        return find_node(root.right, val)

    node_5 = find_node(tree7, 5)
    node_1 = find_node(tree7, 1)
    lca = lowest_common_ancestor(tree7, node_5, node_1)
    assert lca.val == 3
    print("✓ Test 18: LCA of 5 and 1 → 3")

    # Test 19: Empty tree
    assert max_depth(None) == 0
    print("✓ Test 19: Empty tree depth → 0")

    # Test 20: Single node
    tree8 = create_tree_from_list([1])
    assert max_depth(tree8) == 1
    print("✓ Test 20: Single node depth → 1")

    # Test 21: Unbalanced tree
    tree9 = create_tree_from_list([1, 2, None, 3, None, 4])
    assert is_balanced(tree9) == False
    print("✓ Test 21: Unbalanced tree → False")

    # Test 22: Create and convert tree
    values = [1, 2, 3, None, 4, 5]
    tree10 = create_tree_from_list(values)
    converted = tree_to_list(tree10)
    assert converted == [1, 2, 3, None, 4, 5]
    print("✓ Test 22: Create/convert tree → [1, 2, 3, None, 4, 5]")

    print("\nAll tests passed! 🎉")
