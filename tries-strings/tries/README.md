# Tries (Prefix Trees)

**Difficulty**: Medium to Hard
**Interview Frequency**: ⭐⭐⭐⭐ High (especially for string-heavy problems)

## What is a Trie?

A **Trie** (pronounced "try") is a tree-based data structure that stores strings in a way that makes prefix operations extremely efficient. Each node represents a single character, and paths from root to nodes form strings.

**Key characteristics**:
- **Efficient prefix operations**: O(m) time where m is string length
- **Space-time tradeoff**: Uses more memory but faster than hash tables for prefix queries
- **No collisions**: Unlike hash tables, no hash collisions
- **Natural for strings**: Inherently designed for string operations

**Structure**:
```
         root
        /  |  \
       a   b   c
      / \   \
     p   t   a
    /     \   \
   p       e  t
  /         \
 l           s
 e

Words stored: "apple", "app", "bat", "bates", "cat"
```

## When to Use Tries

✅ **Use Tries when**:
- **Autocomplete/search suggestions**: Finding all words with given prefix
- **Dictionary operations**: Fast word lookup and prefix matching
- **Word games**: Scrabble, Boggle, word search puzzles
- **IP routing**: Longest prefix matching in routing tables
- **Spell checkers**: Finding words and suggesting corrections
- **String matching**: Multiple pattern searches

❌ **Don't use Tries when**:
- **Single word lookup**: Hash table is simpler and often faster
- **No prefix operations needed**: Overhead not justified
- **Memory constrained**: Tries use significant memory
- **Small dataset**: Overhead outweighs benefits

## Core Trie Node Structure

### Approach 1: Dictionary-based (More Flexible)

```python
class TrieNode:
    def __init__(self):
        self.children = {}  # Character -> TrieNode mapping
        self.is_end_of_word = False  # Marks complete word

    # Optional: Store additional data
    # self.count = 0  # Frequency of word
    # self.word = None  # Store the complete word here
```

**Pros**:
- Flexible (any character set)
- Memory efficient (only stores existing characters)
- Easy to implement

**Cons**:
- Slightly slower lookup (hash table overhead)

### Approach 2: Array-based (Faster, Fixed Character Set)

```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26  # For lowercase a-z
        self.is_end_of_word = False

    def get_index(self, char):
        return ord(char) - ord('a')
```

**Pros**:
- O(1) direct access
- Faster than dictionary

**Cons**:
- Fixed character set
- More memory (stores 26 pointers per node)

## Core Trie Operations

### 1. Insert Word

```python
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """
        Insert word into trie.

        Time: O(m) where m is length of word
        Space: O(m) in worst case (all new nodes)
        """
        node = self.root

        # Traverse/create path for each character
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        # Mark end of word
        node.is_end_of_word = True
```

**Walkthrough**:
```
Insert "apple":
root → a → p → p → l → e (mark as end)

Insert "app":
root → a → p → p (mark as end, 'e' already exists)
```

### 2. Search Word

```python
def search(self, word: str) -> bool:
    """
    Check if exact word exists in trie.

    Time: O(m)
    Space: O(1)
    """
    node = self.root

    # Traverse path
    for char in word:
        if char not in node.children:
            return False
        node = node.children[char]

    # Must be marked as end of word (not just prefix)
    return node.is_end_of_word
```

### 3. Search Prefix (Starts With)

```python
def starts_with(self, prefix: str) -> bool:
    """
    Check if any word starts with given prefix.

    Time: O(m)
    Space: O(1)
    """
    node = self.root

    # Traverse path
    for char in prefix:
        if char not in node.children:
            return False
        node = node.children[char]

    # Prefix exists (don't check is_end_of_word)
    return True
```

**Difference between search and starts_with**:
```python
trie = Trie()
trie.insert("apple")

trie.search("app")       # False (not a complete word)
trie.starts_with("app")  # True (valid prefix)
trie.search("apple")     # True (complete word)
```

### 4. Get All Words with Prefix

```python
def get_words_with_prefix(self, prefix: str) -> List[str]:
    """
    Return all words that start with given prefix.

    Time: O(m + n) where m is prefix length, n is total characters in results
    Space: O(n) for storing results

    Common in autocomplete systems.
    """
    # Find the node at end of prefix
    node = self.root
    for char in prefix:
        if char not in node.children:
            return []
        node = node.children[char]

    # Collect all words starting from this node
    results = []
    self._collect_words(node, prefix, results)
    return results

def _collect_words(self, node: TrieNode, current_word: str, results: List[str]):
    """DFS to collect all words from current node."""
    if node.is_end_of_word:
        results.append(current_word)

    # Recurse on all children
    for char, child_node in node.children.items():
        self._collect_words(child_node, current_word + char, results)
```

