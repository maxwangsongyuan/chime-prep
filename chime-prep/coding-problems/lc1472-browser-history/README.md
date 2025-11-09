# Browser History (LC 1472)

**Difficulty**: Medium
**Topics**: Design, Stack, Doubly-Linked List
**Chime Frequency**: ⭐⭐⭐⭐⭐ Very High (Phone + Onsite)

## Problem

Design a browser history system that supports:
- `BrowserHistory(homepage)` - Initialize with homepage
- `visit(url)` - Visit url from current page (clears forward history)
- `back(steps)` - Go back `steps` in history, return current URL
- `forward(steps)` - Go forward `steps` in history, return current URL

**Constraints**:
- 1 ≤ homepage.length ≤ 20
- 1 ≤ url.length ≤ 20
- 1 ≤ steps ≤ 100
- At most 5000 calls to visit, back, forward

## Examples

```python
history = BrowserHistory("leetcode.com")
history.visit("google.com")      # Visit google.com
history.visit("facebook.com")    # Visit facebook.com
history.visit("youtube.com")     # Visit youtube.com
history.back(1)                  # Back to facebook.com, return "facebook.com"
history.back(1)                  # Back to google.com, return "google.com"
history.forward(1)               # Forward to facebook.com, return "facebook.com"
history.visit("linkedin.com")    # Visit linkedin.com (clears youtube.com)
history.forward(2)               # Can't go forward, return "linkedin.com"
history.back(2)                  # Back to google.com, return "google.com"
history.back(7)                  # Back to leetcode.com, return "leetcode.com"
```

## Approach 1: Two Stacks (Intuitive)

**Idea**: Use back_stack for history, forward_stack for forward pages

**Time**: O(1) visit/back/forward
**Space**: O(n) for n pages visited

**Pros**: Simple, familiar stack operations
**Cons**: Loses forward history on visit

## Approach 2: Doubly-Linked List (Full Navigation)

**Idea**: DLL with current pointer, maintains full navigation

**Time**: O(min(steps, n)) for back/forward
**Space**: O(n) for n pages visited

**Pros**: Preserves all history, intuitive pointer movement
**Cons**: More code than stacks

## Approach 3: Dynamic Array with Pointer (Simple)

**Idea**: Array with current index, truncate on visit

**Time**: O(1) visit/back/forward
**Space**: O(n) for n pages visited

**Pros**: Simplest code, O(1) random access
**Cons**: Array resizing overhead

## Comparison

| Approach | visit | back/forward | Space | Code Complexity |
|----------|-------|--------------|-------|-----------------|
| Two Stacks | O(1) | O(1) | O(n) | Low |
| DLL | O(1) | O(steps) | O(n) | Medium |
| Array | O(1) | O(1) | O(n) | Low |

## Interview Tips

**If asked "another way?"**:
> "I can use two stacks (simpler but loses forward on visit), DLL (preserves full navigation), or dynamic array (simplest but array overhead). For this problem, array is cleanest since we don't need to preserve cleared forward history."

**Complexity explanation**:
> "All operations are O(1) because we just move a pointer or pop/push from stack. Space is O(n) where n is the number of unique pages visited, as we store the entire browsing history."

## Chime Context

- **Very high frequency** in phone screens and onsite
- Often paired with follow-up: "How would you sync across devices?"
- System design extension: distributed browser history with eventual consistency
