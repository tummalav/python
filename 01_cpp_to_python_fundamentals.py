"""
Python Fundamentals for C++ Developers
Capital Markets Trading Focus

This guide assumes 20+ years C++ experience and focuses on Python's unique features
and applications in non-latency trading systems.
"""

# ============================================================================
# 1. FUNDAMENTAL DIFFERENCES FROM C++
# ============================================================================

"""
Key Conceptual Differences:
- Python is interpreted (though compiled to bytecode)
- Dynamic typing vs C++ static typing
- Garbage collection vs manual memory management
- Duck typing vs explicit interfaces
- Everything is an object
- Indentation-based syntax vs braces
"""

# ============================================================================
# 2. BASIC SYNTAX COMPARISON
# ============================================================================

# C++: int price = 100;
price = 100  # Python: Dynamic typing

# C++: std::string symbol = "AAPL";
symbol = "AAPL"  # No explicit type declaration

# C++: const double PI = 3.14159;
PI = 3.14159  # Python naming convention for constants

# Multiple assignment (not available in C++)
bid, ask, volume = 100.50, 100.55, 1000

# ============================================================================
# 3. VARIABLE TYPES AND MUTABILITY
# ============================================================================

# Immutable types (like C++ const objects)
price = 100         # int
symbol = "AAPL"     # str
is_active = True    # bool
rate = 3.14         # float

# Mutable types
prices = [100, 101, 102]        # list (like std::vector)
position = {"AAPL": 1000}       # dict (like std::map)
instruments = {"AAPL", "MSFT"}  # set (like std::set)

# ============================================================================
# 4. NONE TYPE (SIMILAR TO nullptr BUT DIFFERENT)
# ============================================================================

# C++: std::unique_ptr<Order> order = nullptr;
order = None  # Python's null equivalent

# Checking for None (similar to nullptr check)
if order is None:
    print("No order exists")

# ============================================================================
# 5. COLLECTIONS - COMPARISON WITH C++ STL
# ============================================================================

# Lists (similar to std::vector)
prices = [100.0, 101.5, 99.8]
prices.append(102.0)      # like vector.push_back()
last_price = prices[-1]   # Python supports negative indexing
prices.insert(0, 98.5)    # insert at beginning

# Dictionaries (similar to std::map/std::unordered_map)
portfolio = {
    "AAPL": 1000,
    "MSFT": 500,
    "GOOGL": 250
}

# Access with default (C++ doesn't have this built-in)
position = portfolio.get("TSLA", 0)  # Returns 0 if key not found

# Sets (similar to std::set/std::unordered_set)
traded_symbols = {"AAPL", "MSFT", "GOOGL"}
traded_symbols.add("TSLA")

# ============================================================================
# 6. STRING OPERATIONS (MORE POWERFUL THAN C++ std::string)
# ============================================================================

symbol = "AAPL"
exchange = "NASDAQ"

# String formatting (much more convenient than C++)
message = f"Trading {symbol} on {exchange}"  # f-strings (Python 3.6+)
message = "Trading {} on {}".format(symbol, exchange)  # format method
message = "Trading %s on %s" % (symbol, exchange)     # old style

# String methods
if symbol.startswith("A"):
    print("Symbol starts with A")

# Multi-line strings (like C++ raw strings but easier)
fix_message = """
8=FIX.4.4|9=178|35=D|49=SENDER|56=TARGET|34=1|52=20241024-10:30:00|
11=ORDER123|21=1|55=AAPL|54=1|38=1000|40=2|44=150.00|59=0|10=123|
"""

# ============================================================================
# 7. CONTROL STRUCTURES
# ============================================================================

# if-elif-else (similar to if-else if-else)
if price > 100:
    action = "SELL"
elif price < 95:
    action = "BUY"
else:
    action = "HOLD"

# for loops (more powerful than C++ range-based for)
symbols = ["AAPL", "MSFT", "GOOGL"]

