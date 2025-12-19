import yfinance as yf
import pandas as pd
from datetime import date
def fetch_nse_stock_data(symbol: str, start_date: date, end_date: date) -> pd.DataFrame:
# NSE tickers use the '.NS' suffix (e.g., RELIANCE.NS for Reliance Industries)
# Fetch the historical data
# The yf.download function returns a pandas DataFrame
    stock_data = yf.download(symbol, start=start_date, end=end_date)
    #displays the whole data 
    print(stock_data)

    # You can save the data to a CSV file if needed
    # stock_data.to_csv(f"{symbol}_history.csv")
# Example usage:
# symbol = "RELIANCE.NS"
# start_date = date(2025, 11, 1) # Year, Month, Day
# end_date = date(2025, 12, 18)
# fetch_nse_stock_data(symbol, start_date, end_date)