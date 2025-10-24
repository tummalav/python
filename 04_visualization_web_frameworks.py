"""
Python Visualization and Web Frameworks for Trading Applications
Dashboards, Charts, and Real-time Trading Interfaces
"""

import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st
from flask import Flask, jsonify, request
from fastapi import FastAPI, WebSocket
import asyncio
import json

# ============================================================================
# 1. MATPLOTLIB - BASIC PLOTTING (LIKE GNUPLOT BUT PROGRAMMATIC)
# ============================================================================

"""
Matplotlib is the foundational plotting library in Python
Similar to creating charts programmatically vs manual Excel charts
"""

def create_basic_trading_charts():
    """Create basic trading charts using matplotlib"""

    # Generate sample price data
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    prices = 100 + np.cumsum(np.random.randn(100) * 0.5)
    volume = np.random.randint(1000, 10000, 100)

    # Create figure with subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), height_ratios=[3, 1])

    # Price chart
    ax1.plot(dates, prices, linewidth=2, label='Price')
    ax1.set_title('Stock Price Over Time')
    ax1.set_ylabel('Price ($)')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Volume chart
    ax2.bar(dates, volume, alpha=0.7, color='orange', width=0.8)
    ax2.set_title('Trading Volume')
    ax2.set_ylabel('Volume')
    ax2.set_xlabel('Date')
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('basic_trading_chart.png', dpi=300, bbox_inches='tight')
    plt.show()

def create_candlestick_chart():
    """Create OHLC candlestick chart"""

    # Generate OHLC data
    dates = pd.date_range('2024-01-01', periods=50, freq='D')
    opens = 100 + np.cumsum(np.random.randn(50) * 0.3)

    ohlc_data = []
    for i, open_price in enumerate(opens):
        high = open_price + np.random.uniform(0, 3)
        low = open_price - np.random.uniform(0, 3)
        close = open_price + np.random.uniform(-2, 2)
        ohlc_data.append([open_price, high, low, close])

    ohlc_df = pd.DataFrame(ohlc_data, columns=['Open', 'High', 'Low', 'Close'], index=dates)

    # Create candlestick plot
    fig, ax = plt.subplots(figsize=(14, 8))

    for i, (date, row) in enumerate(ohlc_df.iterrows()):
        color = 'green' if row['Close'] > row['Open'] else 'red'

        # Draw high-low line
        ax.plot([i, i], [row['Low'], row['High']], color='black', linewidth=1)

        # Draw open-close rectangle
        height = abs(row['Close'] - row['Open'])
        bottom = min(row['Open'], row['Close'])
        ax.add_patch(plt.Rectangle((i-0.3, bottom), 0.6, height,
                                  facecolor=color, alpha=0.7))

    ax.set_title('Candlestick Chart')
    ax.set_ylabel('Price ($)')
    ax.set_xlabel('Days')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('candlestick_chart.png', dpi=300, bbox_inches='tight')
    plt.show()

# ============================================================================
# 2. PLOTLY - INTERACTIVE CHARTS (MODERN WEB-BASED VISUALIZATION)
# ============================================================================

"""
Plotly creates interactive web-based charts
Much more modern than matplotlib, similar to D3.js but easier
Perfect for trading dashboards and real-time data
"""

