"""
Advanced Python Features for C++ Developers
Capital Markets Trading Applications
"""

# ============================================================================
# 1. ADVANCED DATA STRUCTURES AND COLLECTIONS
# ============================================================================

from collections import defaultdict, Counter, deque, namedtuple, OrderedDict
from typing import Dict, List, Optional, Union, Any
import heapq
from datetime import datetime, timedelta
from decimal import Decimal
import uuid

# ============================================================================
# 2. DEFAULTDICT - AUTOMATIC VALUE INITIALIZATION
# ============================================================================

# C++: std::map with manual initialization checking
# Python: automatic initialization
position_by_exchange = defaultdict(dict)
position_by_exchange['NYSE']['AAPL'] = 1000
position_by_exchange['NASDAQ']['MSFT'] = 500
# No need to check if key exists first

# Trading example: Group trades by symbol
trades_by_symbol = defaultdict(list)
trades_by_symbol['AAPL'].append({'qty': 100, 'price': 150.0})
trades_by_symbol['MSFT'].append({'qty': 200, 'price': 300.0})

# ============================================================================
# 3. COUNTER - FREQUENCY COUNTING (NO DIRECT C++ EQUIVALENT)
# ============================================================================

# Count trade frequencies
trade_symbols = ['AAPL', 'MSFT', 'AAPL', 'GOOGL', 'AAPL', 'MSFT']
symbol_counts = Counter(trade_symbols)
print(f"Most traded: {symbol_counts.most_common(2)}")  # [('AAPL', 3), ('MSFT', 2)]

# ============================================================================
# 4. DEQUE - DOUBLE-ENDED QUEUE (LIKE std::deque)
# ============================================================================

# Order book implementation using deque
from collections import deque

class OrderBook:
    def __init__(self):
        self.bids = deque()  # Like std::deque
        self.asks = deque()

    def add_bid(self, price, quantity):
        # Add to left (highest priority)
        self.bids.appendleft((price, quantity))

    def add_ask(self, price, quantity):
        # Add to right (FIFO for same price)
        self.asks.append((price, quantity))

    def get_best_bid(self):
        return self.bids[0] if self.bids else None

    def get_best_ask(self):
        return self.asks[0] if self.asks else None

# ============================================================================
# 5. NAMEDTUPLE - LIGHTWEIGHT CLASSES (SIMILAR TO C++ STRUCT)
# ============================================================================

# Define trade structure (like C++ struct but with named access)
Trade = namedtuple('Trade', ['symbol', 'quantity', 'price', 'timestamp', 'side'])

# Create trades
trade1 = Trade('AAPL', 100, 150.50, datetime.now(), 'BUY')
trade2 = Trade('MSFT', 200, 300.25, datetime.now(), 'SELL')

# Access by name (like C++ struct members)
print(f"Symbol: {trade1.symbol}, Price: {trade1.price}")

# Immutable (like const struct in C++)
# trade1.price = 151.0  # This would raise an error

# ============================================================================
# 6. DATACLASSES (PYTHON 3.7+) - MORE POWERFUL THAN NAMEDTUPLE
# ============================================================================

from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Order:
    """
    Modern way to create data structures (Python 3.7+)
    Similar to C++ class with automatic constructor, comparison operators
    """
    order_id: str
    symbol: str
    quantity: int
    price: float
    side: str  # 'BUY' or 'SELL'
    order_type: str = 'MARKET'  # Default value
    timestamp: datetime = field(default_factory=datetime.now)
    filled_quantity: int = field(default=0, init=False)  # Not in constructor

    def __post_init__(self):
        """Called after __init__ - like constructor body in C++"""
        if self.quantity <= 0:
            raise ValueError("Quantity must be positive")

        if self.side not in ['BUY', 'SELL']:
            raise ValueError("Side must be BUY or SELL")

    @property
    def remaining_quantity(self) -> int:
        return self.quantity - self.filled_quantity

    def fill(self, fill_quantity: int) -> None:
        """Fill part of the order"""
        if fill_quantity > self.remaining_quantity:
            raise ValueError("Fill quantity exceeds remaining")
        self.filled_quantity += fill_quantity

