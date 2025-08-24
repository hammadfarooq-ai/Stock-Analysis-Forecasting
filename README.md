# Stock Analysis & Forecasting

A Streamlit web app for interactive stock analysis, visualization, and basic technical indicator exploration.  
This project allows users to view company info, key financial ratios, historical price data, candlestick charts, and Relative Strength Index (RSI) for any stock ticker.

## Features

- **Company Overview:**  
  View business summary, sector, employees, and website for any stock ticker.

- **Key Financials:**  
  Display Market Cap, Beta, EPS, PE Ratio, Quick Ratio, Revenue per Share, Profit Margins, Debt to Equity, and Return on Equity.

- **Historical Data:**  
  Download and visualize historical stock prices for a custom date range.

- **Interactive Charts:**  
  - Table view of last 10 days’ historical data  
  - Candlestick chart  
  - RSI (Relative Strength Index) chart

## How to Run

1. **Clone the repository:**
    ```bash
    git clone <repo-url>
    cd Stock-Analysis-Forecasting
    ```

2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3. **Start the app:**
    ```bash
    streamlit run pages/Stock_Analysis.py
    ```

## Dependencies

- streamlit
- yfinance
- pandas
- plotly
- ta
- pandas_ta

Install all dependencies with:
```bash
pip install streamlit yfinance pandas plotly ta pandas_ta
```

## Usage

- Enter a stock ticker (e.g., TSLA, AAPL).
- Select start and end dates.
- View company info and key ratios.
- See historical data and metrics.
- Click **Show Candle & RSI** to view candlestick and RSI charts.

## File Structure

```
Stock Analysis Forecasting/
├── pages/
│   ├── Stock_Analysis.py
│   └── Utils/
│       └── plotly_figure.py
├── README.md
└── requirements.txt
```

## License

MIT License

---

**Note:**  
Some features require a stable internet connection to fetch data from Yahoo