def create_interactive_trading_dashboard():
    """Create interactive trading dashboard with Plotly"""

    # Generate sample data
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    symbols = ['AAPL', 'MSFT', 'GOOGL']

    # Create price data for multiple symbols
    price_data = {}
    for symbol in symbols:
        base_price = np.random.uniform(100, 300)
        prices = base_price + np.cumsum(np.random.randn(100) * 2)
        price_data[symbol] = prices

    price_df = pd.DataFrame(price_data, index=dates)

    # Create subplots
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=('Price Trends', 'Daily Returns',
                       'Volume Analysis', 'Correlation Heatmap',
                       'Portfolio Allocation', 'Risk Metrics'),
        specs=[[{"secondary_y": True}, {"type": "scatter"}],
               [{"type": "bar"}, {"type": "heatmap"}],
               [{"type": "pie"}, {"type": "bar"}]]
    )

    # Price trends
    for symbol in symbols:
        fig.add_trace(
            go.Scatter(x=dates, y=price_df[symbol], name=symbol, mode='lines'),
            row=1, col=1
        )

    # Daily returns
    returns = price_df.pct_change().dropna()
    for symbol in symbols:
        fig.add_trace(
            go.Scatter(x=dates[1:], y=returns[symbol], name=f'{symbol} Returns',
                      mode='markers', marker=dict(size=4)),
            row=1, col=2
        )

    # Volume analysis (simulated)
    volume_data = {symbol: np.random.randint(1000, 10000, 100) for symbol in symbols}
    volume_df = pd.DataFrame(volume_data, index=dates)

    for symbol in symbols:
        fig.add_trace(
            go.Bar(x=dates[-10:], y=volume_df[symbol][-10:], name=f'{symbol} Volume'),
            row=2, col=1
        )

    # Correlation heatmap
    correlation_matrix = returns.corr()
    fig.add_trace(
        go.Heatmap(z=correlation_matrix.values,
                  x=correlation_matrix.columns,
                  y=correlation_matrix.index,
                  colorscale='RdBu',
                  zmid=0),
        row=2, col=2
    )

    # Portfolio allocation
    portfolio_weights = [0.4, 0.35, 0.25]
    fig.add_trace(
        go.Pie(labels=symbols, values=portfolio_weights, name="Portfolio"),
        row=3, col=1
    )

    # Risk metrics
    volatilities = returns.std() * np.sqrt(252)  # Annualized volatility
    fig.add_trace(
        go.Bar(x=symbols, y=volatilities, name="Volatility"),
        row=3, col=2
    )

    # Update layout
    fig.update_layout(
        title="Interactive Trading Dashboard",
        height=1200,
        showlegend=True,
        template="plotly_white"
    )

    # Save as HTML (can be opened in browser)
    fig.write_html("interactive_trading_dashboard.html")
    fig.show()

def create_real_time_chart():
    """Create real-time updating chart simulation"""

    # This would typically connect to a real data stream
    # Here we simulate real-time data

    fig = go.Figure()

    # Initial data
    x_data = []
    y_data = []

    # Add initial trace
    fig.add_trace(go.Scatter(x=x_data, y=y_data, mode='lines+markers', name='Live Price'))

    fig.update_layout(
        title="Real-time Price Feed",
        xaxis_title="Time",
        yaxis_title="Price",
        template="plotly_dark"
    )

    # In a real application, you would update this with WebSocket data
    # fig.show() and use fig.add_trace() to update data

    return fig

# ============================================================================
# 3. SEABORN - STATISTICAL VISUALIZATION
# ============================================================================

"""
Seaborn is built on matplotlib but provides higher-level statistical plots
Perfect for analyzing trading patterns and relationships
"""