# Usage
order = Order(
    order_id=str(uuid.uuid4()),
    symbol='AAPL',
    quantity=1000,
    price=150.0,
    side='BUY'
)

# ============================================================================
# 7. TYPE HINTS (PYTHON 3.5+) - SIMILAR TO C++ TEMPLATES/TYPES
# ============================================================================

from typing import Dict, List, Optional, Union, Tuple, Callable

# Function with type hints (like C++ function signatures)
def calculate_portfolio_value(
    positions: Dict[str, int],
    current_prices: Dict[str, float]
) -> float:
    """
    Calculate total portfolio value
    positions: symbol -> quantity mapping
    current_prices: symbol -> price mapping
    returns: total value
    """
    total_value = 0.0
    for symbol, quantity in positions.items():
        if symbol in current_prices:
            total_value += quantity * current_prices[symbol]
    return total_value

# Optional types (like std::optional in C++17)
def get_last_trade_price(symbol: str) -> Optional[float]:
    """Returns price if available, None otherwise"""
    prices = {'AAPL': 150.0, 'MSFT': 300.0}
    return prices.get(symbol)  # Returns None if not found

# Union types (like std::variant in C++17)
PriceType = Union[int, float, Decimal]

def format_price(price: PriceType) -> str:
    """Handle different price types"""
    if isinstance(price, Decimal):
        return f"${price:.4f}"
    else:
        return f"${price:.2f}"

# ============================================================================
# 8. GENERATORS AND ITERATORS (NO DIRECT C++ EQUIVALENT)
# ============================================================================

def generate_market_data(symbols: List[str]):
    """
    Generator function - yields values one at a time
    Memory efficient for large datasets
    """
    import random

    while True:
        for symbol in symbols:
            # Simulate price movement
            price = round(random.uniform(100, 200), 2)
            yield {
                'symbol': symbol,
                'price': price,
                'timestamp': datetime.now(),
                'volume': random.randint(100, 1000)
            }

# Usage - processes one item at a time (memory efficient)
market_feed = generate_market_data(['AAPL', 'MSFT', 'GOOGL'])

# Get next 10 prices
for i, price_data in enumerate(market_feed):
    if i >= 10:
        break
    print(f"{price_data['symbol']}: ${price_data['price']}")

# ============================================================================
# 9. CONTEXT MANAGERS (RAII EQUIVALENT)
# ============================================================================

class TradingSession:
    """
    Context manager - similar to RAII in C++
    Ensures proper resource cleanup
    """

    def __init__(self, session_id: str):
        self.session_id = session_id
        self.orders = []

    def __enter__(self):
        """Called when entering 'with' block"""
        print(f"Starting trading session {self.session_id}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Called when exiting 'with' block (like destructor)"""
        print(f"Ending trading session {self.session_id}")
        if exc_type:
            print(f"Session ended with exception: {exc_val}")
        return False  # Don't suppress exceptions

    def place_order(self, order: Order):
        self.orders.append(order)
        print(f"Order placed: {order.order_id}")

# Usage (automatic cleanup like RAII)
with TradingSession("SESSION_001") as session:
    order1 = Order("ORD1", "AAPL", 100, 150.0, "BUY")
    session.place_order(order1)

    order2 = Order("ORD2", "MSFT", 200, 300.0, "SELL")
    session.place_order(order2)
# Session automatically closed here

# ============================================================================
# 10. DECORATORS (NO DIRECT C++ EQUIVALENT)
# ============================================================================

import functools
import time
from typing import Any, Callable

# Timing decorator for performance measurement
def timing_decorator(func: Callable) -> Callable:
    """Decorator to measure function execution time"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"{func.__name__} took {end_time - start_time:.6f} seconds")
        return result
    return wrapper

# Logging decorator
def log_trades(func: Callable) -> Callable:
    """Decorator to log trade executions"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Executing trade function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Trade completed: {result}")
        return result
    return wrapper

