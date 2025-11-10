"""
Trie (Prefix Tree) Template - Practice File

TODO: Implement Trie data structure and operations
- Basic TrieNode structure
- Insert word
- Search exact word
- Search prefix (starts with)
- Delete word
- Get all words with prefix (autocomplete)
- Trie with wildcards
- Count words with prefix
"""


class TrieNode:
    """
    TrieNode represents a single node in the Trie.

    Attributes:
        children: dict mapping character to TrieNode
        is_end_of_word: boolean marking if this node ends a word
    """

    def __init__(self):
        # TODO: Initialize node attributes
        #     self.children = {}  # Character -> TrieNode mapping
        #     self.is_end_of_word = False  # True if this node ends a word

        pass


class Trie:
    """
    Trie (Prefix Tree) data structure.

    Core operations:
    - insert(word): Add word to trie
    - search(word): Check if exact word exists
    - starts_with(prefix): Check if any word starts with prefix
    - delete(word): Remove word from trie
    - get_words_with_prefix(prefix): Get all words starting with prefix
    """

    def __init__(self):
        # TODO: Initialize trie with root node
        #     self.root = TrieNode()

        pass

    def insert(self, word: str) -> None:
        """
        Insert word into trie.

        Args:
            word: string to insert

        Time: O(m) where m is length of word
        Space: O(m) for new nodes (worst case)
        """
        # TODO: Start from root
        #     node = self.root

        # TODO: Traverse/create path for each character
        #     for char in word:
        #         if char not in node.children:
        #             node.children[char] = TrieNode()
        #         node = node.children[char]

        # TODO: Mark end of word
        #     node.is_end_of_word = True

        pass

    def search(self, word: str) -> bool:
        """
        Search for exact word in trie.

        Args:
            word: string to search for

        Returns:
            True if word exists, False otherwise

        Time: O(m) where m is length of word
        Space: O(1)
        """
        # TODO: Start from root
        #     node = self.root

        # TODO: Traverse path for each character
        #     for char in word:
        #         if char not in node.children:
        #             return False  # Character path doesn't exist
        #         node = node.children[char]

        # TODO: Check if this node marks end of word
        #     return node.is_end_of_word

        pass

    def starts_with(self, prefix: str) -> bool:
        """
        Check if any word starts with given prefix.

        Args:
            prefix: prefix string to check

        Returns:
            True if any word starts with prefix, False otherwise

        Time: O(m) where m is length of prefix
        Space: O(1)
        """
        # TODO: Start from root
        #     node = self.root

        # TODO: Traverse path for each character
        #     for char in prefix:
        #         if char not in node.children:
        #             return False  # Prefix path doesn't exist
        #         node = node.children[char]

        # TODO: If we completed the path, prefix exists
        #     return True

        pass

    def delete(self, word: str) -> bool:
        """
        Delete word from trie.

        Args:
            word: string to delete

        Returns:
            True if word was deleted, False if word didn't exist

        Time: O(m) where m is length of word
        Space: O(m) for recursion stack
        """
        # TODO: Use helper function for recursive deletion
        #     def _delete_helper(node, word, index):
        #         # Base case: reached end of word
        #         if index == len(word):
        #             # Word doesn't exist
        #             if not node.is_end_of_word:
        #                 return False
        #
        #             # Unmark end of word
        #             node.is_end_of_word = False
        #
        #             # Delete node only if it has no children
        #             return len(node.children) == 0
        #
        #         char = word[index]
        #         if char not in node.children:
        #             return False  # Word doesn't exist
        #
        #         child = node.children[char]
        #         should_delete_child = _delete_helper(child, word, index + 1)
        #
        #         # Delete child node if needed
        #         if should_delete_child:
        #             del node.children[char]
        #             # Delete current node if it's not end of another word and has no children
        #             return not node.is_end_of_word and len(node.children) == 0
        #
        #         return False
        #
        #     return _delete_helper(self.root, word, 0)

        pass

    def get_words_with_prefix(self, prefix: str) -> list:
        """
        Get all words that start with given prefix (autocomplete).

        Args:
            prefix: prefix string

        Returns:
            list of all words starting with prefix

        Time: O(m + n) where m is prefix length, n is total characters in results
        Space: O(n) for result list
        """
        # TODO: Find the node at end of prefix
        #     node = self.root
        #     for char in prefix:
        #         if char not in node.children:
        #             return []  # No words with this prefix
        #         node = node.children[char]

        # TODO: DFS to collect all words from this node
        #     result = []
        #
        #     def _dfs(node, path):
        #         if node.is_end_of_word:
        #             result.append(prefix + path)
        #
        #         for char, child in node.children.items():
        #             _dfs(child, path + char)
        #
        #     _dfs(node, "")
        #     return result

        pass

    def count_words_with_prefix(self, prefix: str) -> int:
        """
        Count how many words start with given prefix.

        Args:
            prefix: prefix string

        Returns:
            number of words starting with prefix

        Time: O(m + n) where m is prefix length, n is subtree size
        Space: O(h) for recursion, h is height
        """
        # TODO: Find node at end of prefix
        #     node = self.root
        #     for char in prefix:
        #         if char not in node.children:
        #             return 0
        #         node = node.children[char]

        # TODO: DFS to count words in subtree
        #     def _count_words(node):
        #         count = 1 if node.is_end_of_word else 0
        #         for child in node.children.values():
        #             count += _count_words(child)
        #         return count
        #
        #     return _count_words(node)

        pass


