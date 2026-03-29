import finnhub
import os
from dotenv import load_dotenv
import pandas as pd
import yfinance as yf

# -------------------------------
# Setup
# -------------------------------
load_dotenv()

api_key = os.getenv("FINNHUB_API_KEY")
client = finnhub.Client(api_key=api_key)


# -------------------------------
# 1. Get Real-Time Price (Finnhub)
# -------------------------------
def get_realtime_price(symbol="AAPL"):
    try:
        quote = client.quote(symbol)

        return {
            "symbol": symbol,
            "current": quote.get('c'),
            "high": quote.get('h'),
            "low": quote.get('l'),
            "open": quote.get('o'),
            "prev_close": quote.get('pc')
        }

    except Exception as e:
        print(f"Error fetching realtime data: {e}")
        return None


# -------------------------------
# 2. Get Historical Data (Yahoo Finance)
# -------------------------------
def get_historical_data(symbol="AAPL", days=365):
    try:
        df = yf.download(symbol, period=f"{days}d", interval="1d")

        if df.empty:
            print("No data found.")
            return None

        # Flatten MultiIndex columns if returned by yfinance
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        # Clean column names
        df = df.rename(columns={
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume"
        })

        # Keep only required columns
        df = df[["open", "high", "low", "close", "volume"]]

        return df

    except Exception as e:
        print(f"Error fetching historical data: {e}")
        return None


# -------------------------------
# 3. Combine Real-Time + Historical
# -------------------------------
def get_full_data(symbol="AAPL", days=365):
    df = get_historical_data(symbol, days)
    realtime = get_realtime_price(symbol)

    return df, realtime