def analyze_trading_patterns():
    """Analyze trading patterns using seaborn"""

    # Generate sample trading data
    np.random.seed(42)

    trades_data = []
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'AMZN']

    for _ in range(1000):
        symbol = np.random.choice(symbols)
        hour = np.random.randint(9, 16)  # Trading hours
        day_of_week = np.random.randint(0, 5)  # Monday to Friday

        # Price bias based on time and symbol
        base_price = {'AAPL': 150, 'MSFT': 300, 'GOOGL': 2500, 'TSLA': 200, 'AMZN': 3200}[symbol]
        price_variance = base_price * 0.02 * np.random.randn()

        trade = {
            'symbol': symbol,
            'price': base_price + price_variance,
            'volume': np.random.randint(100, 2000),
            'hour': hour,
            'day_of_week': day_of_week,
            'side': np.random.choice(['BUY', 'SELL']),
            'trade_size': np.random.choice(['Small', 'Medium', 'Large'], p=[0.6, 0.3, 0.1])
        }
        trades_data.append(trade)

    trades_df = pd.DataFrame(trades_data)

    # Create multiple statistical plots
    plt.figure(figsize=(20, 15))

    # 1. Volume distribution by symbol
    plt.subplot(3, 3, 1)
    sns.boxplot(data=trades_df, x='symbol', y='volume')
    plt.title('Volume Distribution by Symbol')
    plt.xticks(rotation=45)

    # 2. Trading activity by hour
    plt.subplot(3, 3, 2)
    sns.countplot(data=trades_df, x='hour')
    plt.title('Trading Activity by Hour')

    # 3. Price vs Volume correlation
    plt.subplot(3, 3, 3)
    sns.scatterplot(data=trades_df, x='volume', y='price', hue='symbol', alpha=0.6)
    plt.title('Price vs Volume')

    # 4. Heatmap of trading activity
    pivot_data = trades_df.pivot_table(values='volume', index='hour',
                                      columns='day_of_week', aggfunc='mean')
    plt.subplot(3, 3, 4)
    sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd')
    plt.title('Average Volume by Hour and Day')

    # 5. Distribution of trade sizes
    plt.subplot(3, 3, 5)
    sns.countplot(data=trades_df, x='trade_size', hue='side')
    plt.title('Trade Size Distribution by Side')

    # 6. Price distribution by symbol
    plt.subplot(3, 3, 6)
    sns.violinplot(data=trades_df, x='symbol', y='price')
    plt.title('Price Distribution by Symbol')
    plt.xticks(rotation=45)

    # 7. Correlation heatmap
    numeric_cols = ['price', 'volume', 'hour', 'day_of_week']
    correlation_matrix = trades_df[numeric_cols].corr()
    plt.subplot(3, 3, 7)
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
    plt.title('Feature Correlations')

    # 8. Trading volume over time simulation
    plt.subplot(3, 3, 8)
    hourly_volume = trades_df.groupby('hour')['volume'].sum()
    sns.barplot(x=hourly_volume.index, y=hourly_volume.values)
    plt.title('Total Volume by Hour')

    # 9. Side distribution by symbol
    plt.subplot(3, 3, 9)
    side_counts = trades_df.groupby(['symbol', 'side']).size().unstack()
    side_counts.plot(kind='bar', stacked=True)
    plt.title('Buy/Sell Distribution by Symbol')
    plt.xticks(rotation=45)
    plt.legend(title='Side')

    plt.tight_layout()
    plt.savefig('trading_patterns_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

# ============================================================================
# 4. STREAMLIT - RAPID WEB APP DEVELOPMENT
# ============================================================================

"""
Streamlit creates web apps with pure Python code
Perfect for quick trading dashboards and prototypes
No HTML/CSS/JavaScript knowledge needed
"""

def create_streamlit_trading_app():
    """
    Save this as a separate file (streamlit_trading_app.py) and run:
    streamlit run streamlit_trading_app.py
    """

    streamlit_app_code = '''
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(page_title="Trading Dashboard", layout="wide")

# Title
st.title("🚀 Trading Dashboard")

# Sidebar for controls
st.sidebar.header("Controls")
symbols = st.sidebar.multiselect(
    "Select Symbols",
    ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN"],
    default=["AAPL", "MSFT"]
)

time_period = st.sidebar.selectbox(
    "Time Period",
    ["1D", "1W", "1M", "3M", "1Y"],
    index=2
)

# Generate sample data based on selections
@st.cache_data
def load_market_data(symbols, period):
    """Load or generate market data"""
    periods_map = {"1D": 1, "1W": 7, "1M": 30, "3M": 90, "1Y": 365}
    days = periods_map[period]
    
    dates = pd.date_range(end=datetime.now(), periods=days, freq="D")
    
    data = {}
    for symbol in symbols:
        base_price = np.random.uniform(100, 300)
        prices = base_price + np.cumsum(np.random.randn(days) * 2)
        data[symbol] = prices
    
    return pd.DataFrame(data, index=dates)

# Load data
if symbols:
    data = load_market_data(symbols, time_period)
    
    # Main metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Portfolio Value", "$1,234,567", "2.3%")
    
    with col2:
        st.metric("Daily P&L", "$12,345", "1.2%")
    
    with col3:
        st.metric("Active Positions", "15", "2")
    
    with col4:
        st.metric("Cash Available", "$234,567", "-5.6%")
    
    # Price charts
    st.subheader("Price Trends")
    
    fig = go.Figure()
    for symbol in symbols:
        fig.add_trace(go.Scatter(
            x=data.index,
            y=data[symbol],
            mode='lines',
            name=symbol
        ))
    
    fig.update_layout(
        title="Stock Prices Over Time",
        xaxis_title="Date",
        yaxis_title="Price ($)",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Two columns for additional charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Daily Returns")
        returns = data.pct_change().dropna()
        
        fig_returns = go.Figure()
        for symbol in symbols:
            fig_returns.add_trace(go.Histogram(
                x=returns[symbol],
                name=symbol,
                opacity=0.7
            ))
        
        fig_returns.update_layout(
            title="Return Distribution",
            xaxis_title="Daily Return",
            yaxis_title="Frequency",
            barmode='overlay'
        )
        
        st.plotly_chart(fig_returns, use_container_width=True)
    
    with col2:
        st.subheader("Correlation Matrix")
        corr_matrix = data.corr()
        
        fig_corr = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.index,
            colorscale='RdBu',
            zmid=0
        ))
        
        fig_corr.update_layout(title="Symbol Correlations")
        st.plotly_chart(fig_corr, use_container_width=True)
    
    # Data table
    st.subheader("Recent Data")
    st.dataframe(data.tail(10))
    
    # Real-time updates (simulate)
    if st.checkbox("Enable Real-time Updates"):
        placeholder = st.empty()
        
        while True:
            # Simulate new data point
            new_price = data.iloc[-1] * (1 + np.random.randn(len(symbols)) * 0.01)
            
            with placeholder.container():
                st.write("Last Update:", datetime.now().strftime("%H:%M:%S"))
                
                cols = st.columns(len(symbols))
                for i, symbol in enumerate(symbols):
                    with cols[i]:
                        change = (new_price[symbol] - data[symbol].iloc[-1]) / data[symbol].iloc[-1] * 100
                        st.metric(
                            symbol,
                            f"${new_price[symbol]:.2f}",
                            f"{change:+.2f}%"
                        )
            
            # Wait 1 second before next update
            import time
            time.sleep(1)

else:
    st.warning("Please select at least one symbol to display data.")

# Sidebar - Trading controls
st.sidebar.header("Quick Trade")
trade_symbol = st.sidebar.selectbox("Symbol", symbols if symbols else ["AAPL"])
trade_quantity = st.sidebar.number_input("Quantity", min_value=1, value=100)
trade_side = st.sidebar.radio("Side", ["BUY", "SELL"])

if st.sidebar.button("Execute Trade"):
    st.sidebar.success(f"✅ {trade_side} {trade_quantity} {trade_symbol}")
'''

    # Save the Streamlit app to a file
    with open('/Users/haritha/github_repos/python/streamlit_trading_app.py', 'w') as f:
        f.write(streamlit_app_code)

    print("Streamlit app saved to streamlit_trading_app.py")
    print("Run with: streamlit run streamlit_trading_app.py")

# ============================================================================
# 5. FLASK - REST API FOR TRADING BACKEND
# ============================================================================

"""
Flask creates REST APIs for trading backends
Similar to creating HTTP endpoints in C++ with libraries like crow or pistache
"""

def create_flask_trading_api():
    """Create a Flask REST API for trading operations"""

    app = Flask(__name__)

    # Simulate trading data storage
    positions = {
        "AAPL": {"quantity": 1000, "avg_price": 150.0},
        "MSFT": {"quantity": 500, "avg_price": 300.0}
    }

    orders = []

    @app.route('/api/positions', methods=['GET'])
    def get_positions():
        """Get current positions"""
        return jsonify(positions)

    @app.route('/api/positions/<symbol>', methods=['GET'])
    def get_position(symbol):
        """Get position for specific symbol"""
        if symbol in positions:
            return jsonify({symbol: positions[symbol]})
        else:
            return jsonify({"error": "Symbol not found"}), 404

    @app.route('/api/orders', methods=['POST'])
    def place_order():
        """Place a new order"""
        order_data = request.get_json()

        # Validate order
        required_fields = ['symbol', 'quantity', 'side', 'price']
        if not all(field in order_data for field in required_fields):
            return jsonify({"error": "Missing required fields"}), 400

        # Create order
        order = {
            "id": len(orders) + 1,
            "symbol": order_data['symbol'],
            "quantity": order_data['quantity'],
            "side": order_data['side'],
            "price": order_data['price'],
            "status": "PENDING",
            "timestamp": datetime.now().isoformat()
        }

        orders.append(order)

        # Update positions (simplified)
        symbol = order['symbol']
        if symbol not in positions:
            positions[symbol] = {"quantity": 0, "avg_price": 0}

        if order['side'] == 'BUY':
            old_qty = positions[symbol]['quantity']
            old_price = positions[symbol]['avg_price']
            new_qty = old_qty + order['quantity']
            new_avg_price = (old_qty * old_price + order['quantity'] * order['price']) / new_qty

            positions[symbol] = {"quantity": new_qty, "avg_price": new_avg_price}
        else:  # SELL
            positions[symbol]['quantity'] -= order['quantity']

        order['status'] = 'FILLED'

        return jsonify(order), 201

    @app.route('/api/orders', methods=['GET'])
    def get_orders():
        """Get all orders"""
        return jsonify(orders)

    @app.route('/api/market-data/<symbol>', methods=['GET'])
    def get_market_data(symbol):
        """Get current market data for symbol"""
        # Simulate market data
        base_prices = {"AAPL": 150, "MSFT": 300, "GOOGL": 2500}
        base_price = base_prices.get(symbol, 100)

        current_price = base_price * (1 + np.random.uniform(-0.02, 0.02))

        return jsonify({
            "symbol": symbol,
            "bid": current_price - 0.05,
            "ask": current_price + 0.05,
            "last": current_price,
            "volume": np.random.randint(100000, 1000000),
            "timestamp": datetime.now().isoformat()
        })

    # Save the Flask app code
    flask_code = '''
from flask import Flask, jsonify, request
import numpy as np
from datetime import datetime

app = Flask(__name__)

# Your Flask routes here...
# (Copy the routes from above)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
'''

    with open('/Users/haritha/github_repos/python/flask_trading_api.py', 'w') as f:
        f.write(flask_code)

    return app

# ============================================================================
# 6. FASTAPI - MODERN ASYNC API FRAMEWORK
# ============================================================================

"""
FastAPI is a modern, fast API framework with automatic documentation
Better performance than Flask, with built-in WebSocket support
"""

def create_fastapi_trading_api():
    """Create FastAPI trading API with WebSocket support"""

    fastapi_code = '''
from fastapi import FastAPI, WebSocket, HTTPException
from pydantic import BaseModel
from typing import Dict, List
import asyncio
import json
from datetime import datetime
import numpy as np

app = FastAPI(title="Trading API", version="1.0.0")

# Pydantic models for request/response validation
class Order(BaseModel):
    symbol: str
    quantity: int
    side: str  # BUY or SELL
    price: float
    order_type: str = "MARKET"

class Position(BaseModel):
    symbol: str
    quantity: int
    avg_price: float

# In-memory storage (use database in production)
positions: Dict[str, Position] = {}
orders: List[Order] = []

@app.get("/")
async def root():
    return {"message": "Trading API is running"}

@app.get("/positions", response_model=List[Position])
async def get_positions():
    return list(positions.values())

@app.post("/orders", response_model=dict)
async def place_order(order: Order):
    # Validate order
    if order.side not in ["BUY", "SELL"]:
        raise HTTPException(status_code=400, detail="Invalid side")
    
    if order.quantity <= 0:
        raise HTTPException(status_code=400, detail="Invalid quantity")
    
    # Process order (simplified)
    orders.append(order)
    
    # Update positions
    if order.symbol not in positions:
        positions[order.symbol] = Position(
            symbol=order.symbol,
            quantity=0,
            avg_price=0
        )
    
    pos = positions[order.symbol]
    
    if order.side == "BUY":
        new_quantity = pos.quantity + order.quantity
        if pos.quantity > 0:
            new_avg_price = (pos.quantity * pos.avg_price + order.quantity * order.price) / new_quantity
        else:
            new_avg_price = order.price
        
        positions[order.symbol] = Position(
            symbol=order.symbol,
            quantity=new_quantity,
            avg_price=new_avg_price
        )
    else:  # SELL
        positions[order.symbol].quantity -= order.quantity
    
    return {
        "status": "FILLED",
        "order_id": len(orders),
        "timestamp": datetime.now().isoformat()
    }

@app.websocket("/ws/market-data")
async def websocket_market_data(websocket: WebSocket):
    await websocket.accept()
    
    symbols = ["AAPL", "MSFT", "GOOGL", "TSLA"]
    base_prices = {"AAPL": 150, "MSFT": 300, "GOOGL": 2500, "TSLA": 200}
    
    try:
        while True:
            # Generate market data for all symbols
            market_data = {}
            
            for symbol in symbols:
                base_price = base_prices[symbol]
                current_price = base_price * (1 + np.random.uniform(-0.005, 0.005))
                
                market_data[symbol] = {
                    "bid": round(current_price - 0.05, 2),
                    "ask": round(current_price + 0.05, 2),
                    "last": round(current_price, 2),
                    "volume": np.random.randint(1000, 10000),
                    "timestamp": datetime.now().isoformat()
                }
                
                base_prices[symbol] = current_price  # Update for next iteration
            
            # Send data to client
            await websocket.send_text(json.dumps(market_data))
            
            # Wait before next update
            await asyncio.sleep(1)
            
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        await websocket.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''

    with open('/Users/haritha/github_repos/python/fastapi_trading_api.py', 'w') as f:
        f.write(fastapi_code)

    print("FastAPI app saved to fastapi_trading_api.py")
    print("Run with: uvicorn fastapi_trading_api:app --reload")

# ============================================================================
# 7. WEBSOCKET CLIENT FOR REAL-TIME DATA
# ============================================================================

def create_websocket_client():
    """Create WebSocket client for real-time market data"""

    client_code = '''
import asyncio
import websockets
import json
from datetime import datetime

async def market_data_client():
    """Connect to market data WebSocket and process updates"""
    
    uri = "ws://localhost:8000/ws/market-data"
    
    try:
        async with websockets.connect(uri) as websocket:
            print("Connected to market data feed")
            
            while True:
                # Receive market data
                message = await websocket.recv()
                data = json.loads(message)
                
                # Process market data
                print(f"\\n=== Market Update {datetime.now().strftime('%H:%M:%S')} ===")
                for symbol, quote in data.items():
                    bid_ask_spread = quote['ask'] - quote['bid']
                    print(f"{symbol}: ${quote['last']:.2f} "
                          f"(Bid: ${quote['bid']:.2f}, Ask: ${quote['ask']:.2f}, "
                          f"Spread: ${bid_ask_spread:.2f})")
                
    except websockets.exceptions.ConnectionClosed:
        print("Connection closed")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(market_data_client())
'''

    with open('/Users/haritha/github_repos/python/websocket_client.py', 'w') as f:
        f.write(client_code)

    print("WebSocket client saved to websocket_client.py")

# ============================================================================
# 8. USAGE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    print("Creating visualization examples...")

    # Create basic charts
    # create_basic_trading_charts()
    # create_candlestick_chart()

    # Create interactive dashboard
    # create_interactive_trading_dashboard()

    # Analyze trading patterns
    # analyze_trading_patterns()

    # Create web applications
    create_streamlit_trading_app()
    create_fastapi_trading_api()
    create_websocket_client()

    print("All visualization and web framework examples created!")
    print("""
    To run the applications:
    
    1. Streamlit Dashboard:
       pip install streamlit
       streamlit run streamlit_trading_app.py
    
    2. FastAPI Backend:
       pip install fastapi uvicorn
       uvicorn fastapi_trading_api:app --reload
       
    3. WebSocket Client:
       pip install websockets
       python websocket_client.py
    
    4. View API documentation:
       http://localhost:8000/docs (FastAPI auto-generates this)
    """)

"""
Key Visualization & Web Libraries for Trading:

1. Matplotlib - Basic plotting, static charts, publication-quality figures
2. Plotly - Interactive web-based charts, real-time updates, dashboards  
3. Seaborn - Statistical visualization, pattern analysis
4. Streamlit - Rapid prototyping of trading dashboards
5. Flask - Traditional REST APIs, simple web backends
6. FastAPI - Modern async APIs, WebSocket support, auto documentation
7. WebSockets - Real-time data streaming

Next: Advanced trading-specific libraries and deployment strategies.
"""
