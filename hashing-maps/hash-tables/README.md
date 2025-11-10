# Hash Tables (Hash Maps)

**Difficulty**: Easy to Medium
**Interview Frequency**: ⭐⭐⭐⭐⭐ Very High (Most Common Data Structure!)

## What is a Hash Table?

A hash table (also called hash map or dictionary) is a data structure that maps **keys to values** using a **hash function** to compute an index into an array of buckets or slots, from which the desired value can be found.

**Key characteristics**:
- **Fast lookups**: O(1) average time for search/insert/delete
- **Key-value pairs**: Store associations between keys and values
- **Unordered**: Elements have no guaranteed order (unlike arrays)
- **Dynamic sizing**: Can grow/shrink as needed
- **Hash collisions**: Multiple keys may hash to same index

## Why Hash Tables Are So Important

Hash tables are **THE MOST COMMONLY USED** data structure in coding interviews because:
1. **Reduce time complexity**: Often turn O(n²) brute force into O(n)
2. **Natural for many problems**: Counting, grouping, caching, lookups
3. **Simple to use**: Python `dict`, JavaScript `Map/Object`, Java `HashMap`
4. **Versatile**: Can use any hashable type as key

**Famous example**: Two Sum (LC 1)
```
Brute force: O(n²) - check all pairs
Hash table: O(n) - one pass with lookup
```

## When to Use Hash Tables

✅ **Use Hash Tables when**:
- Need fast lookups by key (O(1) average)
- Counting frequency of elements
- Grouping elements by property
- Checking if element exists in collection
- Finding pairs/triplets with specific sum/difference
- Detecting duplicates
- Caching/memoization

❌ **Don't use Hash Tables when**:
- Need elements in sorted order (use TreeMap/sorted array)
- Need range queries (use segment tree/BIT)
- Memory is very limited (hash tables have overhead)
- Keys are not hashable (use other data structures)

## Hash Table Basics

### Core Operations

```python
# Python dict (hash table)
hash_map = {}

# Insert/Update - O(1) average
hash_map[key] = value

# Lookup - O(1) average
if key in hash_map:  # Check existence
    value = hash_map[key]  # Get value

# Delete - O(1) average
del hash_map[key]

# Get with default
value = hash_map.get(key, default_value)
```

### Common Patterns

**Pattern 1: Frequency Counter**
```python
from collections import Counter

# Count occurrences
freq = {}
for num in nums:
    freq[num] = freq.get(num, 0) + 1

# Or use Counter
freq = Counter(nums)
```

**Pattern 2: Complement Lookup (Two Sum)**
```python
# Find pairs that sum to target
seen = {}
for i, num in enumerate(nums):
    complement = target - num
    if complement in seen:
        return [seen[complement], i]
    seen[num] = i
```

**Pattern 3: Grouping/Categorization**
```python
# Group by property
groups = {}
for item in items:
    key = get_key(item)  # e.g., first letter, length, etc.
    if key not in groups:
        groups[key] = []
    groups[key].append(item)

# Or use defaultdict
from collections import defaultdict
groups = defaultdict(list)
for item in items:
    groups[get_key(item)].append(item)
```

## Common Hash Table Patterns

### Pattern 1: Counting and Frequency

**Use case**: Count occurrences, find mode, detect duplicates

**Template**:
```python
def count_elements(arr):
    """
    Count frequency of each element.

    Time: O(n)
    Space: O(n) for hash table
    """
    freq = {}
    for elem in arr:
        freq[elem] = freq.get(elem, 0) + 1
    return freq
```

**Example problems**:
- LC 1: Two Sum
- LC 347: Top K Frequent Elements
- LC 217: Contains Duplicate
- LC 242: Valid Anagram

### Pattern 2: Complement/Pair Finding

**Use case**: Find elements that satisfy a condition when paired

**Template**:
```python
def find_pair(arr, target):
    """
    Find two elements that sum to target.

    Time: O(n)
    Space: O(n)

    Key insight: For each element, check if complement exists
    """
    seen = {}
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None
```

**Example problems**:
- LC 1: Two Sum
- LC 167: Two Sum II
- LC 15: 3Sum (with two pointers)
- LC 454: 4Sum II