### 5. Delete Word (Advanced)

```python
def delete(self, word: str) -> bool:
    """
    Delete word from trie.

    Time: O(m)
    Space: O(m) for recursion stack

    Tricky: Must handle shared prefixes correctly.
    """
    def _delete_helper(node, word, depth):
        if depth == len(word):
            # Reached end of word
            if not node.is_end_of_word:
                return False  # Word doesn't exist

            node.is_end_of_word = False

            # If node has no children, it can be deleted
            return len(node.children) == 0

        char = word[depth]
        if char not in node.children:
            return False  # Word doesn't exist

        child = node.children[char]
        should_delete_child = _delete_helper(child, word, depth + 1)

        if should_delete_child:
            del node.children[char]

            # If node is not end of word and has no children
            return not node.is_end_of_word and len(node.children) == 0

        return False

    return _delete_helper(self.root, word, 0)
```

## Common Patterns

### Pattern 1: Basic Trie Implementation (LC 208)

**Use case**: Implement insert, search, starts_with operations.

```python
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
```

### Pattern 2: Trie with Wildcards (LC 211)

**Use case**: Support '.' wildcard that matches any character.

```python
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def search(self, word: str) -> bool:
        """Search with '.' wildcard support."""
        return self._search_helper(word, 0, self.root)

    def _search_helper(self, word, index, node):
        if index == len(word):
            return node.is_end_of_word

        char = word[index]

        if char == '.':
            # Try all possible children
            for child in node.children.values():
                if self._search_helper(word, index + 1, child):
                    return True
            return False
        else:
            if char not in node.children:
                return False
            return self._search_helper(word, index + 1, node.children[char])
```

**Key insight**: Wildcard requires trying all branches (backtracking).

### Pattern 3: Word Search in Grid (LC 212)

**Use case**: Find all words from dictionary in 2D grid.

```python
def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
    """
    Use Trie + DFS for efficient word search.

    Time: O(m × n × 4^L) where L is max word length
    Space: O(k) where k is total characters in all words

    Key optimization: Trie allows pruning invalid prefixes early.
    """
    # Build trie from word list
    trie = Trie()
    for word in words:
        trie.insert(word)

    result = set()
    m, n = len(board), len(board[0])

    def dfs(i, j, node, path):
        if node.is_end_of_word:
            result.add(path)

        if i < 0 or i >= m or j < 0 or j >= n:
            return

        char = board[i][j]
        if char not in node.children:
            return  # Not a valid prefix

        # Mark as visited
        board[i][j] = '#'

        # Explore 4 directions
        for di, dj in [(0,1), (1,0), (0,-1), (-1,0)]:
            dfs(i+di, j+dj, node.children[char], path + char)

        # Restore
        board[i][j] = char

    # Try starting from each cell
    for i in range(m):
        for j in range(n):
            dfs(i, j, trie.root, "")

    return list(result)
```

**Why Trie is essential here**:
- Without Trie: Check each word separately → O(m × n × 4^L × W) where W is number of words
- With Trie: Share common prefixes → O(m × n × 4^L)

### Pattern 4: Longest Common Prefix (LC 14)

**Use case**: Find longest common prefix among strings.

```python
def longestCommonPrefix(self, strs: List[str]) -> str:
    """
    Trie approach for longest common prefix.

    Time: O(S) where S is sum of all characters
    Space: O(S) for trie
    """
    if not strs:
        return ""

    # Build trie
    trie = Trie()
    for s in strs:
        trie.insert(s)

    # Traverse trie until branching or end of word
    node = trie.root
    prefix = []

    while len(node.children) == 1 and not node.is_end_of_word:
        char = list(node.children.keys())[0]
        prefix.append(char)
        node = node.children[char]

    return ''.join(prefix)
```

### Pattern 5: Autocomplete / Top K Frequent (LC 642)

**Use case**: Design search autocomplete system.