# Iterate over values
for symbol in symbols:
    print(f"Processing {symbol}")

# Iterate with index (like C++ for loop with counter)
for i, symbol in enumerate(symbols):
    print(f"Index {i}: {symbol}")

# Dictionary iteration
for symbol, quantity in portfolio.items():
    print(f"{symbol}: {quantity} shares")

# Range (similar to C++ for loop)
for i in range(10):  # 0 to 9
    print(f"Tick {i}")

# while loop (similar to C++)
while price < target_price:
    price += 0.01

# ============================================================================
# 8. LIST COMPREHENSIONS (NO C++ EQUIVALENT)
# ============================================================================

# Create list of squared prices
prices = [100, 101, 102, 103]
squared_prices = [p * p for p in prices]

# Filter and transform (like std::transform + std::copy_if combined)
high_prices = [p for p in prices if p > 101]

# Dictionary comprehension
price_dict = {f"STOCK_{i}": price for i, price in enumerate(prices)}

# ============================================================================
# 9. FUNCTIONS - DIFFERENCES FROM C++
# ============================================================================

def calculate_pnl(entry_price, exit_price, quantity):
    """
    Calculate P&L for a trade
    No need to declare return type or parameter types
    """
    return (exit_price - entry_price) * quantity

# Default parameters (C++11 feature, but more flexible in Python)
def place_order(symbol, quantity, price=None, order_type="MARKET"):
    if price is None and order_type == "LIMIT":
        raise ValueError("Limit orders require a price")

    return {
        "symbol": symbol,
        "quantity": quantity,
        "price": price,
        "type": order_type
    }

# Variable arguments (*args, **kwargs) - more flexible than C++ variadic templates
def log_trade(*args, **kwargs):
    print("Trade details:", args)
    print("Additional info:", kwargs)

# Usage
log_trade("AAPL", 1000, 150.0, timestamp="2024-10-24", trader="John")

# ============================================================================
# 10. LAMBDA FUNCTIONS (SIMILAR TO C++ LAMBDAS BUT SIMPLER)
# ============================================================================

# Simple lambda
calculate_commission = lambda quantity, rate: quantity * rate

# Using with built-in functions (like std::transform, std::sort)
prices = [100.5, 99.8, 101.2, 98.9]
sorted_prices = sorted(prices, key=lambda x: x, reverse=True)

# Filter using lambda (like std::copy_if)
high_prices = list(filter(lambda x: x > 100, prices))

# ============================================================================
# 11. ERROR HANDLING (EXCEPTIONS)
# ============================================================================

def execute_trade(symbol, quantity):
    try:
        # Simulate trade execution
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if symbol not in ["AAPL", "MSFT", "GOOGL"]:
            raise KeyError(f"Unknown symbol: {symbol}")

        # Execute trade logic here
        return {"status": "FILLED", "symbol": symbol, "quantity": quantity}

    except ValueError as ve:
        print(f"Invalid input: {ve}")
        return {"status": "REJECTED", "reason": str(ve)}

    except KeyError as ke:
        print(f"Symbol error: {ke}")
        return {"status": "REJECTED", "reason": str(ke)}

    except Exception as e:
        print(f"Unexpected error: {e}")
        return {"status": "ERROR", "reason": str(e)}

    finally:
        # Always executed (like RAII cleanup in C++)
        print("Trade processing completed")

# ============================================================================
# 12. CLASSES - COMPARISON WITH C++
# ============================================================================