### Pattern 3: Grouping/Anagrams

**Use case**: Group elements by shared property

**Template**:
```python
from collections import defaultdict

def group_anagrams(words):
    """
    Group words that are anagrams.

    Time: O(n * k log k) where k is max word length
    Space: O(n * k)

    Key insight: Use sorted string as key
    """
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))  # Canonical form
        groups[key].append(word)
    return list(groups.values())
```

**Example problems**:
- LC 49: Group Anagrams
- LC 387: First Unique Character
- LC 205: Isomorphic Strings

### Pattern 4: Sliding Window + Hash Table

**Use case**: Track elements in current window

**Template**:
```python
def longest_substring_k_distinct(s, k):
    """
    Longest substring with at most k distinct characters.

    Time: O(n)
    Space: O(k)

    Key insight: Hash table tracks char counts in window
    """
    from collections import defaultdict

    char_count = defaultdict(int)
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Expand window
        char_count[s[right]] += 1

        # Contract window if too many distinct chars
        while len(char_count) > k:
            char_count[s[left]] -= 1
            if char_count[s[left]] == 0:
                del char_count[s[left]]
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length
```

**Example problems**:
- LC 3: Longest Substring Without Repeating Characters
- LC 76: Minimum Window Substring
- LC 438: Find All Anagrams in String
- LC 567: Permutation in String

### Pattern 5: Index/Position Tracking

**Use case**: Remember where we saw each element

**Template**:
```python
def contains_nearby_duplicate(nums, k):
    """
    Check if there are two same elements within k distance.

    Time: O(n)
    Space: O(min(n, k))

    Key insight: Store last seen index for each element
    """
    last_seen = {}
    for i, num in nums:
        if num in last_seen and i - last_seen[num] <= k:
            return True
        last_seen[num] = i
    return False
```

**Example problems**:
- LC 219: Contains Duplicate II
- LC 128: Longest Consecutive Sequence
- LC 146: LRU Cache

---

## Python Hash Table Tools

### 1. dict (Standard Hash Map)
```python
# Basic operations
hash_map = {}
hash_map[key] = value
value = hash_map.get(key, default)
if key in hash_map: ...
del hash_map[key]

# Iteration
for key in hash_map: ...
for key, value in hash_map.items(): ...
for value in hash_map.values(): ...
```

### 2. defaultdict (Auto-initialization)
```python
from collections import defaultdict

# Auto-create values
freq = defaultdict(int)  # Default to 0
groups = defaultdict(list)  # Default to []
graph = defaultdict(set)  # Default to set()

freq[key] += 1  # No need to check if key exists!
groups[key].append(value)
```

### 3. Counter (Frequency Counting)
```python
from collections import Counter

# Count occurrences
freq = Counter([1, 1, 2, 3, 3, 3])  # {1: 2, 2: 1, 3: 3}

# Common operations
freq.most_common(2)  # [(3, 3), (1, 2)] - top 2 frequent
freq1 + freq2  # Combine counters
freq1 - freq2  # Subtract (keep positive)
```

### 4. OrderedDict (Preserve Insertion Order)
```python
from collections import OrderedDict

# Maintains insertion order (Python 3.7+ dict does this too)
ordered = OrderedDict()
ordered['a'] = 1
ordered['b'] = 2
# Iteration will be in insertion order
```

---

## Time & Space Complexity

### Hash Table Operations

| Operation | Average | Worst Case | Notes |
|-----------|---------|------------|-------|
| Insert | O(1) | O(n) | Worst case when all keys collide |
| Delete | O(1) | O(n) | Same as insert |
| Search/Lookup | O(1) | O(n) | Most important operation |
| Iterate all | O(n) | O(n) | Must visit all elements |

**Why O(1) average?**
- Good hash function distributes keys evenly
- Load factor kept below threshold (resize when needed)
- Collisions handled efficiently (chaining or open addressing)

**When is worst case O(n)?**
- All keys hash to same bucket (poor hash function)
- Extremely rare with good hash functions
- Python's dict uses optimized hash functions

### Space Complexity

**General rule**: Hash table uses O(n) space for n key-value pairs

**Additional overhead**:
- Buckets: Usually 1.5-2x the number of elements (for load factor)
- Hash values: May be cached
- Collision handling: Extra space for chaining

