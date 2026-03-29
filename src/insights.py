import pandas as pd

def generate_text_insights(df):
    latest = df.iloc[-1]
    
    signal = str(latest["signal"])
    ma20 = latest["MA20"]
    ma50 = latest["MA50"]
    
    insights = []
    
    # Trend Analysis
    if ma20 > ma50:
        insights.append("Trend: The stock is currently in an uptrend as the short-term moving average is above the long-term moving average.")
    else:
        insights.append("Trend: The stock is currently in a downtrend as the short-term moving average is below the long-term moving average.")
        
    # Volatility / Alerts
    if "alert" in latest and latest["alert"] == "HIGH VOLATILITY":
        insights.append("Volatility: High price volatility detected in the recent trading sessions.")
    elif "alert" in latest and latest["alert"] == "PRICE SPIKE":
        insights.append("Alert: A significant positive price spike was recently recorded.")
    elif "alert" in latest and latest["alert"] == "PRICE DROP":
        insights.append("Alert: A significant negative price drop was recently recorded.")
    else:
        insights.append("Volatility: The stock is experiencing normal trading volatility.")
        
    # Signal Interpretation
    if signal == "BUY":
        insights.append("Action: The technical indicators currently suggest a potential BUY opportunity.")
    elif signal == "SELL":
        insights.append("Action: The technical indicators currently suggest a potential SELL opportunity.")
    else:
        insights.append("Action: The technical indicators suggest holding the current position.")
        
    return insights