# Usage of decorators
@timing_decorator
@log_trades
def execute_large_order(symbol: str, quantity: int, price: float) -> Dict[str, Any]:
    """Execute a large order with timing and logging"""
    # Simulate order execution
    time.sleep(0.1)  # Simulate processing time

    return {
        'symbol': symbol,
        'quantity': quantity,
        'price': price,
        'status': 'FILLED',
        'execution_time': datetime.now()
    }

# Call decorated function
result = execute_large_order('AAPL', 10000, 150.0)

# ============================================================================
# 11. PROPERTY DECORATORS (CLEANER THAN C++ GETTERS/SETTERS)
# ============================================================================

class Portfolio:
    """Portfolio class demonstrating properties"""

    def __init__(self):
        self._positions = {}  # Private attribute (convention)
        self._cash = 0.0

    @property
    def cash(self) -> float:
        """Getter for cash (like C++ const getter)"""
        return self._cash

    @cash.setter
    def cash(self, value: float) -> None:
        """Setter for cash with validation"""
        if value < 0:
            raise ValueError("Cash cannot be negative")
        self._cash = value

    @property
    def total_positions(self) -> int:
        """Computed property (no setter - read-only)"""
        return len(self._positions)

    def add_position(self, symbol: str, quantity: int) -> None:
        self._positions[symbol] = self._positions.get(symbol, 0) + quantity

# Usage (clean syntax like direct member access)
portfolio = Portfolio()
portfolio.cash = 100000.0  # Calls setter
print(f"Available cash: ${portfolio.cash}")  # Calls getter
print(f"Total positions: {portfolio.total_positions}")  # Computed property

# ============================================================================
# 12. MULTIPLE INHERITANCE AND MIXINS
# ============================================================================

class Auditable:
    """Mixin class for audit functionality"""

    def __init__(self):
        self.audit_log = []

    def log_action(self, action: str) -> None:
        self.audit_log.append({
            'action': action,
            'timestamp': datetime.now(),
            'user': 'system'  # In real app, get from context
        })

class Tradeable:
    """Mixin class for trading functionality"""

    def execute_trade(self, order: Order) -> Dict[str, Any]:
        return {
            'order_id': order.order_id,
            'status': 'EXECUTED',
            'timestamp': datetime.now()
        }

class SmartTradingAccount(TradingAccount, Auditable, Tradeable):
    """
    Multiple inheritance example
    Inherits from TradingAccount and includes audit and trading mixins
    """

    def __init__(self, account_id: str, initial_balance: float = 10000.0):
        # Initialize all parent classes
        TradingAccount.__init__(self, account_id, initial_balance)
        Auditable.__init__(self)
        # Tradeable has no __init__

        self.log_action(f"Account created: {account_id}")

    def buy(self, symbol: str, quantity: int, price: float) -> Dict[str, Any]:
        """Override parent buy method with auditing"""
        try:
            result = super().buy(symbol, quantity, price)
            self.log_action(f"BUY {quantity} {symbol} @ ${price}")
            return result
        except Exception as e:
            self.log_action(f"BUY FAILED: {str(e)}")
            raise

# ============================================================================
# 13. ADVANCED FUNCTION FEATURES
# ============================================================================

# *args and **kwargs (more flexible than C++ variadic templates)
def process_market_data(*symbols, **options):
    """
    Process market data for multiple symbols with options
    *symbols: variable number of symbol arguments
    **options: keyword arguments as dictionary
    """
    print(f"Processing symbols: {symbols}")
    print(f"Options: {options}")

    # Access options with defaults
    include_volume = options.get('include_volume', True)
    time_frame = options.get('time_frame', '1D')

    return {
        'symbols': symbols,
        'include_volume': include_volume,
        'time_frame': time_frame
    }

# Usage
result = process_market_data(
    'AAPL', 'MSFT', 'GOOGL',
    include_volume=True,
    time_frame='5M',
    format='JSON'
)

# Unpacking arguments
symbols = ['AAPL', 'MSFT']
options = {'include_volume': True, 'time_frame': '1H'}
result = process_market_data(*symbols, **options)

# ============================================================================
# 14. COMPREHENSIONS (ADVANCED)
# ============================================================================