class TrieWithWildcard:
    """
    Trie that supports wildcard '.' matching any character.
    Similar to LC 211: Design Add and Search Words Data Structure.
    """

    def __init__(self):
        # TODO: Initialize with root
        #     self.root = TrieNode()

        pass

    def add_word(self, word: str) -> None:
        """
        Add word to trie.
        Same as regular insert.
        """
        # TODO: Implement insert (same as regular Trie)
        #     node = self.root
        #     for char in word:
        #         if char not in node.children:
        #             node.children[char] = TrieNode()
        #         node = node.children[char]
        #     node.is_end_of_word = True

        pass

    def search(self, word: str) -> bool:
        """
        Search word with wildcard support.
        '.' matches any single character.

        Time: O(m) best case, O(26^k) worst case where k is number of dots
        Space: O(m) for recursion stack
        """
        # TODO: Use DFS helper for backtracking
        #     def _search_helper(word, index, node):
        #         # Base case: reached end of word
        #         if index == len(word):
        #             return node.is_end_of_word
        #
        #         char = word[index]
        #
        #         if char == '.':
        #             # Wildcard: try all children (backtracking)
        #             for child in node.children.values():
        #                 if _search_helper(word, index + 1, child):
        #                     return True
        #             return False
        #         else:
        #             # Regular character
        #             if char not in node.children:
        #                 return False
        #             return _search_helper(word, index + 1, node.children[char])
        #
        #     return _search_helper(word, 0, self.root)

        pass


class TrieNode_Array:
    """
    Array-based TrieNode for fixed character set (lowercase a-z).
    Faster access but uses more memory.
    """

    def __init__(self):
        # TODO: Initialize with fixed-size array
        #     self.children = [None] * 26  # For 'a' to 'z'
        #     self.is_end_of_word = False

        pass


class Trie_Array:
    """
    Trie using array-based nodes.
    Better performance when character set is known and small.
    """

    def __init__(self):
        # TODO: Initialize with array-based root
        #     self.root = TrieNode_Array()

        pass

    def _char_to_index(self, char: str) -> int:
        """Convert character to array index."""
        # TODO: Convert 'a' to 0, 'b' to 1, etc.
        #     return ord(char) - ord('a')

        pass

    def insert(self, word: str) -> None:
        """
        Insert word using array-based nodes.

        Time: O(m) where m is word length
        Space: O(m × 26) worst case
        """
        # TODO: Traverse/create path using array indices
        #     node = self.root
        #     for char in word:
        #         index = self._char_to_index(char)
        #         if node.children[index] is None:
        #             node.children[index] = TrieNode_Array()
        #         node = node.children[index]
        #     node.is_end_of_word = True

        pass

    def search(self, word: str) -> bool:
        """
        Search for exact word.

        Time: O(m)
        Space: O(1)
        """
        # TODO: Traverse path using array indices
        #     node = self.root
        #     for char in word:
        #         index = self._char_to_index(char)
        #         if node.children[index] is None:
        #             return False
        #         node = node.children[index]
        #     return node.is_end_of_word

        pass


