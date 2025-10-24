"""
Advanced Trading Libraries and Financial Engineering in Python
Specialized libraries for quantitative finance and algorithmic trading
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# 1. QUANTLIB - COMPREHENSIVE FINANCIAL LIBRARY
# ============================================================================

"""
QuantLib is the most comprehensive financial library available
C++ library with Python bindings - gives you C++ performance with Python ease
Essential for derivatives pricing, risk management, and structured products
"""

# Note: Install with: pip install QuantLib-Python

def quantlib_examples():
    """QuantLib examples for derivatives pricing"""

    try:
        import QuantLib as ql

        # Set evaluation date
        today = ql.Date.todaysDate()
        ql.Settings.instance().evaluationDate = today

        # Market data setup
        spot_price = 100.0
        risk_free_rate = 0.05
        dividend_yield = 0.02
        volatility = 0.2

        # Create market data objects
        underlying = ql.SimpleQuote(spot_price)
        risk_free_ts = ql.FlatForward(today, risk_free_rate, ql.Actual365Fixed())
        dividend_ts = ql.FlatForward(today, dividend_yield, ql.Actual365Fixed())
        vol_ts = ql.BlackConstantVol(today, ql.NullCalendar(), volatility, ql.Actual365Fixed())

        # Black-Scholes process
        bs_process = ql.BlackScholesMertonProcess(
            ql.QuoteHandle(underlying),
            ql.YieldTermStructureHandle(dividend_ts),
            ql.YieldTermStructureHandle(risk_free_ts),
            ql.BlackVolTermStructureHandle(vol_ts)
        )

        # European option setup
        strike = 105.0
        maturity = today + ql.Period(3, ql.Months)
        exercise = ql.EuropeanExercise(maturity)

        call_payoff = ql.PlainVanillaPayoff(ql.Option.Call, strike)
        put_payoff = ql.PlainVanillaPayoff(ql.Option.Put, strike)

        call_option = ql.VanillaOption(call_payoff, exercise)
        put_option = ql.VanillaOption(put_payoff, exercise)

        # Pricing engines
        analytical_engine = ql.AnalyticEuropeanEngine(bs_process)
        monte_carlo_engine = ql.MCEuropeanEngine(bs_process, "PseudoRandom", timeSteps=252, requiredSamples=100000)

        # Price options
        call_option.setPricingEngine(analytical_engine)
        put_option.setPricingEngine(analytical_engine)

        call_price = call_option.NPV()
        put_price = put_option.NPV()

        # Greeks calculation
        call_delta = call_option.delta()
        call_gamma = call_option.gamma()
        call_theta = call_option.theta()
        call_vega = call_option.vega()
        call_rho = call_option.rho()

        results = {
            'call_price': call_price,
            'put_price': put_price,
            'call_delta': call_delta,
            'call_gamma': call_gamma,
            'call_theta': call_theta,
            'call_vega': call_vega,
            'call_rho': call_rho
        }

        return results

    except ImportError:
        print("QuantLib not available. Install with: pip install QuantLib-Python")
        return None

# ============================================================================
# 2. ZIPLINE - ALGORITHMIC TRADING BACKTESTING
# ============================================================================

"""
Zipline is Quantopian's open-source backtesting library
Perfect for strategy development and backtesting
Similar to C++ backtesting frameworks but much easier to use
"""

def create_trading_strategy():
    """Create a simple trading strategy using Zipline concepts"""

    # Note: Zipline installation can be complex, showing conceptual example

    strategy_code = '''
from zipline.api import (
    order_target_percent,
    symbol,
    record,
    schedule_function,
    date_rules,
    time_rules,
)
import pandas as pd
import numpy as np

def initialize(context):
    """Initialize strategy"""
    # Set benchmark and universe
    context.benchmark = symbol('SPY')
    context.stocks = [symbol('AAPL'), symbol('MSFT'), symbol('GOOGL')]
    
    # Strategy parameters
    context.lookback_window = 20
    context.rebalance_frequency = 5  # days
    
    # Schedule rebalancing
    schedule_function(
        rebalance,
        date_rules.every_nth_trading_day(context.rebalance_frequency),
        time_rules.market_open(hours=1)
    )

def before_trading_start(context, data):
    """Called before market opens"""
    # Update universe based on liquidity filters
    context.tradeable_stocks = [
        stock for stock in context.stocks 
        if data.can_trade(stock)
    ]

def rebalance(context, data):
    """Rebalancing logic"""
    
    # Calculate momentum scores
    prices = data.history(
        context.tradeable_stocks, 
        'price', 
        context.lookback_window, 
        '1d'
    )
    
    # Simple momentum strategy
    momentum_scores = prices.pct_change(context.lookback_window-1).iloc[-1]
    
    # Rank stocks by momentum
    ranked_stocks = momentum_scores.sort_values(ascending=False)
    
    # Long top performers, short bottom performers
    long_stocks = ranked_stocks.head(len(ranked_stocks)//2)
    short_stocks = ranked_stocks.tail(len(ranked_stocks)//2)
    
    # Calculate position sizes
    long_weight = 0.8 / len(long_stocks)
    short_weight = -0.2 / len(short_stocks)
    
    # Place orders
    for stock in context.tradeable_stocks:
        if stock in long_stocks.index:
            order_target_percent(stock, long_weight)
        elif stock in short_stocks.index:
            order_target_percent(stock, short_weight)
        else:
            order_target_percent(stock, 0)
    
    # Record for analysis
    record(
        leverage=context.account.leverage,
        num_positions=len(context.portfolio.positions)
    )

def analyze(context, perf):
    """Post-backtest analysis"""
    # Calculate strategy metrics
    returns = perf['returns']
    
    metrics = {
        'total_return': (perf['portfolio_value'].iloc[-1] / perf['portfolio_value'].iloc[0]) - 1,
        'annual_return': returns.mean() * 252,
        'volatility': returns.std() * np.sqrt(252),
        'sharpe_ratio': (returns.mean() / returns.std()) * np.sqrt(252),
        'max_drawdown': (perf['portfolio_value'] / perf['portfolio_value'].expanding().max() - 1).min()
    }
    
    return metrics
'''

    return strategy_code

# ============================================================================
# 3. PYFOLIO - PORTFOLIO PERFORMANCE ANALYSIS
# ============================================================================

"""
PyFolio provides comprehensive portfolio analysis and risk metrics
Essential for evaluating trading strategies and portfolio performance
"""

def portfolio_analysis_example():
    """Portfolio analysis using PyFolio concepts"""

    # Generate sample returns data
    dates = pd.date_range('2020-01-01', '2024-01-01', freq='D')

    # Simulate strategy returns
    np.random.seed(42)
    daily_returns = np.random.normal(0.0008, 0.015, len(dates))  # ~20% annual return, 15% volatility

    # Add some market regime effects
    bear_market = (dates >= '2022-01-01') & (dates <= '2022-12-31')
    daily_returns[bear_market] += np.random.normal(-0.0005, 0.01, bear_market.sum())

    returns_series = pd.Series(daily_returns, index=dates)

    # Calculate comprehensive metrics
    def calculate_performance_metrics(returns):
        """Calculate comprehensive performance metrics"""

        # Basic metrics
        total_return = (1 + returns).prod() - 1
        annual_return = (1 + returns).resample('Y').apply(lambda x: (1 + x).prod() - 1)

        # Risk metrics
        volatility = returns.std() * np.sqrt(252)
        downside_deviation = returns[returns < 0].std() * np.sqrt(252)

        # Sharpe and Sortino ratios (assuming 2% risk-free rate)
        risk_free_rate = 0.02
        excess_returns = returns - risk_free_rate/252
        sharpe_ratio = (excess_returns.mean() / returns.std()) * np.sqrt(252)
        sortino_ratio = (excess_returns.mean() / downside_deviation) if downside_deviation > 0 else np.inf

        # Drawdown analysis
        cumulative_returns = (1 + returns).cumprod()
        running_max = cumulative_returns.expanding().max()
        drawdown = (cumulative_returns - running_max) / running_max
        max_drawdown = drawdown.min()

        # Calculate drawdown periods
        drawdown_periods = []
        in_drawdown = False
        start_date = None

        for date, dd in drawdown.items():
            if dd < 0 and not in_drawdown:
                in_drawdown = True
                start_date = date
            elif dd >= 0 and in_drawdown:
                in_drawdown = False
                if start_date:
                    drawdown_periods.append({
                        'start': start_date,
                        'end': date,
                        'duration': (date - start_date).days,
                        'depth': drawdown.loc[start_date:date].min()
                    })

        # VaR and CVaR (95% confidence)
        var_95 = np.percentile(returns, 5)
        cvar_95 = returns[returns <= var_95].mean()

        # Calmar ratio (annual return / max drawdown)
        calmar_ratio = (returns.mean() * 252) / abs(max_drawdown) if max_drawdown != 0 else np.inf

        # Beta and Alpha (vs benchmark - simulate SPY)
        benchmark_returns = np.random.normal(0.0005, 0.012, len(returns))
        benchmark_series = pd.Series(benchmark_returns, index=returns.index)

        covariance = np.cov(returns, benchmark_returns)[0, 1]
        benchmark_variance = np.var(benchmark_returns)
        beta = covariance / benchmark_variance if benchmark_variance > 0 else 0

        alpha = (returns.mean() - risk_free_rate/252) - beta * (benchmark_series.mean() - risk_free_rate/252)
        alpha_annualized = alpha * 252

        return {
            'Total Return': f"{total_return:.2%}",
            'Annualized Return': f"{returns.mean() * 252:.2%}",
            'Volatility': f"{volatility:.2%}",
            'Sharpe Ratio': f"{sharpe_ratio:.2f}",
            'Sortino Ratio': f"{sortino_ratio:.2f}",
            'Max Drawdown': f"{max_drawdown:.2%}",
            'Calmar Ratio': f"{calmar_ratio:.2f}",
            'VaR (95%)': f"{var_95:.2%}",
            'CVaR (95%)': f"{cvar_95:.2%}",
            'Beta': f"{beta:.2f}",
            'Alpha (Annualized)': f"{alpha_annualized:.2%}",
            'Worst Drawdown Period': max(drawdown_periods, key=lambda x: abs(x['depth']), default={})
        }

    # Calculate metrics
    metrics = calculate_performance_metrics(returns_series)

    return metrics, returns_series

# ============================================================================
# 4. ARCH - GARCH MODELS FOR VOLATILITY FORECASTING
# ============================================================================

"""
ARCH library provides GARCH models for volatility forecasting
Critical for options pricing and risk management
"""

def volatility_modeling_example():
    """GARCH volatility modeling example"""

    try:
        from arch import arch_model

        # Generate sample return data
        np.random.seed(42)
        n_obs = 1000

        # Simulate GARCH(1,1) process
        omega = 0.01
        alpha = 0.05
        beta = 0.90

        returns = []
        sigma2 = [omega / (1 - alpha - beta)]  # Unconditional variance

        for t in range(n_obs):
            # GARCH(1,1) variance equation
            if t > 0:
                sigma2_t = omega + alpha * (returns[t-1]**2) + beta * sigma2[t-1]
                sigma2.append(sigma2_t)
            else:
                sigma2_t = sigma2[0]

            # Generate return
            epsilon = np.random.normal(0, 1)
            return_t = np.sqrt(sigma2_t) * epsilon
            returns.append(return_t)

        returns_series = pd.Series(returns)

        # Fit GARCH model
        model = arch_model(returns_series, vol='Garch', p=1, q=1)
        fitted_model = model.fit(disp='off')

        # Forecast volatility
        forecast = fitted_model.forecast(horizon=5)

        # Extract results
        volatility_forecast = np.sqrt(forecast.variance.iloc[-1].values)

        return {
            'model_summary': str(fitted_model.summary()),
            'volatility_forecast': volatility_forecast,
            'conditional_volatility': fitted_model.conditional_volatility,
            'aic': fitted_model.aic,
            'bic': fitted_model.bic
        }

    except ImportError:
        print("ARCH library not available. Install with: pip install arch")
        return None

# ============================================================================
# 5. TA-LIB - TECHNICAL ANALYSIS LIBRARY
# ============================================================================

"""
TA-Lib provides 150+ technical indicators
C library with Python bindings for performance
Essential for technical analysis and signal generation
"""

def technical_analysis_example():
    """Technical analysis using TA-Lib concepts"""

    # Generate sample OHLCV data
    dates = pd.date_range('2023-01-01', periods=252, freq='D')

    # Simulate realistic price movement
    np.random.seed(42)
    returns = np.random.normal(0.001, 0.02, 252)
    prices = 100 * np.exp(np.cumsum(returns))

    # Create OHLC data
    opens = prices
    highs = prices * (1 + np.abs(np.random.normal(0, 0.01, 252)))
    lows = prices * (1 - np.abs(np.random.normal(0, 0.01, 252)))
    closes = prices + np.random.normal(0, 0.5, 252)
    volumes = np.random.randint(100000, 1000000, 252)

    ohlcv_df = pd.DataFrame({
        'Date': dates,
        'Open': opens,
        'High': highs,
        'Low': lows,
        'Close': closes,
        'Volume': volumes
    }).set_index('Date')

    # Calculate technical indicators (manual implementation)
    def calculate_sma(prices, window):
        """Simple Moving Average"""
        return prices.rolling(window=window).mean()

    def calculate_ema(prices, window):
        """Exponential Moving Average"""
        return prices.ewm(span=window).mean()

    def calculate_rsi(prices, window=14):
        """Relative Strength Index"""
        delta = prices.diff()
        gains = delta.where(delta > 0, 0)
        losses = -delta.where(delta < 0, 0)

        avg_gains = gains.rolling(window=window).mean()
        avg_losses = losses.rolling(window=window).mean()

        rs = avg_gains / avg_losses
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def calculate_bollinger_bands(prices, window=20, num_std=2):
        """Bollinger Bands"""
        sma = calculate_sma(prices, window)
        std = prices.rolling(window=window).std()

        upper_band = sma + (std * num_std)
        lower_band = sma - (std * num_std)

        return upper_band, sma, lower_band

    def calculate_macd(prices, fast=12, slow=26, signal=9):
        """MACD Indicator"""
        ema_fast = calculate_ema(prices, fast)
        ema_slow = calculate_ema(prices, slow)

        macd_line = ema_fast - ema_slow
        signal_line = calculate_ema(macd_line, signal)
        histogram = macd_line - signal_line

        return macd_line, signal_line, histogram

    # Calculate all indicators
    ohlcv_df['SMA_20'] = calculate_sma(ohlcv_df['Close'], 20)
    ohlcv_df['SMA_50'] = calculate_sma(ohlcv_df['Close'], 50)
    ohlcv_df['EMA_12'] = calculate_ema(ohlcv_df['Close'], 12)
    ohlcv_df['RSI'] = calculate_rsi(ohlcv_df['Close'])

    # Bollinger Bands
    bb_upper, bb_middle, bb_lower = calculate_bollinger_bands(ohlcv_df['Close'])
    ohlcv_df['BB_Upper'] = bb_upper
    ohlcv_df['BB_Middle'] = bb_middle
    ohlcv_df['BB_Lower'] = bb_lower

    # MACD
    macd, macd_signal, macd_hist = calculate_macd(ohlcv_df['Close'])
    ohlcv_df['MACD'] = macd
    ohlcv_df['MACD_Signal'] = macd_signal
    ohlcv_df['MACD_Histogram'] = macd_hist

    # Generate trading signals
    def generate_signals(df):
        """Generate trading signals based on technical indicators"""
        signals = pd.DataFrame(index=df.index)
        signals['Price'] = df['Close']
        signals['Signal'] = 0

        # Golden Cross strategy (SMA crossover)
        signals['SMA_Signal'] = np.where(
            df['SMA_20'] > df['SMA_50'], 1,
            np.where(df['SMA_20'] < df['SMA_50'], -1, 0)
        )

        # RSI signals
        signals['RSI_Signal'] = np.where(
            df['RSI'] < 30, 1,  # Oversold - Buy
            np.where(df['RSI'] > 70, -1, 0)  # Overbought - Sell
        )

        # Bollinger Band signals
        signals['BB_Signal'] = np.where(
            df['Close'] < df['BB_Lower'], 1,  # Price below lower band - Buy
            np.where(df['Close'] > df['BB_Upper'], -1, 0)  # Price above upper band - Sell
        )

        # MACD signals
        signals['MACD_Signal'] = np.where(
            (df['MACD'] > df['MACD_Signal']) &
            (df['MACD'].shift(1) <= df['MACD_Signal'].shift(1)), 1,  # MACD crosses above signal
            np.where(
                (df['MACD'] < df['MACD_Signal']) &
                (df['MACD'].shift(1) >= df['MACD_Signal'].shift(1)), -1, 0  # MACD crosses below signal
            )
        )

        # Composite signal (majority vote)
        signal_columns = ['SMA_Signal', 'RSI_Signal', 'BB_Signal', 'MACD_Signal']
        signals['Composite_Signal'] = signals[signal_columns].sum(axis=1)
        signals['Final_Signal'] = np.where(
            signals['Composite_Signal'] >= 2, 1,
            np.where(signals['Composite_Signal'] <= -2, -1, 0)
        )

        return signals

    # Generate signals
    signals = generate_signals(ohlcv_df)

    return ohlcv_df, signals

# ============================================================================
# 6. ALPHA LENS - FACTOR ANALYSIS
# ============================================================================

"""
Alphalens analyzes predictive alpha factors
Essential for quantitative research and factor model development
"""

def factor_analysis_example():
    """Factor analysis example using Alphalens concepts"""

    # Generate sample factor data
    dates = pd.date_range('2023-01-01', periods=252, freq='D')
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN']

    # Create factor data
    factor_data = []
    return_data = []

    np.random.seed(42)

    for date in dates:
        for symbol in symbols:
            # Generate factor values (e.g., momentum, mean reversion, etc.)
            momentum_factor = np.random.normal(0, 1)
            value_factor = np.random.normal(0, 1)
            quality_factor = np.random.normal(0, 1)

            # Generate forward returns (what we're trying to predict)
            # Add some correlation with factors
            forward_return = (
                0.02 * momentum_factor +
                0.015 * value_factor +
                0.01 * quality_factor +
                np.random.normal(0, 0.05)
            )

            factor_data.append({
                'date': date,
                'symbol': symbol,
                'momentum': momentum_factor,
                'value': value_factor,
                'quality': quality_factor
            })

            return_data.append({
                'date': date,
                'symbol': symbol,
                'forward_return_1d': forward_return,
                'forward_return_5d': forward_return * 5 + np.random.normal(0, 0.02)
            })

    factor_df = pd.DataFrame(factor_data)
    return_df = pd.DataFrame(return_data)

    # Merge factor and return data
    analysis_df = factor_df.merge(return_df, on=['date', 'symbol'])

    # Factor analysis functions
    def calculate_factor_returns(df, factor_col, return_col):
        """Calculate factor returns using quintile portfolios"""

        results = []

        for date in df['date'].unique():
            day_data = df[df['date'] == date].copy()

            # Create quintile portfolios based on factor values
            day_data['quintile'] = pd.qcut(day_data[factor_col], 5, labels=[1, 2, 3, 4, 5])

            # Calculate quintile returns
            quintile_returns = day_data.groupby('quintile')[return_col].mean()

            for quintile, ret in quintile_returns.items():
                results.append({
                    'date': date,
                    'quintile': quintile,
                    'return': ret
                })

        return pd.DataFrame(results)

    def calculate_information_coefficient(df, factor_col, return_col):
        """Calculate Information Coefficient (IC) - factor predictive power"""

        ic_results = []

        for date in df['date'].unique():
            day_data = df[df['date'] == date]

            # Calculate Spearman correlation between factor and forward returns
            if len(day_data) > 1:
                ic = day_data[factor_col].corr(day_data[return_col], method='spearman')
                ic_results.append({
                    'date': date,
                    'ic': ic
                })

        ic_df = pd.DataFrame(ic_results)

        return {
            'mean_ic': ic_df['ic'].mean(),
            'ic_std': ic_df['ic'].std(),
            'ic_ir': ic_df['ic'].mean() / ic_df['ic'].std() if ic_df['ic'].std() > 0 else 0,
            'ic_series': ic_df
        }

    # Analyze each factor
    factors = ['momentum', 'value', 'quality']
    factor_analysis_results = {}

    for factor in factors:
        # Calculate factor returns
        factor_returns = calculate_factor_returns(analysis_df, factor, 'forward_return_1d')

        # Calculate IC statistics
        ic_stats = calculate_information_coefficient(analysis_df, factor, 'forward_return_1d')

        # Calculate long-short portfolio returns (Q5 - Q1)
        pivot_returns = factor_returns.pivot(index='date', columns='quintile', values='return')
        long_short_returns = pivot_returns[5] - pivot_returns[1]

        factor_analysis_results[factor] = {
            'quintile_returns': factor_returns,
            'ic_stats': ic_stats,
            'long_short_returns': long_short_returns,
            'long_short_sharpe': long_short_returns.mean() / long_short_returns.std() * np.sqrt(252)
        }

    return factor_analysis_results

# ============================================================================
# 7. USAGE EXAMPLES AND RESULTS
# ============================================================================

if __name__ == "__main__":
    print("=== ADVANCED TRADING LIBRARIES EXAMPLES ===\n")

    # QuantLib example
    print("1. QuantLib Options Pricing:")
    quantlib_results = quantlib_examples()
    if quantlib_results:
        for key, value in quantlib_results.items():
            print(f"   {key}: {value:.4f}")
    print()

    # Portfolio analysis
    print("2. Portfolio Performance Analysis:")
    metrics, returns = portfolio_analysis_example()
    for key, value in metrics.items():
        if key != 'Worst Drawdown Period':
            print(f"   {key}: {value}")
    print()

    # Volatility modeling
    print("3. GARCH Volatility Modeling:")
    vol_results = volatility_modeling_example()
    if vol_results:
        print(f"   5-day volatility forecast: {vol_results['volatility_forecast']}")
        print(f"   Model AIC: {vol_results['aic']:.2f}")
    print()

    # Technical analysis
    print("4. Technical Analysis:")
    ohlcv_data, trading_signals = technical_analysis_example()
    recent_signals = trading_signals.tail(5)[['Price', 'RSI_Signal', 'MACD_Signal', 'Final_Signal']]
    print("   Recent trading signals:")
    print(recent_signals.to_string())
    print()

    # Factor analysis
    print("5. Factor Analysis:")
    factor_results = factor_analysis_example()
    for factor, results in factor_results.items():
        ic_mean = results['ic_stats']['mean_ic']
        sharpe = results['long_short_sharpe']
        print(f"   {factor.title()} Factor - IC: {ic_mean:.3f}, L/S Sharpe: {sharpe:.2f}")

    print("\n=== SUMMARY ===")
    print("""
    Key Advanced Libraries for Quantitative Trading:
    
    1. QuantLib - Derivatives pricing, yield curves, risk management
    2. Zipline - Backtesting framework with realistic market simulation
    3. PyFolio - Portfolio performance analysis and risk metrics
    4. ARCH - GARCH models for volatility forecasting
    5. TA-Lib - 150+ technical indicators with C performance
    6. Alphalens - Factor analysis and alpha research
    7. Backtrader - Alternative backtesting framework
    8. PyAlgoTrade - Event-driven backtesting
    9. CCXT - Cryptocurrency exchange connectivity
    10. Interactive Brokers API - Real broker connectivity
    
    Installation commands:
    pip install QuantLib-Python zipline-reloaded pyfolio arch ta-lib alphalens backtrader pyalgotrade ccxt ibapi
    
    Note: Some libraries require additional system dependencies (especially TA-Lib)
    """)

"""
Next Steps for C++ Developers:

1. Performance Considerations:
   - Python with NumPy/Pandas can be surprisingly fast for many tasks
   - Use Cython or Numba for performance-critical sections
   - Consider C++ extensions for ultra-low latency components

2. Integration Strategies:
   - Use Python for research, backtesting, and analysis
   - Implement production trading engines in C++ when needed
   - Use Python for monitoring and risk management dashboards

3. Learning Path:
   - Start with data analysis using Pandas/NumPy
   - Move to strategy development with Zipline
   - Add real-time components with asyncio
   - Integrate with existing C++ systems via APIs or shared libraries
"""
