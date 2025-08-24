# --- Patch for pandas_ta NaN import issue ---
import sys
import os

pta_squeeze_path = os.path.join(
    sys.prefix, "Lib", "site-packages", "pandas_ta", "momentum", "squeeze_pro.py"
)
if os.path.exists(pta_squeeze_path):
    with open(pta_squeeze_path, "r", encoding="utf-8") as f:
        content = f.read()
    if "from numpy import NaN as npNaN" in content:
        content = content.replace(
            "from numpy import NaN as npNaN",
            "import numpy as np\nnpNaN = np.nan"
        )
        with open(pta_squeeze_path, "w", encoding="utf-8") as f:
            f.write(content)
# --- End patch ---

# ...existing code...
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import datetime
import ta
from pages.Utils.plotly_figure import plotly_table
# ...rest of your code...
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import datetime
import ta
from pages.Utils.plotly_figure import plotly_table

# setting page config
st.set_page_config(
    page_title="Stock Analysis",
    page_icon="page_with_curl",
    layout="wide",
)

st.title("Stock Anaysis")

col1, col2, col3 = st.columns(3)

today = datetime.date.today()

with col1:
    ticker = st.text_input("Stock Ticker", "TSLA")

with col2:
    start_date = st.date_input("Choose Start Date", datetime.date(today.year - 1, today.month, today.day))

with col3:
    end_date = st.date_input("Choose End Date", datetime.date(today.year, today.month, today.day))

st.subheader(ticker)

stock = yf.Ticker(ticker)

st.write(stock.info['longBusinessSummary'])
st.write(stock.info['sector'])
st.write(stock.info['fullTimeEmployees'])
st.write(stock.info['website'])

col1, col2 = st.columns(2)

with col1:
    df = pd.DataFrame(index=["Market Cap", "Beta", "EPS", "PE Ratio"])
    df[''] = [
        stock.info.get('marketCap', None),
        stock.info.get('beta', None),
        stock.info.get('trailingEps', None),
        stock.info.get('trailingPE', None)
    ]
    fig_df = plotly_table(df)
    st.plotly_chart(fig_df, use_container_width=True)

# ...existing code...
with col2:
    df = pd.DataFrame(index=["Quick Ratio", "Revenue per share", "Profit Margins",
                             "Debt to Equity", "Return on Equity"])
    df[''] = [
        stock.info.get('quickRatio', None),
        stock.info.get('revenuePerShare', None),
        stock.info.get('profitMargins', None),
        stock.info.get('debtToEquity', None),
        stock.info.get('returnOnEquity', None)
    ]
    fig_df = plotly_table(df)
    st.plotly_chart(fig_df, use_container_width=True)
# ...existing code...

data = yf.download(ticker, start=start_date, end=end_date)

col1, col2, col3 = st.columns(3)
daily_change = data['Close'].iloc[-1] - data['Close'].iloc[-2]
col1.metric("Daily Change", str(round(data['Close'].iloc[-1], 2)), str(round(daily_change, 2)))

last_10_df = data.tail(10).sort_index(ascending=False).round(3)
fig_df = plotly_table(last_10_df)

st.write('##### Historical Data (Last 10 days)')
st.plotly_chart(fig_df, use_container_width=True)

# add button also candle and RSI

# ...existing code...

# Add button for Candle and RSI
if st.button("Show Candle & RSI"):
    st.subheader("Candlestick Chart")
    candle_fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close']
    )])
    candle_fig.update_layout(xaxis_rangeslider_visible=False)
    st.plotly_chart(candle_fig, use_container_width=True)

    st.subheader("Relative Strength Index (RSI)")
    # Calculate RSI using ta library
    rsi = ta.momentum.RSIIndicator(data['Close']).rsi()
    rsi_fig = go.Figure()
    rsi_fig.add_trace(go.Scatter(x=data.index, y=rsi, mode='lines', name='RSI'))
    rsi_fig.add_hline(y=70, line_dash="dash", line_color="red")
    rsi_fig.add_hline(y=30, line_dash="dash", line_color="green")
    rsi_fig.update_layout(yaxis_title="RSI", xaxis_title="Date")
    st.plotly_chart(rsi_fig, use_container_width=True)