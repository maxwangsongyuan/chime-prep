# Credit Card Processor (LC Discuss 1912135)

**Difficulty**: Medium
**Topics**: OOD, Hash Map, Validation, Simulation
**Chime Frequency**: ⭐⭐⭐⭐ High (Phone Screen)

## Problem

Implement a credit card processing system that handles commands:
- `Add <name> <card_number> <limit>` - Add new card
- `Charge <name> <amount>` - Charge amount to card
- `Credit <name> <amount>` - Credit amount to card

**Requirements**:
1. Validate card numbers using Luhn algorithm
2. Reject invalid cards
3. Track card balances
4. Enforce credit limits
5. Handle duplicate names (error)

## Examples

```
Input:
Add Tom 4111111111111111 $1000
Add Lisa 5454545454545454 $3000
Add Quincy 1234567890123456 $2000
Charge Tom $500
Charge Tom $800
Charge Lisa $7
Credit Lisa $100
Credit Quincy $200

Output:
Lisa: $-93
Quincy: $0
Tom: $500

Explanation:
- Tom's card is valid, added with $1000 limit
- Lisa's card is valid, added with $3000 limit
- Quincy's card is INVALID (fails Luhn), not added
- Tom charged $500 (balance $500), then $800 rejected (exceeds limit)
- Lisa charged $7 (balance $7), credited $100 (balance $-93)
- Quincy's credit ignored (card not added)
```

## Luhn Algorithm

Validate credit card numbers:
1. Double every second digit from right
2. If result > 9, subtract 9
3. Sum all digits
4. Valid if sum % 10 == 0

**Example**: 4111111111111111
```
Original:  4 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
Doubled:   4 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2
Sum: 4+2+1+2+1+2+1+2+1+2+1+2+1+2+1+2 = 30
30 % 10 = 0 ✓ Valid
```

## Approach 1: Hash Map + Luhn Validation

**Idea**: Use dict to store accounts, validate with Luhn

**Time**: O(1) per command (O(n) for Luhn where n = card length)
**Space**: O(k) where k = number of valid accounts

**Data Structure**:
```python
accounts = {
    "Tom": {"card": "4111111111111111", "limit": 1000, "balance": 0}
}
```

## Approach 2: Class-Based OOD

**Idea**: Separate Account class, cleaner encapsulation

**Time**: Same as Approach 1
**Space**: Same as Approach 1

**Pros**: Better OOD, easier to extend
**Cons**: More code for interview

## Comparison

| Approach | Code Lines | Extensibility | Interview Fit |
|----------|-----------|---------------|---------------|
| Hash Map | ~50 | Medium | High |
| Class-Based | ~80 | High | Medium |

## Interview Tips

**If asked "another way?"**:
> "I can use a simple hash map (faster to code) or create an Account class (better OOD). For an interview, hash map is cleaner unless you want me to showcase object-oriented design."

**Complexity explanation**:
> "Each command is O(1) since we do hash map lookup and simple arithmetic. Luhn validation is O(n) where n is card length (typically 16), so effectively constant. Space is O(k) for k valid accounts."

## Chime Context

- **High frequency** in phone screens
- Domain-relevant (banking/payments)
- Tests: validation logic, hash maps, edge cases
- Follow-up: "How would you handle refunds?" or "Add transaction history?"