**Example**:
```python
nums = [1, 2, 3, 4, 5]  # Input: O(n) space
freq = Counter(nums)     # Hash table: O(n) space
# Total: O(n) but with 2-3x overhead
```

---

## Common Mistakes

### 1. Not Checking Key Existence
```python
# ❌ Wrong: KeyError if key doesn't exist
value = hash_map[key]

# ✓ Correct: Check first
if key in hash_map:
    value = hash_map[key]

# ✓ Or use get() with default
value = hash_map.get(key, default_value)
```

### 2. Modifying Dict During Iteration
```python
# ❌ Wrong: RuntimeError
for key in hash_map:
    if condition:
        del hash_map[key]  # Modifying during iteration!

# ✓ Correct: Iterate over copy
for key in list(hash_map.keys()):
    if condition:
        del hash_map[key]
```

### 3. Using Unhashable Keys
```python
# ❌ Wrong: TypeError - list is not hashable
hash_map[list([1, 2])] = value

# ✓ Correct: Use tuple (immutable)
hash_map[tuple([1, 2])] = value

# ✓ Or convert to string
hash_map[str([1, 2])] = value
```

### 4. Forgetting to Initialize
```python
# ❌ Wrong: KeyError on first access
freq = {}
freq[key] += 1  # Error if key not in freq

# ✓ Correct: Check and initialize
freq[key] = freq.get(key, 0) + 1

# ✓ Or use defaultdict
from collections import defaultdict
freq = defaultdict(int)
freq[key] += 1  # Works even if key is new
```

### 5. Not Handling Collisions
```python
# ❌ Wrong: Assumes no collisions
# For custom hash tables
def insert(key, value):
    index = hash(key) % size
    table[index] = value  # Overwrites if collision!

# ✓ Correct: Use chaining or open addressing
def insert(key, value):
    index = hash(key) % size
    if table[index] is None:
        table[index] = []
    table[index].append((key, value))
```

---

## LeetCode Problems by Pattern

### Easy - Fundamentals
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 1 | Two Sum | Complement lookup | **Most famous problem!** |
| 217 | Contains Duplicate | Existence check | Use set for simpler |
| 242 | Valid Anagram | Frequency count | Compare counters |
| 383 | Ransom Note | Frequency count | Check if possible |
| 387 | First Unique Character | Frequency + order | Two passes |

### Medium - Core Patterns
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 49 | Group Anagrams | Grouping | Sort as key |
| 128 | Longest Consecutive Sequence | Value tracking | O(n) solution |
| 347 | Top K Frequent Elements | Frequency + heap | Or bucket sort |
| 560 | Subarray Sum Equals K | Prefix sum + hash | Classic pattern |
| 3 | Longest Substring Without Repeating | Sliding window + hash | Very common |

### Medium - Advanced
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 15 | 3Sum | Hash + two pointers | Hybrid approach |
| 454 | 4Sum II | Complement with pairs | Two hash tables |
| 149 | Max Points on Line | Slope as key | Handle edge cases |
| 525 | Contiguous Array | Balance + hash | Prefix sum variant |

### Hard - Complex
| # | Problem | Pattern | Note |
|---|---------|---------|------|
| 76 | Minimum Window Substring | Sliding window + count | Template pattern |
| 146 | LRU Cache | Hash + doubly linked list | Design problem |
| 895 | Maximum Frequency Stack | Frequency + stacks | Creative structure |

---

## Hash Functions (Advanced)

### What Makes a Good Hash Function?

1. **Deterministic**: Same input → same hash
2. **Uniform distribution**: Spreads keys evenly
3. **Fast to compute**: O(1) time
4. **Minimizes collisions**: Different inputs → different hashes

### Python's Hash Function

```python
# Built-in hash()
hash(42)           # Integer: returns itself
hash("hello")      # String: uses string hash
hash((1, 2, 3))    # Tuple: combines hashes of elements
hash([1, 2, 3])    # Error: list not hashable (mutable)
```

**What's hashable in Python?**
- ✅ Immutable types: int, float, str, tuple, frozenset
- ❌ Mutable types: list, dict, set

### Custom Hash for Interview

