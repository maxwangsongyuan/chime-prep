"""
Binary Search Tree (BST) Template - Practice File

TODO: Implement BST algorithms
- TreeNode class definition
- Search in BST
- Insert into BST
- Delete from BST
- Validate BST
- Inorder traversal
- Kth smallest element
- Range sum BST
- Sorted array to BST
- BST to Greater Tree
- Find successor/predecessor
"""


class TreeNode:
    """Binary tree node definition."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def search_bst(root, target):
    """
    Search for value in BST.

    Args:
        root: root of BST
        target: value to find

    Returns:
        TreeNode with target value, or None if not found
    """
    # TODO: Iterative approach (O(1) space)
    #     current = root
    #     while current:
    #         if target == current.val:
    #             return current
    #         elif target < current.val:
    #             current = current.left
    #         else:
    #             current = current.right
    #
    #     return None

    pass


def search_bst_recursive(root, target):
    """
    Search for value in BST (recursive).

    Args:
        root: root of BST
        target: value to find

    Returns:
        TreeNode with target value, or None if not found
    """
    # TODO: Base case - empty tree or found
    #     if not root or root.val == target:
    #         return root

    # TODO: Recursive case - go left or right
    #     if target < root.val:
    #         return search_bst_recursive(root.left, target)
    #     else:
    #         return search_bst_recursive(root.right, target)

    pass


def insert_bst(root, val):
    """
    Insert value into BST.

    Args:
        root: root of BST
        val: value to insert

    Returns:
        root of modified BST
    """
    # TODO: Base case - empty tree or leaf position
    #     if not root:
    #         return TreeNode(val)

    # TODO: Navigate to correct position
    #     if val < root.val:
    #         root.left = insert_bst(root.left, val)
    #     elif val > root.val:
    #         root.right = insert_bst(root.right, val)
    #     # else: val == root.val, ignore duplicates

    # TODO: Return root
    #     return root

    pass


def delete_bst(root, val):
    """
    Delete value from BST.

    Args:
        root: root of BST
        val: value to delete

    Returns:
        root of modified BST
    """
    # TODO: Base case - empty tree
    #     if not root:
    #         return None

    # TODO: Navigate to node to delete
    #     if val < root.val:
    #         root.left = delete_bst(root.left, val)
    #     elif val > root.val:
    #         root.right = delete_bst(root.right, val)
    #     else:
    #         # Found node to delete! Handle 3 cases:

    # TODO: Case 1 - Leaf node (no children)
    #         if not root.left and not root.right:
    #             return None

    # TODO: Case 2 - One child
    #         if not root.left:
    #             return root.right
    #         if not root.right:
    #             return root.left

    # TODO: Case 3 - Two children
    #         # Replace with inorder successor (leftmost in right subtree)
    #         successor = find_min(root.right)
    #         root.val = successor.val
    #         root.right = delete_bst(root.right, successor.val)

    # TODO: Return root
    #     return root

    pass


def find_min(node):
    """
    Find minimum value node (leftmost) in tree.

    Args:
        node: root of subtree

    Returns:
        node with minimum value
    """
    # TODO: Go left until no more left child
    #     while node.left:
    #         node = node.left
    #     return node

    pass


def find_max(node):
    """
    Find maximum value node (rightmost) in tree.

    Args:
        node: root of subtree

    Returns:
        node with maximum value
    """
    # TODO: Go right until no more right child
    #     while node.right:
    #         node = node.right
    #     return node

    pass


def is_valid_bst(root):
    """
    Check if tree is a valid BST.

    Args:
        root: root of tree to validate

    Returns:
        True if valid BST, False otherwise
    """
    # TODO: Use helper with valid range [min, max]
    #     def validate(node, min_val, max_val):
    #         # Empty tree is valid
    #         if not node:
    #             return True
    #
    #         # Check current node is in valid range
    #         if not (min_val < node.val < max_val):
    #             return False
    #
    #         # Validate subtrees with updated ranges
    #         return (validate(node.left, min_val, node.val) and
    #                 validate(node.right, node.val, max_val))
    #
    #     return validate(root, float('-inf'), float('inf'))

    pass


def inorder_traversal(root):
    """
    Inorder traversal of BST (gives sorted order).

    Args:
        root: root of BST

    Returns:
        list of values in sorted order
    """
    # TODO: Initialize result list
    #     result = []

    # TODO: Define recursive helper
    #     def inorder(node):
    #         if not node:
    #             return
    #         inorder(node.left)      # Left
    #         result.append(node.val) # Root
    #         inorder(node.right)     # Right

    # TODO: Start traversal and return
    #     inorder(root)
    #     return result

    pass


def inorder_iterative(root):
    """
    Inorder traversal (iterative using stack).

    Args:
        root: root of BST

    Returns:
        list of values in sorted order
    """
    # TODO: Initialize stack and result
    #     result = []
    #     stack = []
    #     current = root

    # TODO: Process nodes
    #     while current or stack:
    #         # Go left as far as possible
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


def kth_smallest(root, k):
    """
    Find kth smallest element in BST (1-indexed).

    Args:
        root: root of BST
        k: kth smallest (1 = smallest)

    Returns:
        kth smallest value
    """
    # TODO: Use inorder traversal, stop at kth element
    #     self.count = 0
    #     self.result = None
    #
    #     def inorder(node):
    #         if not node or self.result is not None:
    #             return
    #
    #         inorder(node.left)
    #
    #         self.count += 1
    #         if self.count == k:
    #             self.result = node.val
    #             return
    #
    #         inorder(node.right)
    #
    #     inorder(root)
    #     return self.result

    pass


def range_sum_bst(root, low, high):
    """
    Sum all values in range [low, high].

    Args:
        root: root of BST
        low: minimum value in range
        high: maximum value in range

    Returns:
        sum of values in range
    """
    # TODO: Base case - empty tree
    #     if not root:
    #         return 0

    # TODO: Prune branches using BST property
    #     # Current node < low, only check right
    #     if root.val < low:
    #         return range_sum_bst(root.right, low, high)
    #
    #     # Current node > high, only check left
    #     if root.val > high:
    #         return range_sum_bst(root.left, low, high)

    # TODO: Current node in range, check both subtrees
    #     return (root.val +
    #             range_sum_bst(root.left, low, high) +
    #             range_sum_bst(root.right, low, high))

    pass


def sorted_array_to_bst(nums):
    """
    Convert sorted array to balanced BST.

    Args:
        nums: sorted array

    Returns:
        root of balanced BST
    """
    # TODO: Base case - empty array
    #     if not nums:
    #         return None

    # TODO: Middle element becomes root
    #     mid = len(nums) // 2
    #     root = TreeNode(nums[mid])

    # TODO: Recursively build left and right subtrees
    #     root.left = sorted_array_to_bst(nums[:mid])
    #     root.right = sorted_array_to_bst(nums[mid + 1:])

    # TODO: Return root
    #     return root

    pass


def bst_to_greater_tree(root):
    """
    Convert BST to Greater Sum Tree.
    Each node = original value + sum of all larger values.

    Args:
        root: root of BST

    Returns:
        root of Greater Sum Tree
    """
    # TODO: Use reverse inorder (Right → Root → Left)
    #     self.sum = 0
    #
    #     def reverse_inorder(node):
    #         if not node:
    #             return
    #
    #         # Process right first (larger values)
    #         reverse_inorder(node.right)
    #
    #         # Update current node
    #         self.sum += node.val
    #         node.val = self.sum
    #
    #         # Process left (smaller values)
    #         reverse_inorder(node.left)
    #
    #     reverse_inorder(root)
    #     return root

    pass


def find_successor(root, node):
    """
    Find inorder successor of node in BST.

    Args:
        root: root of BST
        node: node to find successor for

    Returns:
        successor node, or None if no successor
    """
    # TODO: Case 1 - Node has right subtree
    #     # Successor is leftmost in right subtree
    #     if node.right:
    #         return find_min(node.right)

    # TODO: Case 2 - Node has no right subtree
    #     # Successor is ancestor where we took left turn
    #     successor = None
    #     current = root
    #
    #     while current:
    #         if node.val < current.val:
    #             successor = current  # Potential successor
    #             current = current.left
    #         elif node.val > current.val:
    #             current = current.right
    #         else:
    #             break  # Found the node
    #
    #     return successor

    pass


def find_predecessor(root, node):
    """
    Find inorder predecessor of node in BST.

    Args:
        root: root of BST
        node: node to find predecessor for

    Returns:
        predecessor node, or None if no predecessor
    """
    # TODO: Case 1 - Node has left subtree
    #     # Predecessor is rightmost in left subtree
    #     if node.left:
    #         return find_max(node.left)

    # TODO: Case 2 - Node has no left subtree
    #     # Predecessor is ancestor where we took right turn
    #     predecessor = None
    #     current = root
    #
    #     while current:
    #         if node.val > current.val:
    #             predecessor = current  # Potential predecessor
    #             current = current.right
    #         elif node.val < current.val:
    #             current = current.left
    #         else:
    #             break  # Found the node
    #
    #     return predecessor

    pass


def lowest_common_ancestor_bst(root, p, q):
    """
    Find lowest common ancestor in BST.

    Args:
        root: root of BST
        p: first node
        q: second node

    Returns:
        lowest common ancestor node
    """
    # TODO: Use BST property to find split point
    #     current = root
    #
    #     while current:
    #         # Both in left subtree
    #         if p.val < current.val and q.val < current.val:
    #             current = current.left
    #         # Both in right subtree
    #         elif p.val > current.val and q.val > current.val:
    #             current = current.right
    #         # Split point found (or one is current)
    #         else:
    #             return current

    pass


def get_height(root):
    """
    Get height of BST.

    Args:
        root: root of BST

    Returns:
        height of tree (number of edges on longest path)
    """
    # TODO: Base case - empty tree has height -1
    #     if not root:
    #         return -1

    # TODO: Height = 1 + max(left_height, right_height)
    #     return 1 + max(get_height(root.left), get_height(root.right))

    pass


def is_balanced(root):
    """
    Check if BST is height-balanced.
    (For every node, left and right subtree heights differ by at most 1)

    Args:
        root: root of BST

    Returns:
        True if balanced, False otherwise
    """
    # TODO: Use helper that returns (is_balanced, height)
    #     def check_balance(node):
    #         # Empty tree is balanced with height -1
    #         if not node:
    #             return True, -1
    #
    #         # Check left subtree
    #         left_balanced, left_height = check_balance(node.left)
    #         if not left_balanced:
    #             return False, 0
    #
    #         # Check right subtree
    #         right_balanced, right_height = check_balance(node.right)
    #         if not right_balanced:
    #             return False, 0
    #
    #         # Check current node
    #         balanced = abs(left_height - right_height) <= 1
    #         height = 1 + max(left_height, right_height)
    #
    #         return balanced, height
    #
    #     return check_balance(root)[0]

    pass


# Helper functions for testing
def build_bst(values):
    """Build BST from list of values."""
    if not values:
        return None
    root = None
    for val in values:
        root = insert_bst(root, val)
    return root


def tree_to_list(root):
    """Convert tree to list (inorder)."""
    return inorder_traversal(root)


def print_tree(root, level=0, prefix="Root: "):
    """Print tree structure."""
    if root:
        print(" " * (level * 4) + prefix + str(root.val))
        if root.left or root.right:
            if root.left:
                print_tree(root.left, level + 1, "L--- ")
            else:
                print(" " * ((level + 1) * 4) + "L--- None")
            if root.right:
                print_tree(root.right, level + 1, "R--- ")
            else:
                print(" " * ((level + 1) * 4) + "R--- None")


# Test your implementation
if __name__ == "__main__":
    print("Testing BST Operations:")
    print("=" * 60)

    # Test 1: Build BST
    values = [5, 3, 7, 2, 4, 6, 8]
    root = build_bst(values)
    print("✓ Test 1: Built BST from", values)
    print_tree(root)

    # Test 2: Search
    found = search_bst(root, 4)
    assert found and found.val == 4
    not_found = search_bst(root, 10)
    assert not_found is None
    print("\n✓ Test 2: Search found 4, didn't find 10")

    # Test 3: Inorder traversal (should be sorted)
    inorder = inorder_traversal(root)
    assert inorder == [2, 3, 4, 5, 6, 7, 8]
    print("✓ Test 3: Inorder traversal →", inorder)

    # Test 4: Validate BST
    assert is_valid_bst(root) == True
    print("✓ Test 4: Valid BST")

    # Test 5: Kth smallest
    kth = kth_smallest(root, 3)
    assert kth == 4  # 3rd smallest is 4
    print("✓ Test 5: 3rd smallest → 4")

    # Test 6: Range sum
    range_sum = range_sum_bst(root, 3, 7)
    assert range_sum == 3 + 4 + 5 + 6 + 7  # Sum of [3,4,5,6,7]
    print("✓ Test 6: Range sum [3,7] → 25")

    # Test 7: Delete leaf
    root = delete_bst(root, 2)
    inorder = inorder_traversal(root)
    assert inorder == [3, 4, 5, 6, 7, 8]
    print("✓ Test 7: Delete leaf 2 →", inorder)

    # Test 8: Delete node with one child
    root = delete_bst(root, 7)
    inorder = inorder_traversal(root)
    assert inorder == [3, 4, 5, 6, 8]
    print("✓ Test 8: Delete node 7 (one child) →", inorder)

    # Test 9: Delete node with two children
    root = delete_bst(root, 5)
    inorder = inorder_traversal(root)
    assert inorder == [3, 4, 6, 8]
    print("✓ Test 9: Delete root 5 (two children) →", inorder)

    # Test 10: Sorted array to BST
    sorted_arr = [1, 2, 3, 4, 5, 6, 7]
    balanced_bst = sorted_array_to_bst(sorted_arr)
    assert is_valid_bst(balanced_bst)
    assert inorder_traversal(balanced_bst) == sorted_arr
    print("\n✓ Test 10: Sorted array to balanced BST")
    print_tree(balanced_bst)

    # Test 11: BST to Greater Tree
    bst = build_bst([4, 1, 6, 0, 2, 5, 7, None, None, None, 3, None, None, None, 8])
    greater_tree = bst_to_greater_tree(bst)
    print("\n✓ Test 11: BST to Greater Tree")
    print_tree(greater_tree)

    # Test 12: Height
    height = get_height(balanced_bst)
    assert height == 2  # Balanced tree of 7 nodes has height 2
    print("\n✓ Test 12: Height of balanced tree → 2")

    # Test 13: Is balanced
    assert is_balanced(balanced_bst) == True
    skewed = build_bst([1, 2, 3, 4, 5])  # Right-skewed
    assert is_balanced(skewed) == False
    print("✓ Test 13: Balanced tree check")

    # Test 14: Lowest common ancestor
    bst = build_bst([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    node2 = search_bst(bst, 2)
    node8 = search_bst(bst, 8)
    lca = lowest_common_ancestor_bst(bst, node2, node8)
    assert lca.val == 6
    print("✓ Test 14: LCA(2, 8) → 6")

    # Test 15: Successor and predecessor
    node4 = search_bst(bst, 4)
    successor = find_successor(bst, node4)
    predecessor = find_predecessor(bst, node4)
    assert successor.val == 5
    assert predecessor.val == 3
    print("✓ Test 15: Successor(4) → 5, Predecessor(4) → 3")

    # Test 16: Edge cases
    empty_bst = None
    assert is_valid_bst(empty_bst) == True
    assert inorder_traversal(empty_bst) == []
    print("\n✓ Test 16: Empty BST edge cases")

    # Test 17: Single node
    single = TreeNode(5)
    assert is_valid_bst(single) == True
    assert inorder_traversal(single) == [5]
    assert get_height(single) == 0
    print("✓ Test 17: Single node edge cases")

    # Test 18: Invalid BST
    invalid = TreeNode(5)
    invalid.left = TreeNode(6)  # Violates BST property
    assert is_valid_bst(invalid) == False
    print("✓ Test 18: Invalid BST detected")

    # Test 19: Duplicate handling
    dup_bst = build_bst([5, 3, 7, 3])  # Try to insert duplicate 3
    inorder = inorder_traversal(dup_bst)
    assert inorder.count(3) == 1  # Should ignore duplicate
    print("✓ Test 19: Duplicate values ignored")

    # Test 20: Large BST
    import random
    large_values = random.sample(range(1, 1001), 100)
    large_bst = build_bst(large_values)
    assert is_valid_bst(large_bst)
    assert len(inorder_traversal(large_bst)) == 100
    print("✓ Test 20: Large BST (100 nodes) validated")

    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)

    print("\nKey BST Properties Demonstrated:")
    print("1. Inorder traversal gives sorted order")
    print("2. Search, insert, delete in O(h) time")
    print("3. BST property maintained after modifications")
    print("4. Efficient range queries using pruning")
    print("5. Balanced BST has height O(log n)")
