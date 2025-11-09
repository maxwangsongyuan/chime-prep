"""
Credit Card Processor - Approach 1: Hash Map
Time: O(1) per command, Space: O(k)

Simple hash map to store accounts with Luhn validation.
"""

def luhn_check(card_number: str) -> bool:
    """
    Validate card number using Luhn algorithm.

    Time: O(n) where n = length of card number
    Space: O(1)
    """
    total = 0
    # Process from right to left
    for i in range(len(card_number) - 1, -1, -1):
        digit = int(card_number[i])

        # Double every second digit from right (even positions in reverse)
        if (len(card_number) - 1 - i) % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9

        total += digit

    return total % 10 == 0


def process_commands(commands: list[str]) -> dict:
    """
    Process credit card commands.

    Time: O(m) where m = number of commands
    Space: O(k) where k = number of valid accounts
    """
    accounts = {}  # {name: {"card": str, "limit": int, "balance": int}}

    for command in commands:
        parts = command.split()
        action = parts[0]

        if action == "Add":
            name = parts[1]
            card = parts[2]
            limit = int(parts[3].replace("$", ""))

            # Validate card and check for duplicates
            if name not in accounts and luhn_check(card):
                accounts[name] = {
                    "card": card,
                    "limit": limit,
                    "balance": 0
                }

        elif action == "Charge":
            name = parts[1]
            amount = int(parts[2].replace("$", ""))

            # Only charge if account exists and within limit
            if name in accounts:
                new_balance = accounts[name]["balance"] + amount
                if new_balance <= accounts[name]["limit"]:
                    accounts[name]["balance"] = new_balance

        elif action == "Credit":
            name = parts[1]
            amount = int(parts[2].replace("$", ""))

            # Only credit if account exists
            if name in accounts:
                accounts[name]["balance"] -= amount

    return accounts


def format_output(accounts: dict) -> str:
    """Format accounts for output (sorted by name)."""
    result = []
    for name in sorted(accounts.keys()):
        balance = accounts[name]["balance"]
        result.append(f"{name}: ${balance}")
    return "\n".join(result)


def process_commands_verbose(commands: list[str]) -> dict:
    """Process commands with detailed logging."""
    accounts = {}

    print("\nProcessing commands:")
    print("=" * 60)

    for i, command in enumerate(commands, 1):
        print(f"\n{i}. {command}")
        parts = command.split()
        action = parts[0]

        if action == "Add":
            name = parts[1]
            card = parts[2]
            limit = int(parts[3].replace("$", ""))

            # Check Luhn
            is_valid = luhn_check(card)
            print(f"   Card validation: {'✓ Valid' if is_valid else '✗ Invalid (Luhn failed)'}")

            if name in accounts:
                print(f"   ✗ Error: Account '{name}' already exists")
            elif not is_valid:
                print(f"   → Skipped (invalid card)")
            else:
                accounts[name] = {"card": card, "limit": limit, "balance": 0}
                print(f"   → Added: {name} (limit: ${limit}, balance: $0)")

        elif action == "Charge":
            name = parts[1]
            amount = int(parts[2].replace("$", ""))

            if name not in accounts:
                print(f"   ✗ Error: Account '{name}' not found")
            else:
                current = accounts[name]["balance"]
                new_balance = current + amount
                limit = accounts[name]["limit"]

                if new_balance <= limit:
                    accounts[name]["balance"] = new_balance
                    print(f"   → Charged ${amount}: ${current} → ${new_balance}")
                else:
                    print(f"   ✗ Declined: ${new_balance} exceeds limit ${limit}")

        elif action == "Credit":
            name = parts[1]
            amount = int(parts[2].replace("$", ""))

            if name not in accounts:
                print(f"   ✗ Error: Account '{name}' not found")
            else:
                current = accounts[name]["balance"]
                new_balance = current - amount
                accounts[name]["balance"] = new_balance
                print(f"   → Credited ${amount}: ${current} → ${new_balance}")

    return accounts


# Test cases
if __name__ == "__main__":
    print("Testing Hash Map Solution:")
    print("=" * 60)

    # Test 1: Luhn validation
    assert luhn_check("4111111111111111") == True  # Valid
    assert luhn_check("5454545454545454") == True  # Valid
    assert luhn_check("1234567890123456") == False  # Invalid
    print("✓ Test 1: Luhn validation")

    # Test 2: Basic operations
    commands = [
        "Add Tom 4111111111111111 $1000",
        "Add Lisa 5454545454545454 $3000",
        "Add Quincy 1234567890123456 $2000",
        "Charge Tom $500",
        "Charge Tom $800",
        "Charge Lisa $7",
        "Credit Lisa $100",
        "Credit Quincy $200"
    ]

    accounts = process_commands(commands)
    assert accounts["Tom"]["balance"] == 500
    assert accounts["Lisa"]["balance"] == -93
    assert "Quincy" not in accounts  # Invalid card
    print("✓ Test 2: Basic operations")

    # Test 3: Edge cases
    commands3 = [
        "Add Alice 4111111111111111 $1000",
        "Add Alice 5454545454545454 $2000",  # Duplicate name
        "Charge Bob $100",  # Non-existent account
        "Credit Bob $50"  # Non-existent account
    ]
    accounts3 = process_commands(commands3)
    assert len(accounts3) == 1  # Only one Alice
    assert accounts3["Alice"]["card"] == "4111111111111111"  # First card
    print("✓ Test 3: Edge cases")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    accounts_verbose = process_commands_verbose(commands)

    print("\n" + "=" * 60)
    print("Final Output (sorted by name):")
    print("=" * 60)
    print(format_output(accounts_verbose))

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  - luhn_check: O(n) where n = card length (~16)")
    print("  - Add: O(n) for Luhn + O(1) for hash insert")
    print("  - Charge/Credit: O(1) for hash lookup and update")
    print("  - Overall: O(m) for m commands")
    print("\nSpace Complexity: O(k)")
    print("  - k = number of valid accounts")
    print("  - Each account stores: card, limit, balance")
    print("\nKey Operations:")
    print("  - Hash map lookup/insert: O(1)")
    print("  - Luhn validation: O(1) (card length is constant)")
    print("  - Balance updates: O(1)")
    print("\nAdvantages:")
    print("  - Simple and efficient")
    print("  - Easy to code in interview")
    print("  - Clear separation of concerns")
