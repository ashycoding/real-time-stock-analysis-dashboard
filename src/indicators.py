import pandas as pd
import numpy as np

def add_rsi(df, period=14):
    delta = df["close"].diff()
    
    # simplified moving average for RSI
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    return df

def add_moving_averages(df):
    df["MA20"] = df["close"].rolling(window=20).mean()
    df["MA50"] = df["close"].rolling(window=50).mean()
    return df

def generate_signals(df):
    signals = []
    
    for i in range(len(df)):
        if i < 50:
            signals.append("HOLD")
        else:
            ma20 = df["MA20"].iloc[i]
            ma50 = df["MA50"].iloc[i]
            rsi = df["RSI"].iloc[i]
            
            # Buy if MA20 crosses above MA50 AND RSI is not overbought (<70)
            if ma20 > ma50 and rsi < 70:
                signals.append("BUY")
            # Sell if MA20 crosses below MA50 AND RSI is not oversold (>30)
            elif ma20 < ma50 and rsi > 30:
                signals.append("SELL")
            else:
                signals.append("HOLD")
                
    df["signal"] = signals
    return df

def add_volatility(df):
    df["returns"] = df["close"].pct_change()
    df["volatility"] = df["returns"].rolling(window=20).std()
    return df
