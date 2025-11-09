"""
Credit Card Processor - Approach 2: Class-Based OOD
Time: O(1) per command, Space: O(k)

Better encapsulation with separate Account class.
"""

def luhn_check(card_number: str) -> bool:
    """
    Validate card number using Luhn algorithm.

    Time: O(n) where n = length of card number
    Space: O(1)
    """
    total = 0
    for i in range(len(card_number) - 1, -1, -1):
        digit = int(card_number[i])

        if (len(card_number) - 1 - i) % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9

        total += digit

    return total % 10 == 0


class Account:
    """
    Credit card account with validation and transaction logic.
    """

    def __init__(self, name: str, card: str, limit: int):
        self.name = name
        self.card = card
        self.limit = limit
        self.balance = 0

    def charge(self, amount: int) -> bool:
        """
        Attempt to charge amount. Returns True if successful.
        """
        new_balance = self.balance + amount
        if new_balance <= self.limit:
            self.balance = new_balance
            return True
        return False

    def credit(self, amount: int) -> None:
        """Credit (reduce) balance by amount."""
        self.balance -= amount

    def __str__(self):
        return f"{self.name}: ${self.balance}"

    def __repr__(self):
        return f"Account(name={self.name}, card={self.card}, limit=${self.limit}, balance=${self.balance})"


class CreditCardProcessor:
    """
    Credit card processor with account management.

    Time: O(1) per command
    Space: O(k) where k = number of accounts
    """

    def __init__(self):
        self.accounts = {}  # {name: Account}

    def add(self, name: str, card: str, limit: int) -> bool:
        """
        Add new account. Returns True if successful.
        """
        # Check for duplicate and validate card
        if name in self.accounts:
            return False

        if not luhn_check(card):
            return False

        self.accounts[name] = Account(name, card, limit)
        return True

    def charge(self, name: str, amount: int) -> bool:
        """
        Charge account. Returns True if successful.
        """
        if name not in self.accounts:
            return False

        return self.accounts[name].charge(amount)

    def credit(self, name: str, amount: int) -> bool:
        """
        Credit account. Returns True if successful.
        """
        if name not in self.accounts:
            return False

        self.accounts[name].credit(amount)
        return True

    def process_commands(self, commands: list[str]) -> None:
        """Process list of commands."""
        for command in commands:
            parts = command.split()
            action = parts[0]

            if action == "Add":
                name = parts[1]
                card = parts[2]
                limit = int(parts[3].replace("$", ""))
                self.add(name, card, limit)

            elif action == "Charge":
                name = parts[1]
                amount = int(parts[2].replace("$", ""))
                self.charge(name, amount)

            elif action == "Credit":
                name = parts[1]
                amount = int(parts[2].replace("$", ""))
                self.credit(name, amount)

    def get_summary(self) -> str:
        """Get formatted summary sorted by name."""
        result = []
        for name in sorted(self.accounts.keys()):
            result.append(str(self.accounts[name]))
        return "\n".join(result)

    def get_accounts(self) -> dict:
        """Get all accounts (for testing)."""
        return self.accounts