# Nested comprehensions for complex data processing
trades_data = [
    {'symbol': 'AAPL', 'trades': [{'qty': 100, 'price': 150}, {'qty': 200, 'price': 151}]},
    {'symbol': 'MSFT', 'trades': [{'qty': 150, 'price': 300}, {'qty': 100, 'price': 301}]}
]

# Flatten and calculate total value
total_values = [
    trade['qty'] * trade['price']
    for symbol_data in trades_data
    for trade in symbol_data['trades']
]

# Dictionary comprehension with conditions
high_value_trades = {
    f"{symbol_data['symbol']}_{i}": trade['qty'] * trade['price']
    for symbol_data in trades_data
    for i, trade in enumerate(symbol_data['trades'])
    if trade['qty'] * trade['price'] > 15000
}

print(f"High value trades: {high_value_trades}")

# ============================================================================
# 15. EXAMPLE: COMPLETE TRADING SYSTEM
# ============================================================================

@dataclass
class MarketData:
    symbol: str
    bid: float
    ask: float
    volume: int
    timestamp: datetime = field(default_factory=datetime.now)

    @property
    def spread(self) -> float:
        return self.ask - self.bid

    @property
    def mid_price(self) -> float:
        return (self.bid + self.ask) / 2

class AdvancedTradingSystem:
    """Complete trading system example using advanced Python features"""

    def __init__(self):
        self.market_data: Dict[str, MarketData] = {}
        self.orders: Dict[str, Order] = {}
        self.positions: Dict[str, int] = defaultdict(int)
        self.pnl_history: List[Dict] = []

    def update_market_data(self, data: MarketData) -> None:
        """Update market data with automatic PnL calculation"""
        old_data = self.market_data.get(data.symbol)
        self.market_data[data.symbol] = data

        # Calculate PnL if position exists
        if data.symbol in self.positions and old_data:
            position = self.positions[data.symbol]
            if position != 0:
                price_change = data.mid_price - old_data.mid_price
                pnl_change = position * price_change

                self.pnl_history.append({
                    'symbol': data.symbol,
                    'position': position,
                    'price_change': price_change,
                    'pnl_change': pnl_change,
                    'timestamp': data.timestamp
                })

    @timing_decorator
    def calculate_portfolio_pnl(self) -> float:
        """Calculate total portfolio PnL"""
        total_pnl = sum(
            entry['pnl_change']
            for entry in self.pnl_history
            if entry['timestamp'] >= datetime.now() - timedelta(days=1)
        )
        return total_pnl

    def get_trading_opportunities(self, min_spread: float = 0.01) -> List[str]:
        """Find symbols with spreads above threshold"""
        return [
            symbol for symbol, data in self.market_data.items()
            if data.spread >= min_spread
        ]

# Usage example
if __name__ == "__main__":
    system = AdvancedTradingSystem()

    # Update market data
    aapl_data = MarketData('AAPL', 149.95, 150.05, 1000000)
    msft_data = MarketData('MSFT', 299.90, 300.10, 500000)

    system.update_market_data(aapl_data)
    system.update_market_data(msft_data)

    # Simulate position
    system.positions['AAPL'] = 1000

    # Update with new prices
    aapl_data_new = MarketData('AAPL', 150.95, 151.05, 1100000)
    system.update_market_data(aapl_data_new)

    # Calculate PnL
    total_pnl = system.calculate_portfolio_pnl()
    print(f"Portfolio PnL: ${total_pnl:.2f}")

    # Find opportunities
    opportunities = system.get_trading_opportunities(0.05)
    print(f"Trading opportunities: {opportunities}")

"""
Key Advanced Python Concepts for C++ Developers:

1. Collections module - specialized data structures
2. Dataclasses - modern way to create structured data
3. Type hints - optional static typing
4. Generators - memory-efficient iteration
5. Context managers - RAII equivalent
6. Decorators - aspect-oriented programming
7. Properties - clean getter/setter syntax
8. Multiple inheritance - powerful but use carefully
9. Advanced function features - flexible parameter handling
10. Comprehensions - concise data processing

Next: Python libraries for capital markets and trading applications.
"""