```python
class AutocompleteSystem:
    def __init__(self, sentences: List[str], times: List[int]):
        """
        Each node stores: children, is_end, and frequency count.
        """
        self.root = TrieNode()

        # Build trie with frequencies
        for sentence, count in zip(sentences, times):
            self._add_sentence(sentence, count)

        self.current_node = self.root
        self.current_input = []

    def _add_sentence(self, sentence, count):
        node = self.root
        for char in sentence:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.count = count

    def input(self, c: str) -> List[str]:
        """Return top 3 sentences starting with current input."""
        if c == '#':
            # Save current sentence
            sentence = ''.join(self.current_input)
            self._add_sentence(sentence, 1)

            # Reset
            self.current_node = self.root
            self.current_input = []
            return []

        # Add character to current input
        self.current_input.append(c)

        # If no such prefix exists
        if c not in self.current_node.children:
            self.current_node = None
            return []

        self.current_node = self.current_node.children[c]

        # Get all sentences with this prefix
        sentences = []
        self._collect_sentences(self.current_node,
                               ''.join(self.current_input),
                               sentences)

        # Sort by frequency (desc) then lexicographically (asc)
        sentences.sort(key=lambda x: (-x[1], x[0]))
        return [s[0] for s in sentences[:3]]

    def _collect_sentences(self, node, prefix, sentences):
        if node.is_end_of_word:
            sentences.append((prefix, node.count))

        for char, child in node.children.items():
            self._collect_sentences(child, prefix + char, sentences)
```

---

## Time & Space Complexity

### Time Complexity

| Operation | Time | Explanation |
|-----------|------|-------------|
| Insert | O(m) | m is length of word |
| Search | O(m) | Traverse m characters |
| Starts With | O(m) | Traverse m characters |
| Delete | O(m) | Traverse + potential deletions |
| Get all words | O(n) | n is total characters in results |

**Key insight**: Time is independent of number of words stored!
- Hash table: O(m) but with hash collision potential
- Trie: O(m) guaranteed

### Space Complexity

**Worst case**: O(ALPHABET_SIZE × N × M)
- N = number of words
- M = average length
- ALPHABET_SIZE = 26 for lowercase English

**Best case** (many shared prefixes): Much better than worst case

**Comparison**:
```
Hash table: O(N × M) - stores each word separately
Trie: O(N × M) to O(ALPHABET_SIZE × N × M) - depends on prefix sharing

Example:
Words: ["app", "apple", "application", "apply"]
Hash table: 4 separate strings
Trie: Shares "app" prefix → more memory efficient for prefix operations
```

---

## LeetCode Problems by Pattern

### Core Trie Implementation
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 208 | Implement Trie | Medium | **Must know** - basic operations |
| 211 | Design Add and Search Words | Medium | Wildcards with backtracking |
| 1804 | Implement Trie II | Medium | Prefix count, word count |

### Word Search & Grid Problems
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 212 | Word Search II | Hard | **Classic** - Trie + DFS on grid |
| 79 | Word Search | Medium | Single word (DFS, no trie needed) |
| 425 | Word Squares | Hard | Advanced backtracking + trie |

### Prefix Matching
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 14 | Longest Common Prefix | Easy | Trie or simple comparison |
| 720 | Longest Word in Dictionary | Medium | Build word by adding letters |
| 1032 | Stream of Characters | Hard | Suffix matching with reverse trie |

### Autocomplete & Search
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 642 | Design Search Autocomplete System | Hard | Top K with frequencies |
| 1268 | Search Suggestions System | Medium | Sorted autocomplete |

### Special Trie Variants
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 677 | Map Sum Pairs | Medium | Trie with prefix sum |
| 648 | Replace Words | Medium | Dictionary with shortest root |
| 421 | Maximum XOR of Two Numbers | Medium | Binary trie for XOR |
| 1707 | Maximum XOR With Element | Hard | Binary trie + sorting |

### Advanced / Multiple Patterns
| # | Problem | Difficulty | Note |
|---|---------|------------|------|
| 745 | Prefix and Suffix Search | Hard | Combined prefix/suffix trie |
| 1858 | Longest Word With All Prefixes | Medium | Check all prefixes exist |
| 820 | Short Encoding of Words | Medium | Suffix trie optimization |

---

## Common Mistakes