class TradingAccount:
    """
    Trading account class - demonstrates Python OOP concepts
    """

    # Class variable (like static member in C++)
    total_accounts = 0

    def __init__(self, account_id, initial_balance=10000.0):
        """
        Constructor (like C++ constructor but called __init__)
        self is like 'this' pointer in C++
        """
        self.account_id = account_id
        self.balance = initial_balance
        self.positions = {}

        # Increment class variable
        TradingAccount.total_accounts += 1

    def __str__(self):
        """
        String representation (like operator<< overload for std::ostream)
        """
        return f"Account {self.account_id}: Balance ${self.balance:.2f}"

    def __repr__(self):
        """
        Developer representation (for debugging)
        """
        return f"TradingAccount('{self.account_id}', {self.balance})"

    def buy(self, symbol, quantity, price):
        """
        Buy shares - demonstrates method definition
        """
        cost = quantity * price

        if cost > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= cost
        self.positions[symbol] = self.positions.get(symbol, 0) + quantity

        return {
            "action": "BUY",
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "cost": cost
        }

    def sell(self, symbol, quantity, price):
        """
        Sell shares
        """
        current_position = self.positions.get(symbol, 0)

        if quantity > current_position:
            raise ValueError(f"Insufficient position in {symbol}")

        proceeds = quantity * price
        self.balance += proceeds
        self.positions[symbol] -= quantity

        if self.positions[symbol] == 0:
            del self.positions[symbol]

        return {
            "action": "SELL",
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "proceeds": proceeds
        }

    @property
    def net_worth(self):
        """
        Property decorator - like getter in C++ but cleaner syntax
        """
        # In real application, you'd get current prices
        return self.balance  # Simplified

    @classmethod
    def get_total_accounts(cls):
        """
        Class method (like static method in C++ but with class access)
        """
        return cls.total_accounts

    @staticmethod
    def calculate_commission(quantity, rate=0.005):
        """
        Static method (like C++ static member function)
        """
        return quantity * rate

# ============================================================================
# 13. INHERITANCE (SIMILAR TO C++ BUT SIMPLER)
# ============================================================================

class PremiumAccount(TradingAccount):
    """
    Inheritance example - similar to C++ inheritance
    """

    def __init__(self, account_id, initial_balance=50000.0):
        super().__init__(account_id, initial_balance)  # Call parent constructor
        self.commission_rate = 0.002  # Lower commission for premium accounts

    def calculate_commission(self, quantity):
        """
        Override parent method (virtual function in C++)
        """
        return quantity * self.commission_rate

    def margin_buy(self, symbol, quantity, price, leverage=2.0):
        """
        Additional method for premium accounts
        """
        effective_balance = self.balance * leverage
        cost = quantity * price

        if cost > effective_balance:
            raise ValueError("Insufficient margin capacity")

        # Simplified margin logic
        return self.buy(symbol, quantity, price)

# ============================================================================
# 14. USAGE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    # Create accounts
    account1 = TradingAccount("ACC001", 10000.0)
    premium_account = PremiumAccount("PREM001", 50000.0)

    print(account1)  # Calls __str__ method
    print(repr(account1))  # Calls __repr__ method

    # Execute trades
    try:
        buy_result = account1.buy("AAPL", 100, 150.0)
        print(f"Buy executed: {buy_result}")

        sell_result = account1.sell("AAPL", 50, 155.0)
        print(f"Sell executed: {sell_result}")

        print(f"Account balance: ${account1.balance:.2f}")
        print(f"Positions: {account1.positions}")

    except ValueError as e:
        print(f"Trade error: {e}")

    # Class methods and static methods
    print(f"Total accounts: {TradingAccount.get_total_accounts()}")
    commission = TradingAccount.calculate_commission(100)
    print(f"Commission: ${commission:.2f}")

"""
Key Takeaways for C++ Developers:

1. No manual memory management - Python handles garbage collection
2. Dynamic typing - variables can hold any type
3. Indentation matters - no braces needed
4. Everything is an object - even functions and classes
5. Duck typing - "If it walks like a duck and quacks like a duck, it's a duck"
6. REPL-friendly - interactive development
7. Rich standard library - "batteries included"
8. List comprehensions and generator expressions for concise code
9. Multiple inheritance supported (but use carefully)
10. Properties make getter/setter syntax clean

Next: See advanced Python features, libraries, and trading-specific applications.
"""