```python
def custom_hash(key, table_size):
    """
    Simple hash function for interview coding.

    For strings: sum of ASCII values mod table_size
    """
    if isinstance(key, int):
        return key % table_size
    elif isinstance(key, str):
        return sum(ord(c) for c in key) % table_size
    else:
        return hash(key) % table_size
```

---

## Collision Handling

### Method 1: Chaining (Most Common)

```python
class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # List of lists

    def insert(self, key, value):
        index = hash(key) % self.size
        # Search for existing key
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)  # Update
                return
        # Add new key-value pair
        self.table[index].append((key, value))

    def get(self, key):
        index = hash(key) % self.size
        for k, v in self.table[index]:
            if k == key:
                return v
        return None
```

### Method 2: Open Addressing (Linear Probing)

```python
class HashTableOpen:
    def __init__(self, size=10):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size

    def insert(self, key, value):
        index = hash(key) % self.size
        # Linear probing: find next empty slot
        while self.keys[index] is not None:
            if self.keys[index] == key:
                self.values[index] = value  # Update
                return
            index = (index + 1) % self.size  # Next slot
        # Insert at empty slot
        self.keys[index] = key
        self.values[index] = value
```

---

## Interview Tips

**When interviewer says "optimize this"**:
> "I can use a hash table to reduce time complexity from O(n²) to O(n) by storing elements for O(1) lookup."

**When to mention space-time tradeoff**:
> "The hash table solution uses O(n) extra space but improves time from O(n²) to O(n). This is often acceptable."

**Hash vs. Array vs. Set**:
- Hash table (dict): Key-value mapping, O(1) lookup by key
- Array (list): Indexed access, O(1) by index, O(n) by value
- Set: Existence check only, O(1) lookup, no values

**Pro tips**:
- Always consider hash table first for "find pair" problems
- Use Counter for frequency problems
- Use defaultdict to avoid initialization boilerplate
- Remember that dict iteration order is insertion order (Python 3.7+)
- For very large datasets, consider memory overhead

---

## Practice Progression

**Level 1: Basics (Start Here)**
1. LC 1: Two Sum → Master complement lookup
2. LC 217: Contains Duplicate → Understand set vs dict
3. LC 242: Valid Anagram → Frequency counting

**Level 2: Patterns**
4. LC 49: Group Anagrams → Grouping pattern
5. LC 347: Top K Frequent Elements → Frequency + sorting
6. LC 3: Longest Substring Without Repeating → Sliding window

**Level 3: Advanced**
7. LC 128: Longest Consecutive Sequence → O(n) with hash
8. LC 560: Subarray Sum Equals K → Prefix sum technique
9. LC 76: Minimum Window Substring → Complex window

**Level 4: Design**
10. LC 146: LRU Cache → Combine hash + linked list
11. LC 895: Maximum Frequency Stack → Creative structure

---

## Related Techniques

**Hash Table relates to**:
- **Sets**: Hash table without values (just keys for existence check)
- **Arrays**: Similar O(1) access but by index not key
- **Trees**: Can use tree map for ordered keys (O(log n) operations)
- **Sliding Window**: Often combined for substring problems
- **Two Pointers**: Sometimes hybrid approach (e.g., 3Sum)

**When hash table is NOT the answer**:
- Need sorted order → use TreeMap or sort array
- Need range queries → use segment tree or BIT
- Keys are not hashable → use other data structures
- Memory is critical constraint → consider space-efficient alternatives

---

## Summary: Hash Table Checklist

Before using a hash table in interview, ask:

1. ✓ Do I need fast lookups by key? (If yes → hash table)
2. ✓ Can the key be hashed? (Immutable types only)
3. ✓ Is O(n) space acceptable? (Hash table has overhead)
4. ✓ Do I need ordered keys? (If yes → TreeMap instead)
5. ✓ What's the best data structure?
   - Need values? → dict
   - Only existence? → set
   - Count frequency? → Counter
   - Auto-initialization? → defaultdict

**The golden rule**:
> If you're checking "if element in collection" repeatedly, you probably need a hash table!

---

*Remember*: Hash tables are your **best friend** in coding interviews. They turn many O(n²) problems into O(n) with just one line: `if complement in seen:`