1. **Forgetting to mark end of word**:
```python
# ❌ Wrong: just traverse without marking
def insert(self, word):
    node = self.root
    for char in word:
        if char not in node.children:
            node.children[char] = TrieNode()
        node = node.children[char]
    # Forgot: node.is_end_of_word = True

# ✓ Correct: mark end
def insert(self, word):
    node = self.root
    for char in word:
        if char not in node.children:
            node.children[char] = TrieNode()
        node = node.children[char]
    node.is_end_of_word = True  # Essential!
```

2. **Not distinguishing search vs starts_with**:
```python
# ❌ Wrong: search doesn't check is_end_of_word
def search(self, word):
    node = self.root
    for char in word:
        if char not in node.children:
            return False
        node = node.children[char]
    return True  # Wrong! Should check node.is_end_of_word

# ✓ Correct
def search(self, word):
    node = self.root
    for char in word:
        if char not in node.children:
            return False
        node = node.children[char]
    return node.is_end_of_word  # Only return true if complete word
```

3. **Memory leak in deletion**:
```python
# ❌ Wrong: doesn't clean up unused nodes
def delete(self, word):
    node = self.root
    for char in word:
        node = node.children[char]
    node.is_end_of_word = False  # Only unmarks, doesn't free memory

# ✓ Correct: recursively delete unused nodes
def delete(self, word):
    self._delete_helper(self.root, word, 0)
```

4. **Not handling empty string**:
```python
# ❌ Wrong: crashes on empty input
def search(self, word):
    node = self.root
    for char in word:  # Empty string skips this loop
        ...
    return node.is_end_of_word  # May not be properly initialized

# ✓ Correct: handle empty explicitly
def search(self, word):
    if not word:
        return self.root.is_end_of_word
    ...
```

---

## Interview Tips

**When interviewer mentions**:
- "Prefix matching" → Think trie
- "Autocomplete" → Think trie
- "Dictionary with many lookups" → Think trie
- "Word search in grid" → Think trie + DFS

**How to discuss trie in interview**:
1. Start with basic structure: "Each node has a map of children and an end-of-word flag"
2. Explain time complexity: "O(m) per operation, independent of dictionary size"
3. Mention space tradeoff: "Uses more memory but enables fast prefix operations"
4. Compare to alternatives: "Better than hash table for prefix queries"

**Optimization strategies**:
- **Compressed trie**: Merge chains of single-child nodes
- **Ternary search trie**: Three-way branching (less, equal, greater)
- **Lazy deletion**: Mark as deleted instead of removing nodes
- **Store frequency**: For autocomplete ranking
- **Store parent pointers**: For efficient deletion

**Red flags to avoid**:
- Using trie when hash table would suffice (no prefix operations)
- Not considering memory constraints
- Forgetting to handle edge cases (empty string, single character)

**Common follow-ups**:
- "How would you implement deletion?" → Recursive with cleanup
- "Can you optimize space?" → Compressed trie or ternary search tree
- "How to handle case-insensitivity?" → Normalize to lowercase
- "What about Unicode characters?" → Use dictionary children instead of array
- "How to rank autocomplete suggestions?" → Store frequency at nodes

---

## Why Trie is Better Than Hash Table

**Scenarios where Trie wins**:

1. **Prefix operations**:
```python
# Hash table: Check all words (O(N))
def words_with_prefix_hash(words, prefix):
    return [w for w in words if w.startswith(prefix)]

# Trie: Direct traversal (O(P + R))
# P = prefix length, R = result size
def words_with_prefix_trie(trie, prefix):
    return trie.get_words_with_prefix(prefix)
```

2. **Partial matching**:
- Trie: Natural with wildcards
- Hash: Must check every key

3. **Longest common prefix**:
- Trie: Single traversal
- Hash: Must compare all pairs

**When Hash Table wins**:
- Exact word lookup only (no prefix operations)
- Memory constrained
- Small dataset
- Random access patterns

---

## Related Techniques

**Trie variants**:
- **Suffix Tree**: All suffixes of a string (pattern matching)
- **Radix Tree**: Compressed trie (merge single-child chains)
- **Ternary Search Tree**: Space-efficient trie variant
- **AC Automaton**: Multiple pattern matching

**Related data structures**:
- **Hash Table**: Faster exact match, no prefix support
- **Binary Search Tree**: Ordered traversal, slower prefix operations
- **Bloom Filter**: Probabilistic membership (space efficient)

---

*Pro tip*: When problem mentions "dictionary", "prefix", "autocomplete", or "word game", always consider if trie would be beneficial!
