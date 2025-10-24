"""
Python Libraries for Capital Markets Trading Applications
Essential libraries for non-latency trading systems
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import yfinance as yf
import requests
import json
from typing import Dict, List, Optional, Union
from dataclasses import dataclass
import sqlite3
import asyncio
import aiohttp

# ============================================================================
# 1. PANDAS - DATA MANIPULATION (NO DIRECT C++ EQUIVALENT)
# ============================================================================

"""
Pandas is THE library for financial data analysis in Python
Think of it as Excel/SQL operations but programmatically
Much more powerful than C++ containers for data analysis
"""

# Create sample trading data
def create_sample_data():
    """Create sample trading data for examples"""
    dates = pd.date_range('2024-01-01', periods=100, freq='D')

    # DataFrame is like a table (similar to database table)
    df = pd.DataFrame({
        'date': dates,
        'symbol': ['AAPL'] * 50 + ['MSFT'] * 50,
        'price': np.random.uniform(100, 200, 100),
        'volume': np.random.randint(1000, 10000, 100),
        'side': np.random.choice(['BUY', 'SELL'], 100)
    })

    return df

# Load and manipulate trading data
trades_df = create_sample_data()

# Basic DataFrame operations (much easier than C++ STL)
print("First 5 rows:")
print(trades_df.head())

print("\nDataFrame info:")
print(trades_df.info())

print("\nBasic statistics:")
print(trades_df.describe())

# ============================================================================
# 2. DATA FILTERING AND SELECTION (LIKE SQL)
# ============================================================================

# Filter trades (like WHERE clause in SQL)
aapl_trades = trades_df[trades_df['symbol'] == 'AAPL']
high_volume_trades = trades_df[trades_df['volume'] > 5000]
recent_aapl_buys = trades_df[
    (trades_df['symbol'] == 'AAPL') &
    (trades_df['side'] == 'BUY') &
    (trades_df['date'] >= '2024-02-01')
]

# Select specific columns
price_volume = trades_df[['symbol', 'price', 'volume']]

# Conditional selection with multiple criteria
expensive_high_volume = trades_df[
    (trades_df['price'] > 150) &
    (trades_df['volume'] > 5000)
]

# ============================================================================
# 3. GROUPBY OPERATIONS (LIKE SQL GROUP BY)
# ============================================================================

# Group by symbol and calculate statistics
symbol_stats = trades_df.groupby('symbol').agg({
    'price': ['mean', 'min', 'max', 'std'],
    'volume': ['sum', 'mean'],
    'date': ['min', 'max']  # First and last trade dates
})

print("Statistics by symbol:")
print(symbol_stats)

# Custom aggregation functions
def calculate_vwap(group):
    """Calculate Volume Weighted Average Price"""
    return (group['price'] * group['volume']).sum() / group['volume'].sum()

vwap_by_symbol = trades_df.groupby('symbol').apply(calculate_vwap)
print(f"\nVWAP by symbol:\n{vwap_by_symbol}")

# Multiple grouping levels
daily_symbol_stats = trades_df.groupby([trades_df['date'].dt.date, 'symbol']).agg({
    'price': 'mean',
    'volume': 'sum'
}).reset_index()

# ============================================================================
# 4. TIME SERIES OPERATIONS (POWERFUL FOR TRADING DATA)
# ============================================================================

# Set date as index for time series operations
ts_df = trades_df.set_index('date')

# Resample to different frequencies (like OHLC aggregation)
daily_ohlc = ts_df.groupby('symbol').resample('D')['price'].agg({
    'open': 'first',
    'high': 'max',
    'low': 'min',
    'close': 'last'
}).reset_index()

# Rolling window calculations (moving averages)
ts_df['price_ma_5'] = ts_df.groupby('symbol')['price'].rolling(window=5).mean()
ts_df['price_ma_20'] = ts_df.groupby('symbol')['price'].rolling(window=20).mean()

# Calculate returns
ts_df['daily_return'] = ts_df.groupby('symbol')['price'].pct_change()

# Shift operations (lag/lead)
ts_df['prev_price'] = ts_df.groupby('symbol')['price'].shift(1)
ts_df['price_change'] = ts_df['price'] - ts_df['prev_price']

# ============================================================================
# 5. NUMPY - NUMERICAL COMPUTING (LIKE C++ ARRAYS BUT MUCH MORE POWERFUL)
# ============================================================================

"""
NumPy provides fast numerical operations
Similar to C++ arrays but with built-in mathematical functions
"""

# Create arrays (like C++ std::array but more flexible)
prices = np.array([100.0, 101.5, 99.8, 102.3, 100.7])
volumes = np.array([1000, 1500, 800, 2000, 1200])

# Vectorized operations (no loops needed)
total_value = prices * volumes  # Element-wise multiplication
print(f"Total values: {total_value}")

# Mathematical functions
price_returns = np.diff(prices) / prices[:-1]  # Calculate returns
volatility = np.std(price_returns)  # Standard deviation
sharpe_ratio = np.mean(price_returns) / volatility

# Advanced operations
correlation_matrix = np.corrcoef([prices, volumes])
print(f"Price-Volume correlation: {correlation_matrix[0, 1]:.4f}")

# ============================================================================
# 6. FINANCIAL CALCULATIONS WITH NUMPY
# ============================================================================

def calculate_black_scholes(S, K, T, r, sigma, option_type='call'):
    """
    Black-Scholes option pricing using NumPy
    S: Current stock price
    K: Strike price
    T: Time to expiration
    r: Risk-free rate
    sigma: Volatility
    """
    from scipy.stats import norm

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == 'call':
        price = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:  # put
        price = K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

    return price

# Calculate option prices for multiple strikes
strikes = np.array([95, 100, 105, 110, 115])
spot_price = 100
call_prices = calculate_black_scholes(spot_price, strikes, 0.25, 0.05, 0.2, 'call')

options_df = pd.DataFrame({
    'strike': strikes,
    'call_price': call_prices,
    'intrinsic_value': np.maximum(spot_price - strikes, 0),
    'time_value': call_prices - np.maximum(spot_price - strikes, 0)
})

print("Option prices:")
print(options_df)

# ============================================================================
# 7. DATA ACQUISITION LIBRARIES
# ============================================================================

# Yahoo Finance data (yfinance library)
def fetch_market_data(symbols: List[str], period: str = "1y") -> pd.DataFrame:
    """Fetch market data using yfinance"""
    try:
        # Download data for multiple symbols
        data = yf.download(symbols, period=period, group_by='ticker')

        # Flatten multi-level columns if multiple symbols
        if len(symbols) > 1:
            # Reshape data for easier analysis
            dfs = []
            for symbol in symbols:
                symbol_data = data[symbol].copy()
                symbol_data['Symbol'] = symbol
                dfs.append(symbol_data)

            combined_data = pd.concat(dfs, ignore_index=True)
            return combined_data
        else:
            data['Symbol'] = symbols[0]
            return data

    except Exception as e:
        print(f"Error fetching data: {e}")
        return pd.DataFrame()

# Fetch real market data
symbols = ['AAPL', 'MSFT', 'GOOGL']
market_data = fetch_market_data(symbols, period="3mo")
if not market_data.empty:
    print("Market data sample:")
    print(market_data.head())

# ============================================================================
# 8. REST API DATA FETCHING
# ============================================================================

class MarketDataAPI:
    """Example market data API client"""

    def __init__(self, base_url: str = "https://api.example.com"):
        self.base_url = base_url
        self.session = requests.Session()

    def get_quote(self, symbol: str) -> Optional[Dict]:
        """Get current quote for a symbol"""
        try:
            # Example API call (replace with actual API)
            url = f"{self.base_url}/quote/{symbol}"
            response = self.session.get(url, timeout=5)

            if response.status_code == 200:
                return response.json()
            else:
                print(f"API error: {response.status_code}")
                return None

        except requests.RequestException as e:
            print(f"Request error: {e}")
            return None

    def get_historical_data(self, symbol: str, days: int = 30) -> pd.DataFrame:
        """Get historical data"""
        try:
            url = f"{self.base_url}/historical/{symbol}"
            params = {'days': days}
            response = self.session.get(url, params=params, timeout=10)

            if response.status_code == 200:
                data = response.json()
                return pd.DataFrame(data)
            else:
                return pd.DataFrame()

        except Exception as e:
            print(f"Error fetching historical data: {e}")
            return pd.DataFrame()

# ============================================================================
# 9. ASYNCHRONOUS DATA FETCHING (FOR HIGH THROUGHPUT)
# ============================================================================

async def fetch_quotes_async(symbols: List[str]) -> Dict[str, Dict]:
    """Fetch multiple quotes asynchronously"""
    async def fetch_single_quote(session, symbol):
        try:
            # Simulate API call
            url = f"https://api.example.com/quote/{symbol}"
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return symbol, data
                else:
                    return symbol, None
        except Exception as e:
            print(f"Error fetching {symbol}: {e}")
            return symbol, None

    async with aiohttp.ClientSession() as session:
        tasks = [fetch_single_quote(session, symbol) for symbol in symbols]
        results = await asyncio.gather(*tasks)

        return {symbol: data for symbol, data in results if data is not None}

# Usage (run in async context)
async def main_async_example():
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN']
    quotes = await fetch_quotes_async(symbols)
    print(f"Fetched {len(quotes)} quotes asynchronously")

# ============================================================================
# 10. DATABASE OPERATIONS WITH PANDAS
# ============================================================================

class TradingDatabase:
    """Simple trading database using SQLite"""

    def __init__(self, db_path: str = "trading.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize database schema"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS trades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    price REAL NOT NULL,
                    side TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS market_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT NOT NULL,
                    bid REAL,
                    ask REAL,
                    volume INTEGER,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_trades(self, trades_df: pd.DataFrame) -> None:
        """Save trades DataFrame to database"""
        with sqlite3.connect(self.db_path) as conn:
            trades_df.to_sql('trades', conn, if_exists='append', index=False)

    def load_trades(self, symbol: Optional[str] = None,
                   start_date: Optional[str] = None) -> pd.DataFrame:
        """Load trades from database"""
        query = "SELECT * FROM trades"
        conditions = []

        if symbol:
            conditions.append(f"symbol = '{symbol}'")
        if start_date:
            conditions.append(f"timestamp >= '{start_date}'")

        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        with sqlite3.connect(self.db_path) as conn:
            return pd.read_sql_query(query, conn, parse_dates=['timestamp'])

    def get_daily_summary(self) -> pd.DataFrame:
        """Get daily trading summary"""
        query = """
            SELECT 
                DATE(timestamp) as trade_date,
                symbol,
                COUNT(*) as trade_count,
                SUM(quantity) as total_quantity,
                AVG(price) as avg_price,
                SUM(quantity * price) as total_value
            FROM trades
            GROUP BY DATE(timestamp), symbol
            ORDER BY trade_date DESC, symbol
        """

        with sqlite3.connect(self.db_path) as conn:
            return pd.read_sql_query(query, conn)

# ============================================================================
# 11. ADVANCED PANDAS OPERATIONS FOR TRADING
# ============================================================================

def analyze_trading_performance(trades_df: pd.DataFrame) -> pd.DataFrame:
    """Comprehensive trading performance analysis"""

    # Ensure datetime index
    if 'timestamp' in trades_df.columns:
        trades_df = trades_df.set_index('timestamp')

    # Calculate trade-level metrics
    trades_df['trade_value'] = trades_df['quantity'] * trades_df['price']

    # Group by symbol and calculate performance metrics
    performance = trades_df.groupby('symbol').agg({
        'quantity': ['count', 'sum'],
        'price': ['mean', 'min', 'max', 'std'],
        'trade_value': ['sum', 'mean']
    })

    # Flatten column names
    performance.columns = ['_'.join(col).strip() for col in performance.columns]

    # Calculate additional metrics
    performance['avg_trade_size'] = performance['quantity_sum'] / performance['quantity_count']
    performance['price_volatility'] = performance['price_std'] / performance['price_mean']

    return performance

def calculate_portfolio_metrics(positions_df: pd.DataFrame,
                              prices_df: pd.DataFrame) -> Dict[str, float]:
    """Calculate portfolio-level metrics"""

    # Merge positions with current prices
    portfolio = positions_df.merge(prices_df[['symbol', 'price']], on='symbol')
    portfolio['market_value'] = portfolio['quantity'] * portfolio['price']

    metrics = {
        'total_market_value': portfolio['market_value'].sum(),
        'number_of_positions': len(portfolio),
        'largest_position_pct': portfolio['market_value'].max() / portfolio['market_value'].sum(),
        'avg_position_size': portfolio['market_value'].mean(),
        'concentration_ratio': portfolio['market_value'].nlargest(5).sum() / portfolio['market_value'].sum()
    }

    return metrics

# ============================================================================
# 12. EXAMPLE: COMPLETE TRADING ANALYSIS PIPELINE
# ============================================================================

class TradingAnalyzer:
    """Complete trading analysis system"""

    def __init__(self):
        self.db = TradingDatabase()
        self.market_api = MarketDataAPI()

    def load_and_prepare_data(self, symbols: List[str], days: int = 30) -> pd.DataFrame:
        """Load and prepare trading data"""

        # Load trades from database
        trades_df = self.db.load_trades()

        if trades_df.empty:
            # Generate sample data if no trades exist
            trades_df = self.generate_sample_trades(symbols, days)
            self.db.save_trades(trades_df)

        return trades_df

    def generate_sample_trades(self, symbols: List[str], days: int) -> pd.DataFrame:
        """Generate sample trading data"""
        np.random.seed(42)  # For reproducible results

        trades = []
        start_date = datetime.now() - timedelta(days=days)

        for symbol in symbols:
            num_trades = np.random.randint(10, 50)
            base_price = np.random.uniform(100, 300)

            for i in range(num_trades):
                trade_date = start_date + timedelta(
                    days=np.random.randint(0, days),
                    hours=np.random.randint(9, 16),
                    minutes=np.random.randint(0, 60)
                )

                trades.append({
                    'symbol': symbol,
                    'quantity': np.random.randint(100, 1000),
                    'price': base_price * (1 + np.random.normal(0, 0.02)),
                    'side': np.random.choice(['BUY', 'SELL']),
                    'timestamp': trade_date
                })

        return pd.DataFrame(trades)

    def run_full_analysis(self, symbols: List[str]) -> Dict[str, pd.DataFrame]:
        """Run comprehensive trading analysis"""

        # Load data
        trades_df = self.load_and_prepare_data(symbols)

        # Performance analysis
        performance = analyze_trading_performance(trades_df)

        # Daily summary
        daily_summary = self.db.get_daily_summary()

        # Risk metrics
        risk_metrics = self.calculate_risk_metrics(trades_df)

        return {
            'performance': performance,
            'daily_summary': daily_summary,
            'risk_metrics': risk_metrics,
            'raw_trades': trades_df
        }

    def calculate_risk_metrics(self, trades_df: pd.DataFrame) -> pd.DataFrame:
        """Calculate risk metrics by symbol"""

        # Calculate daily P&L by symbol
        daily_pnl = trades_df.groupby([trades_df.index.date, 'symbol']).agg({
            'trade_value': lambda x: x[trades_df.loc[x.index, 'side'] == 'SELL'].sum() -
                                   x[trades_df.loc[x.index, 'side'] == 'BUY'].sum()
        }).reset_index()

        # Risk metrics by symbol
        risk_metrics = daily_pnl.groupby('symbol')['trade_value'].agg({
            'daily_var_95': lambda x: np.percentile(x, 5),  # 95% VaR
            'max_drawdown': lambda x: x.min(),
            'volatility': 'std',
            'sharpe_ratio': lambda x: x.mean() / x.std() if x.std() > 0 else 0
        })

        return risk_metrics

# ============================================================================
# 13. USAGE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    # Initialize analyzer
    analyzer = TradingAnalyzer()

    # Run analysis
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA']
    results = analyzer.run_full_analysis(symbols)

    print("=== TRADING PERFORMANCE ===")
    print(results['performance'])

    print("\n=== DAILY SUMMARY ===")
    print(results['daily_summary'].head(10))

    print("\n=== RISK METRICS ===")
    print(results['risk_metrics'])

    # Export results
    with pd.ExcelWriter('trading_analysis.xlsx') as writer:
        results['performance'].to_excel(writer, sheet_name='Performance')
        results['daily_summary'].to_excel(writer, sheet_name='Daily_Summary')
        results['risk_metrics'].to_excel(writer, sheet_name='Risk_Metrics')

    print("\nAnalysis exported to trading_analysis.xlsx")

"""
Key Libraries Summary for Capital Markets:

1. Pandas - Data manipulation, time series analysis, financial calculations
2. NumPy - Numerical computing, mathematical operations, array processing
3. yfinance - Market data acquisition from Yahoo Finance
4. requests/aiohttp - REST API calls, synchronous/asynchronous data fetching
5. sqlite3 - Local database operations, trade storage
6. scipy - Advanced mathematical functions, statistical analysis
7. matplotlib/plotly - Data visualization (covered in next file)

Next: Visualization, web frameworks, and deployment for trading applications.
"""