def longest_common_prefix(words: list) -> str:
    """
    Find longest common prefix of all words using Trie.

    Args:
        words: list of strings

    Returns:
        longest common prefix string

    Time: O(S) where S is sum of all characters in all words
    Space: O(S) for trie
    """
    # TODO: Handle edge cases
    #     if not words:
    #         return ""

    # TODO: Build trie with all words
    #     trie = Trie()
    #     for word in words:
    #         trie.insert(word)

    # TODO: Traverse trie until we reach:
    #       - End of a word (is_end_of_word = True)
    #       - Node with multiple children (path splits)
    #     node = trie.root
    #     prefix = []
    #
    #     while len(node.children) == 1 and not node.is_end_of_word:
    #         char = list(node.children.keys())[0]
    #         prefix.append(char)
    #         node = node.children[char]

    # TODO: Return prefix
    #     return ''.join(prefix)

    pass


def replace_words(dictionary: list, sentence: str) -> str:
    """
    Replace words with their shortest root from dictionary.
    LC 648: Replace Words

    Args:
        dictionary: list of root words
        sentence: sentence to process

    Returns:
        sentence with words replaced by roots

    Time: O(D + S) where D is dictionary size, S is sentence size
    Space: O(D) for trie
    """
    # TODO: Build trie from dictionary
    #     trie = Trie()
    #     for root in dictionary:
    #         trie.insert(root)

    # TODO: Process each word in sentence
    #     def find_root(word):
    #         node = trie.root
    #         for i, char in enumerate(word):
    #             if char not in node.children:
    #                 return word  # No root found
    #             node = node.children[char]
    #             if node.is_end_of_word:
    #                 return word[:i+1]  # Found shortest root
    #         return word  # No root found
    #
    #     words = sentence.split()
    #     return ' '.join(find_root(word) for word in words)

    pass


