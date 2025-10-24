
    print("\n=== ASYNCIO MARKET DATA PROCESSING ===")
    start_time = time.perf_counter()
    quotes = await process_market_feed()
    async_time = time.perf_counter() - start_time

    print(f"Async quote fetching: {async_time:.2f} seconds")
    print(f"Fetched {len(quotes)} quotes concurrently")

    for quote in quotes:
        spread = quote['ask'] - quote['bid']
        print(f"{quote['symbol']}: Bid ${quote['bid']:.2f}, Ask ${quote['ask']:.2f}, Spread ${spread:.2f}")

# ============================================================================
# 6. MEMORY OPTIMIZATION TECHNIQUES
# ============================================================================

def demonstrate_memory_optimization():
    """Memory optimization techniques for large datasets"""

    print("\n=== MEMORY OPTIMIZATION TECHNIQUES ===")

    # 1. Using generators for large datasets
    def generate_trades(n):
        """Generator for memory-efficient trade processing"""
        for i in range(n):
            yield {
                'id': i,
                'symbol': f'STOCK_{i % 100}',
                'price': np.random.uniform(100, 200),
                'volume': np.random.randint(100, 1000)
            }

    # Process trades without loading all into memory
    total_value = 0
    trade_count = 0

    for trade in generate_trades(1000000):  # 1M trades
        total_value += trade['price'] * trade['volume']
        trade_count += 1

        if trade_count % 100000 == 0:
            print(f"Processed {trade_count} trades, Total value: ${total_value:,.0f}")

    # 2. Pandas memory optimization
    print("\n--- Pandas Memory Optimization ---")

    # Create sample DataFrame
    n_rows = 100000
    df = pd.DataFrame({
        'symbol': [f'STOCK_{i % 1000}' for i in range(n_rows)],
        'price': np.random.uniform(50, 500, n_rows),
        'volume': np.random.randint(100, 10000, n_rows),
        'timestamp': pd.date_range('2024-01-01', periods=n_rows, freq='1min')
    })

    print(f"Original DataFrame memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

    # Optimize data types
    df_optimized = df.copy()
    df_optimized['symbol'] = df_optimized['symbol'].astype('category')
    df_optimized['price'] = pd.to_numeric(df_optimized['price'], downcast='float')
    df_optimized['volume'] = pd.to_numeric(df_optimized['volume'], downcast='integer')

    print(f"Optimized DataFrame memory usage: {df_optimized.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

    memory_savings = (df.memory_usage(deep=True).sum() - df_optimized.memory_usage(deep=True).sum()) / df.memory_usage(deep=True).sum()
    print(f"Memory savings: {memory_savings:.1%}")

    # 3. Chunked processing for large files
    def process_large_dataset_in_chunks(file_path, chunk_size=10000):
        """Process large CSV files in chunks"""

        # Simulate processing large trade file
        results = []

        # In real implementation:
        # for chunk in pd.read_csv(file_path, chunksize=chunk_size):
        #     processed_chunk = process_chunk(chunk)
        #     results.append(processed_chunk)

        print(f"Would process file in chunks of {chunk_size} rows")
        return results

# ============================================================================
# 7. USAGE EXAMPLES AND BENCHMARKS
# ============================================================================

def run_performance_benchmarks():
    """Run comprehensive performance benchmarks"""

    print("=== COMPREHENSIVE PYTHON PERFORMANCE ANALYSIS ===")

    # Basic computation benchmarks
    benchmark_computation_speed()

    # Numba JIT benchmarks
    benchmark_numba_performance()

    # Concurrency benchmarks
    demonstrate_concurrency_patterns()

    # Memory optimization
    demonstrate_memory_optimization()

    print("\n=== PERFORMANCE RECOMMENDATIONS ===")
    print("""
    For Capital Markets Applications:
    
    1. Data Analysis & Backtesting: Python + Pandas + NumPy
       - Excellent performance for research and development
       - Rich ecosystem of financial libraries
    
    2. Real-time Calculations: Numba JIT or Cython
       - Can achieve near-C++ performance
       - Much easier development than C++
    
    3. Ultra-low Latency: C++ with Python integration
       - Core trading engine in C++
       - Analytics and monitoring in Python
    
    4. I/O Operations: Asyncio or Threading
       - Market data feeds, database operations
       - API calls to exchanges and brokers
    
    5. CPU-intensive Tasks: Multiprocessing
       - Large-scale backtesting
       - Monte Carlo simulations
       - Portfolio optimization
    
    6. Memory Management: 
       - Use generators for large datasets
       - Optimize Pandas data types
       - Process data in chunks when possible
    """)

if __name__ == "__main__":
    # Create C++ integration examples
    create_cython_example()
    create_cpp_integration_example()

    # Run benchmarks
    run_performance_benchmarks()

    # Run asyncio example
    asyncio.run(demonstrate_asyncio_trading())

"""
Key Takeaways for C++ Developers:

1. Python can be surprisingly fast with proper optimization
2. Use the right tool for each task:
   - Research: Pure Python
   - Data processing: NumPy/Pandas
   - Performance-critical: Numba/Cython
   - Ultra-low latency: C++ integration
   
3. Hybrid systems work well:
   - Python for development speed
   - C++ for execution speed
   - Seamless integration possible

4. Consider total development time:
   - Python: Fast development, good performance
   - C++: Slow development, excellent performance
   - Often Python is "fast enough" for most trading tasks

5. Leverage Python's strengths:
   - Rapid prototyping
   - Rich libraries
   - Easy integration
   - Excellent for data analysis
"""
"""
Python vs C++ Performance and Integration Strategies
Optimizing Python for Capital Markets Applications
"""

import time
import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import asyncio
import multiprocessing
import threading
from numba import jit, njit, vectorize
import cython
from typing import List, Dict, Any
import ctypes
from ctypes import cdll, c_double, c_int, POINTER
import subprocess
import sys

# ============================================================================
# 1. PERFORMANCE COMPARISON: PYTHON VS C++
# ============================================================================

"""
Understanding when to use Python vs C++ in trading systems:

Python Advantages:
- Rapid development and prototyping
- Rich ecosystem of financial libraries
- Excellent for data analysis and backtesting
- Easy integration with databases and APIs
- Great for research and strategy development

C++ Advantages:
- Ultra-low latency execution
- Predictable memory management
- Direct hardware control
- Better for high-frequency trading
- Real-time order processing

Hybrid Approach (Recommended):
- Research and backtesting: Python
- Production order processing: C++
- Risk management and monitoring: Python
- Market data processing: C++ (core) + Python (analysis)
"""

def benchmark_computation_speed():
    """Compare Python native vs NumPy vs C++ performance"""

    n = 1000000
    data = list(range(n))
    np_data = np.arange(n, dtype=np.float64)

    print("=== PERFORMANCE BENCHMARKS ===")

    # 1. Pure Python calculation
    start_time = time.perf_counter()
    python_result = sum(x * x for x in data)
    python_time = time.perf_counter() - start_time
    print(f"Pure Python: {python_time:.4f} seconds")

    # 2. NumPy calculation
    start_time = time.perf_counter()
    numpy_result = np.sum(np_data * np_data)
    numpy_time = time.perf_counter() - start_time
    print(f"NumPy: {numpy_time:.4f} seconds")

    # 3. List comprehension
    start_time = time.perf_counter()
    list_comp_result = sum([x * x for x in data])
    list_comp_time = time.perf_counter() - start_time
    print(f"List Comprehension: {list_comp_time:.4f} seconds")

    # 4. Pandas (overhead for small operations)
    df = pd.DataFrame({'values': data})
    start_time = time.perf_counter()
    pandas_result = (df['values'] * df['values']).sum()
    pandas_time = time.perf_counter() - start_time
    print(f"Pandas: {pandas_time:.4f} seconds")

    print(f"\nSpeedup ratios (vs Pure Python):")
    print(f"NumPy: {python_time / numpy_time:.1f}x faster")
    print(f"List Comp: {python_time / list_comp_time:.1f}x faster")
    print(f"Pandas: {python_time / pandas_time:.1f}x")

# ============================================================================
# 2. NUMBA JIT COMPILATION (NEAR C++ PERFORMANCE)
# ============================================================================

"""
Numba compiles Python code to machine code using LLVM
Can achieve near-C++ performance for numerical computations
"""

@njit  # No Python objects allowed - fastest
def calculate_vwap_numba(prices, volumes):
    """Calculate VWAP using Numba JIT compilation"""
    total_volume = 0.0
    total_pv = 0.0

    for i in range(len(prices)):
        total_pv += prices[i] * volumes[i]
        total_volume += volumes[i]

    return total_pv / total_volume if total_volume > 0 else 0.0

def calculate_vwap_python(prices, volumes):
    """Calculate VWAP using pure Python"""
    total_pv = sum(p * v for p, v in zip(prices, volumes))
    total_volume = sum(volumes)
    return total_pv / total_volume if total_volume > 0 else 0.0

@njit
def monte_carlo_option_pricing(S0, K, T, r, sigma, num_simulations):
    """Monte Carlo option pricing with Numba"""
    dt = T
    payoffs = np.zeros(num_simulations)

    for i in range(num_simulations):
        # Generate random stock price path
        dW = np.random.normal(0, np.sqrt(dt))
        ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * dW)

        # Calculate payoff
        payoffs[i] = max(ST - K, 0)  # Call option

    # Discount to present value
    option_price = np.exp(-r * T) * np.mean(payoffs)
    return option_price

@vectorize(['float64(float64, float64)'], target='parallel')
def black_scholes_call_numba(S, K):
    """Vectorized Black-Scholes using Numba"""
    # Simplified BS formula (missing some parameters for demo)
    T = 0.25  # 3 months
    r = 0.05  # 5% risk-free rate
    sigma = 0.2  # 20% volatility

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    # Approximate normal CDF (for simplicity)
    def norm_cdf(x):
        return 0.5 * (1 + np.tanh(x / np.sqrt(2)))

    call_price = S * norm_cdf(d1) - K * np.exp(-r * T) * norm_cdf(d2)
    return call_price

def benchmark_numba_performance():
    """Benchmark Numba vs pure Python performance"""

    # Generate test data
    n = 100000
    prices = np.random.uniform(100, 200, n)
    volumes = np.random.randint(1000, 10000, n)

    print("\n=== NUMBA PERFORMANCE COMPARISON ===")

    # Python VWAP
    start_time = time.perf_counter()
    python_vwap = calculate_vwap_python(prices, volumes)
    python_time = time.perf_counter() - start_time

    # Numba VWAP (first call includes compilation time)
    start_time = time.perf_counter()
    numba_vwap = calculate_vwap_numba(prices, volumes)
    numba_compile_time = time.perf_counter() - start_time

    # Numba VWAP (subsequent calls - compiled)
    start_time = time.perf_counter()
    numba_vwap = calculate_vwap_numba(prices, volumes)
    numba_time = time.perf_counter() - start_time

    print(f"Python VWAP: {python_time:.6f} seconds, Result: {python_vwap:.2f}")
    print(f"Numba VWAP (with compilation): {numba_compile_time:.6f} seconds")
    print(f"Numba VWAP (compiled): {numba_time:.6f} seconds, Result: {numba_vwap:.2f}")
    print(f"Speedup: {python_time / numba_time:.1f}x")

    # Monte Carlo benchmark
    print("\nMonte Carlo Option Pricing (100,000 simulations):")
    start_time = time.perf_counter()
    option_price = monte_carlo_option_pricing(100, 105, 0.25, 0.05, 0.2, 100000)
    mc_time = time.perf_counter() - start_time
    print(f"Numba Monte Carlo: {mc_time:.4f} seconds, Price: ${option_price:.4f}")

# ============================================================================
# 3. CYTHON INTEGRATION (C EXTENSIONS)
# ============================================================================

"""
Cython allows writing C extensions in Python-like syntax
Better performance than pure Python, easier than C++ extensions
"""

def create_cython_example():
    """Create Cython extension example"""

    cython_code = '''
# cython_trading.pyx
import numpy as np
cimport numpy as cnp
from libc.math cimport exp, sqrt, log
cimport cython

@cython.boundscheck(False)
@cython.wraparound(False)
def calculate_returns_cython(cnp.ndarray[cnp.double_t, ndim=1] prices):
    """Calculate returns using Cython"""
    cdef int n = prices.shape[0]
    cdef cnp.ndarray[cnp.double_t, ndim=1] returns = np.zeros(n-1)
    cdef int i
    
    for i in range(1, n):
        returns[i-1] = (prices[i] - prices[i-1]) / prices[i-1]
    
    return returns

@cython.boundscheck(False)  
@cython.wraparound(False)
def moving_average_cython(cnp.ndarray[cnp.double_t, ndim=1] prices, int window):
    """Calculate moving average using Cython"""
    cdef int n = prices.shape[0]
    cdef cnp.ndarray[cnp.double_t, ndim=1] ma = np.zeros(n)
    cdef double sum_val = 0.0
    cdef int i, j
    
    for i in range(n):
        if i < window:
            # Not enough data for full window
            sum_val = 0.0
            for j in range(i + 1):
                sum_val += prices[j]
            ma[i] = sum_val / (i + 1)
        else:
            # Full window available
            sum_val = 0.0
            for j in range(i - window + 1, i + 1):
                sum_val += prices[j]
            ma[i] = sum_val / window
    
    return ma

def black_scholes_cython(double S, double K, double T, double r, double sigma):
    """Black-Scholes formula using Cython"""
    cdef double d1, d2, call_price, put_price
    
    d1 = (log(S / K) + (r + 0.5 * sigma * sigma) * T) / (sigma * sqrt(T))
    d2 = d1 - sigma * sqrt(T)
    
    # Using approximation for normal CDF (replace with proper implementation)
    cdef double nd1 = 0.5 * (1.0 + d1 / sqrt(1.0 + d1 * d1))
    cdef double nd2 = 0.5 * (1.0 + d2 / sqrt(1.0 + d2 * d2))
    
    call_price = S * nd1 - K * exp(-r * T) * nd2
    put_price = K * exp(-r * T) * (1 - nd2) - S * (1 - nd1)
    
    return call_price, put_price
'''

    setup_py = '''
# setup.py
from setuptools import setup
from Cython.Build import cythonize
import numpy

setup(
    ext_modules = cythonize("cython_trading.pyx"),
    include_dirs=[numpy.get_include()]
)
'''

    # Save files
    with open('/Users/haritha/github_repos/python/cython_trading.pyx', 'w') as f:
        f.write(cython_code)

    with open('/Users/haritha/github_repos/python/setup_cython.py', 'w') as f:
        f.write(setup_py)

    print("Cython files created. To compile:")
    print("python setup_cython.py build_ext --inplace")

# ============================================================================
# 4. C++ INTEGRATION STRATEGIES
# ============================================================================

"""
Several ways to integrate C++ with Python:
1. ctypes - Call C++ shared libraries
2. Pybind11 - Modern C++ binding library  
3. Cython - Write C extensions
4. SWIG - Generate bindings automatically
5. Boost.Python - Older but mature
"""

def create_cpp_integration_example():
    """Create C++ integration example using ctypes"""

    # C++ library code
    cpp_code = '''
// trading_lib.cpp
extern "C" {
    
double calculate_black_scholes_call(double S, double K, double T, double r, double sigma) {
    // Simplified Black-Scholes implementation
    // In production, use proper normal distribution functions
    double d1 = (log(S / K) + (r + 0.5 * sigma * sigma) * T) / (sigma * sqrt(T));
    double d2 = d1 - sigma * sqrt(T);
    
    // Approximate normal CDF (use proper implementation in production)
    auto norm_cdf = [](double x) -> double {
        return 0.5 * (1.0 + erf(x / sqrt(2.0)));
    };
    
    double call_price = S * norm_cdf(d1) - K * exp(-r * T) * norm_cdf(d2);
    return call_price;
}

void process_market_data_batch(double* prices, double* volumes, int size, double* results) {
    // Process batch of market data
    for (int i = 0; i < size; i++) {
        // Calculate some metric (e.g., price * volume)
        results[i] = prices[i] * volumes[i];
    }
}

double calculate_portfolio_var(double* returns, int size, double confidence) {
    // Simple VaR calculation
    // Sort returns (simplified - use proper sort in production)
    int var_index = (int)((1.0 - confidence) * size);
    return returns[var_index];  // Simplified
}

}
'''

    # Python wrapper
    python_wrapper = '''
import ctypes
import numpy as np
from ctypes import cdll, c_double, c_int, POINTER

class TradingLibrary:
    """Python wrapper for C++ trading library"""
    
    def __init__(self, library_path="./trading_lib.so"):
        """Load the C++ shared library"""
        try:
            self.lib = cdll.LoadLibrary(library_path)
            self._setup_function_signatures()
        except OSError:
            print(f"Could not load library: {library_path}")
            print("Compile C++ code with: g++ -shared -fPIC trading_lib.cpp -o trading_lib.so")
            self.lib = None
    
    def _setup_function_signatures(self):
        """Setup function signatures for type safety"""
        
        # Black-Scholes function
        self.lib.calculate_black_scholes_call.argtypes = [
            c_double, c_double, c_double, c_double, c_double
        ]
        self.lib.calculate_black_scholes_call.restype = c_double
        
        # Batch processing function
        self.lib.process_market_data_batch.argtypes = [
            POINTER(c_double), POINTER(c_double), c_int, POINTER(c_double)
        ]
        self.lib.process_market_data_batch.restype = None
        
        # VaR calculation
        self.lib.calculate_portfolio_var.argtypes = [
            POINTER(c_double), c_int, c_double
        ]
        self.lib.calculate_portfolio_var.restype = c_double
    
    def black_scholes_call(self, S, K, T, r, sigma):
        """Calculate Black-Scholes call option price"""
        if self.lib is None:
            return None
        
        return self.lib.calculate_black_scholes_call(
            c_double(S), c_double(K), c_double(T), 
            c_double(r), c_double(sigma)
        )
    
    def process_market_data(self, prices, volumes):
        """Process batch of market data using C++"""
        if self.lib is None:
            return None
        
        size = len(prices)
        
        # Convert to C arrays
        prices_array = (c_double * size)(*prices)
        volumes_array = (c_double * size)(*volumes)
        results_array = (c_double * size)()
        
        # Call C++ function
        self.lib.process_market_data_batch(
            prices_array, volumes_array, size, results_array
        )
        
        # Convert back to Python list
        return [results_array[i] for i in range(size)]
    
    def calculate_var(self, returns, confidence=0.95):
        """Calculate Value at Risk using C++"""
        if self.lib is None:
            return None
        
        size = len(returns)
        returns_array = (c_double * size)(*sorted(returns))
        
        return self.lib.calculate_portfolio_var(
            returns_array, size, c_double(confidence)
        )

# Usage example
def benchmark_cpp_integration():
    """Benchmark C++ integration performance"""
    
    # Create trading library instance
    trading_lib = TradingLibrary()
    
    if trading_lib.lib is None:
        print("C++ library not available for benchmarking")
        return
    
    # Generate test data
    n = 100000
    prices = np.random.uniform(100, 200, n).tolist()
    volumes = np.random.randint(1000, 10000, n).tolist()
    
    # Benchmark C++ vs Python
    import time
    
    # Python calculation
    start_time = time.perf_counter()
    python_results = [p * v for p, v in zip(prices, volumes)]
    python_time = time.perf_counter() - start_time
    
    # C++ calculation
    start_time = time.perf_counter()
    cpp_results = trading_lib.process_market_data(prices, volumes)
    cpp_time = time.perf_counter() - start_time
    
    print(f"Python processing: {python_time:.4f} seconds")
    print(f"C++ processing: {cpp_time:.4f} seconds")
    print(f"Speedup: {python_time / cpp_time:.1f}x")
    
    # Black-Scholes comparison
    start_time = time.perf_counter()
    cpp_bs_price = trading_lib.black_scholes_call(100, 105, 0.25, 0.05, 0.2)
    cpp_bs_time = time.perf_counter() - start_time
    
    print(f"C++ Black-Scholes: ${cpp_bs_price:.4f} in {cpp_bs_time:.6f} seconds")
'''

    # Makefile for compilation
    makefile = '''
# Makefile
CXX = g++
CXXFLAGS = -shared -fPIC -O3 -std=c++17
TARGET = trading_lib.so
SOURCE = trading_lib.cpp

$(TARGET): $(SOURCE)
\t$(CXX) $(CXXFLAGS) -o $(TARGET) $(SOURCE) -lm

clean:
\trm -f $(TARGET)

.PHONY: clean
'''

    # Save all files
    with open('/Users/haritha/github_repos/python/trading_lib.cpp', 'w') as f:
        f.write(cpp_code)

    with open('/Users/haritha/github_repos/python/cpp_integration.py', 'w') as f:
        f.write(python_wrapper)

    with open('/Users/haritha/github_repos/python/Makefile', 'w') as f:
        f.write(makefile)

    print("C++ integration files created:")
    print("1. trading_lib.cpp - C++ library")
    print("2. cpp_integration.py - Python wrapper")
    print("3. Makefile - Build configuration")
    print("To compile: make")

# ============================================================================
# 5. CONCURRENCY AND PARALLELISM
# ============================================================================

"""
Python concurrency options for trading systems:
1. Threading - I/O bound operations (market data, APIs)
2. Multiprocessing - CPU bound operations (backtesting, calculations)
3. Asyncio - Async/await for concurrent I/O
4. Concurrent.futures - High-level parallel execution
"""

def demonstrate_concurrency_patterns():
    """Demonstrate different concurrency patterns for trading"""

    # Simulate trading operations
    def fetch_market_data(symbol):
        """Simulate fetching market data (I/O bound)"""
        import random
        time.sleep(random.uniform(0.1, 0.5))  # Simulate network delay
        return {
            'symbol': symbol,
            'price': random.uniform(100, 200),
            'volume': random.randint(1000, 10000),
            'timestamp': time.time()
        }

    def calculate_indicators(prices):
        """Simulate technical indicator calculation (CPU bound)"""
        # Simulate heavy computation
        result = sum(x * x for x in prices)
        time.sleep(0.1)  # Simulate computation time
        return result

    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN', 'META', 'NVDA', 'AMD']

    print("\n=== CONCURRENCY PERFORMANCE COMPARISON ===")

    # 1. Sequential execution
    start_time = time.perf_counter()
    sequential_results = [fetch_market_data(symbol) for symbol in symbols]
    sequential_time = time.perf_counter() - start_time
    print(f"Sequential execution: {sequential_time:.2f} seconds")

    # 2. Threading (for I/O bound operations)
    start_time = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        threading_results = list(executor.map(fetch_market_data, symbols))
    threading_time = time.perf_counter() - start_time
    print(f"Threading execution: {threading_time:.2f} seconds")
    print(f"Threading speedup: {sequential_time / threading_time:.1f}x")

    # 3. Multiprocessing (for CPU bound operations)
    price_data = [np.random.uniform(100, 200, 1000).tolist() for _ in range(8)]

    start_time = time.perf_counter()
    sequential_calc = [calculate_indicators(prices) for prices in price_data]
    sequential_calc_time = time.perf_counter() - start_time

    start_time = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        multiprocess_results = list(executor.map(calculate_indicators, price_data))
    multiprocess_time = time.perf_counter() - start_time

    print(f"Sequential calculation: {sequential_calc_time:.2f} seconds")
    print(f"Multiprocessing: {multiprocess_time:.2f} seconds")
    print(f"Multiprocessing speedup: {sequential_calc_time / multiprocess_time:.1f}x")

async def demonstrate_asyncio_trading():
    """Demonstrate asyncio for concurrent trading operations"""

    async def fetch_quote_async(session, symbol):
        """Simulate async quote fetching"""
        # Simulate async HTTP request
        await asyncio.sleep(0.1)  # Simulate network delay
        return {
            'symbol': symbol,
            'bid': np.random.uniform(99, 101),
            'ask': np.random.uniform(101, 103),
            'timestamp': time.time()
        }

    async def process_market_feed():
        """Process concurrent market data feeds"""
        symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA']

        # Create session (simulated)
        session = None  # In real code, use aiohttp.ClientSession()

        # Fetch all quotes concurrently
        tasks = [fetch_quote_async(session, symbol) for symbol in symbols]
        quotes = await asyncio.gather(*tasks)

        return quotes
