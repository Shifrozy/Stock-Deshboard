# stock_dashboard.py

import streamlit as st
import yfinance as yf
import pandas as pd
import time
import plotly.graph_objs as go

st.set_page_config(layout="wide")

st.title("📈 Real-Time Stock Dashboard")

# Sidebar input
ticker_symbol = st.sidebar.text_input("Enter Stock Symbol (e.g., AAPL, TSLA, MSFT):", "AAPL")

# Fetch live data using yfinance
@st.cache_data(ttl=60)
def get_stock_data(symbol, period="1d", interval="1m"):
    stock = yf.Ticker(symbol)
    data = stock.history(period=period, interval=interval)
    return data

# Display latest price
data = get_stock_data(ticker_symbol)
if not data.empty:
    latest_price = data["Close"].iloc[-1]
    st.metric(label=f"{ticker_symbol} Latest Price", value=f"${latest_price:.2f}")

    # Chart
    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data["Open"],
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        name="Candlestick"
    ))
    fig.update_layout(title=f"{ticker_symbol} Intraday Prices", xaxis_rangeslider_visible=False)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.error("No data found for this symbol. Try another one.")