class CreditCardProcessor_Verbose:
    """
    Verbose version with detailed logging.
    """

    def __init__(self):
        self.accounts = {}
        print("\nInitialized Credit Card Processor")
        print("=" * 60)

    def add(self, name: str, card: str, limit: int) -> bool:
        print(f"\n--- Add '{name}' ---")

        # Check duplicate
        if name in self.accounts:
            print(f"✗ Error: Account '{name}' already exists")
            return False

        # Validate card
        is_valid = luhn_check(card)
        print(f"Card validation: {'✓ Valid' if is_valid else '✗ Invalid (Luhn failed)'}")

        if not is_valid:
            print(f"→ Skipped (invalid card)")
            return False

        # Create account
        self.accounts[name] = Account(name, card, limit)
        print(f"→ Added: {name} (card: {card}, limit: ${limit}, balance: $0)")
        return True

    def charge(self, name: str, amount: int) -> bool:
        print(f"\n--- Charge '{name}' ${amount} ---")

        if name not in self.accounts:
            print(f"✗ Error: Account '{name}' not found")
            return False

        account = self.accounts[name]
        current = account.balance
        new_balance = current + amount

        if account.charge(amount):
            print(f"→ Charged ${amount}: ${current} → ${account.balance}")
            return True
        else:
            print(f"✗ Declined: ${new_balance} exceeds limit ${account.limit}")
            return False

    def credit(self, name: str, amount: int) -> bool:
        print(f"\n--- Credit '{name}' ${amount} ---")

        if name not in self.accounts:
            print(f"✗ Error: Account '{name}' not found")
            return False

        account = self.accounts[name]
        current = account.balance
        account.credit(amount)
        print(f"→ Credited ${amount}: ${current} → ${account.balance}")
        return True

    def process_commands(self, commands: list[str]) -> None:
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
                self.add(name, card, limit)

            elif action == "Charge":
                name = parts[1]
                amount = int(parts[2].replace("$", ""))
                self.charge(name, amount)

            elif action == "Credit":
                name = parts[1]
                amount = int(parts[2].replace("$", ""))
                self.credit(name, amount)

    def get_summary(self) -> str:
        result = []
        for name in sorted(self.accounts.keys()):
            result.append(str(self.accounts[name]))
        return "\n".join(result)


# Test cases
if __name__ == "__main__":
    print("Testing Class-Based OOD Solution:")
    print("=" * 60)

    # Test 1: Basic operations
    processor = CreditCardProcessor()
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

    processor.process_commands(commands)
    accounts = processor.get_accounts()

    assert accounts["Tom"].balance == 500
    assert accounts["Lisa"].balance == -93
    assert "Quincy" not in accounts
    print("✓ Test 1: Basic operations")

    # Test 2: Account class methods
    account = Account("Alice", "4111111111111111", 1000)
    assert account.charge(500) == True
    assert account.balance == 500
    assert account.charge(600) == False  # Would exceed limit
    assert account.balance == 500  # Unchanged
    account.credit(200)
    assert account.balance == 300
    print("✓ Test 2: Account class methods")

    # Test 3: Duplicate and invalid cards
    processor3 = CreditCardProcessor()
    assert processor3.add("Bob", "4111111111111111", 1000) == True
    assert processor3.add("Bob", "5454545454545454", 2000) == False  # Duplicate
    assert processor3.add("Eve", "1234567890123456", 1000) == False  # Invalid card
    assert len(processor3.get_accounts()) == 1
    print("✓ Test 3: Duplicate and invalid cards")

    # Detailed walkthrough
    print("\n" + "=" * 60)
    print("DETAILED WALKTHROUGH")
    print("=" * 60)
    processor_verbose = CreditCardProcessor_Verbose()
    processor_verbose.process_commands(commands)

    print("\n" + "=" * 60)
    print("Final Output (sorted by name):")
    print("=" * 60)
    print(processor_verbose.get_summary())

    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("=" * 60)
    print("Time Complexity:")
    print("  - add: O(n) for Luhn + O(1) for hash insert")
    print("  - charge: O(1) for hash lookup + balance check")
    print("  - credit: O(1) for hash lookup + update")
    print("  - Overall: O(m) for m commands")
    print("\nSpace Complexity: O(k)")
    print("  - k = number of accounts")
    print("  - Each account stores: name, card, limit, balance")
    print("\nOOD Advantages:")
    print("  - Clear separation: Account handles its own logic")
    print("  - Easy to extend: add new account types, methods")
    print("  - Better encapsulation: balance validation in Account")
    print("  - Testable: can test Account class independently")
    print("\nWhen to use:")
    print("  - System design questions")
    print("  - When asked about extensibility")
    print("  - Follow-up: 'How would you add features?'")
    print("\nComparison to Hash Map:")
    print("  - Same time/space complexity")
    print("  - More code but cleaner design")
    print("  - Hash map: simpler for interviews")
    print("  - Class-based: better for production code")