# Test your implementation
if __name__ == "__main__":
    print("Testing Trie Implementation:")
    print("=" * 60)

    # Test 1: Basic insert and search
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    print("✓ Test 1: Insert and search")

    # Test 2: Starts with (prefix search)
    assert trie.starts_with("app") == True
    assert trie.starts_with("appl") == True
    assert trie.starts_with("ban") == False
    print("✓ Test 2: Starts with (prefix search)")

    # Test 3: Multiple words
    trie.insert("app")
    assert trie.search("app") == True
    assert trie.search("apple") == True
    print("✓ Test 3: Multiple words with shared prefix")

    # Test 4: Delete word
    assert trie.delete("app") == True
    assert trie.search("app") == False
    assert trie.search("apple") == True  # Other word unaffected
    print("✓ Test 4: Delete word")

    # Test 5: Delete non-existent word
    assert trie.delete("banana") == False
    print("✓ Test 5: Delete non-existent word → False")

    # Test 6: Get words with prefix (autocomplete)
    trie.insert("apple")
    trie.insert("application")
    trie.insert("apply")
    trie.insert("banana")
    words = trie.get_words_with_prefix("app")
    assert set(words) == {"apple", "application", "apply"}
    print("✓ Test 6: Get words with prefix → autocomplete")

    # Test 7: Count words with prefix
    count = trie.count_words_with_prefix("app")
    assert count == 3  # apple, application, apply
    print("✓ Test 7: Count words with prefix → 3")

    # Test 8: Empty prefix
    all_words = trie.get_words_with_prefix("")
    assert len(all_words) == 4  # apple, application, apply, banana
    print("✓ Test 8: Empty prefix → all words")

    # Test 9: Trie with wildcards
    trie_wild = TrieWithWildcard()
    trie_wild.add_word("bad")
    trie_wild.add_word("dad")
    trie_wild.add_word("mad")
    assert trie_wild.search("pad") == False
    assert trie_wild.search("bad") == True
    assert trie_wild.search(".ad") == True
    assert trie_wild.search("b..") == True
    print("✓ Test 9: Trie with wildcards")

    # Test 10: Array-based trie
    trie_arr = Trie_Array()
    trie_arr.insert("hello")
    trie_arr.insert("world")
    assert trie_arr.search("hello") == True
    assert trie_arr.search("hell") == False
    print("✓ Test 10: Array-based trie")

    # Test 11: Longest common prefix
    words1 = ["flower", "flow", "flight"]
    assert longest_common_prefix(words1) == "fl"
    words2 = ["dog", "racecar", "car"]
    assert longest_common_prefix(words2) == ""
    print("✓ Test 11: Longest common prefix")

    # Test 12: Replace words
    dictionary = ["cat", "bat", "rat"]
    sentence = "the cattle was rattled by the battery"
    result = replace_words(dictionary, sentence)
    assert result == "the cat was rat by the bat"
    print("✓ Test 12: Replace words with roots")

    # Test 13: Empty trie
    empty_trie = Trie()
    assert empty_trie.search("anything") == False
    assert empty_trie.starts_with("any") == False
    print("✓ Test 13: Empty trie → False")

    # Test 14: Single character
    trie_single = Trie()
    trie_single.insert("a")
    assert trie_single.search("a") == True
    assert trie_single.search("ab") == False
    print("✓ Test 14: Single character")

    # Test 15: Overlapping words
    trie_overlap = Trie()
    trie_overlap.insert("abc")
    trie_overlap.insert("abcd")
    trie_overlap.insert("ab")
    assert trie_overlap.search("ab") == True
    assert trie_overlap.search("abc") == True
    assert trie_overlap.search("abcd") == True
    assert trie_overlap.search("a") == False
    print("✓ Test 15: Overlapping words")

    # Test 16: Delete with shared prefix
    trie_del = Trie()
    trie_del.insert("apple")
    trie_del.insert("app")
    trie_del.delete("app")
    assert trie_del.search("app") == False
    assert trie_del.search("apple") == True  # Longer word unaffected
    print("✓ Test 16: Delete shorter word, longer remains")

    # Test 17: Delete longer word
    trie_del2 = Trie()
    trie_del2.insert("apple")
    trie_del2.insert("app")
    trie_del2.delete("apple")
    assert trie_del2.search("apple") == False
    assert trie_del2.search("app") == True  # Shorter word unaffected
    print("✓ Test 17: Delete longer word, shorter remains")

    # Test 18: Case sensitivity
    trie_case = Trie()
    trie_case.insert("Hello")
    assert trie_case.search("Hello") == True
    assert trie_case.search("hello") == False  # Case matters
    print("✓ Test 18: Case sensitivity")

    # Test 19: Special characters
    trie_special = Trie()
    trie_special.insert("hello-world")
    trie_special.insert("test_case")
    assert trie_special.search("hello-world") == True
    assert trie_special.search("test_case") == True
    print("✓ Test 19: Special characters (-, _)")

    # Test 20: Very long word
    trie_long = Trie()
    long_word = "a" * 1000
    trie_long.insert(long_word)
    assert trie_long.search(long_word) == True
    assert trie_long.starts_with("a" * 500) == True
    print("✓ Test 20: Very long word (1000 characters)")

    print("\nAll tests passed! 🎉")

    # Performance comparison
    print("\n" + "=" * 60)
    print("Performance Notes:")
    print("=" * 60)
    print("Dictionary-based Trie:")
    print("  ✓ Flexible - works with any character set")
    print("  ✓ Memory efficient - only creates needed nodes")
    print("  ✓ Good for Unicode, special characters")
    print("  - Slightly slower lookup (hash table overhead)")
    print("\nArray-based Trie:")
    print("  ✓ Faster lookup - direct array indexing")
    print("  ✓ Cache-friendly memory layout")
    print("  - Fixed character set only (e.g., a-z)")
    print("  - More memory usage (26 pointers per node)")
    print("\nWhen to use each:")
    print("  • Dictionary-based: Default choice, general purpose")
    print("  • Array-based: Performance-critical, known char set")
