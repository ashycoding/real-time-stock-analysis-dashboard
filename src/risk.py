import pandas as pd
import numpy as np

def calculate_risk_metrics(df):
    metrics = {}
    
    if "returns" not in df.columns:
        df["returns"] = df["close"].pct_change()
        
    metrics["daily_return_avg"] = df["returns"].mean()
    
    # Cumulative returns
    df["cumulative_return"] = (1 + df["returns"]).cumprod() - 1
    if not df["cumulative_return"].empty and not pd.isna(df["cumulative_return"].iloc[-1]):
        metrics["cumulative_return"] = df["cumulative_return"].iloc[-1]
    else:
        metrics["cumulative_return"] = 0
    
    # Max Drawdown
    cumulative_roll_max = (1 + df["returns"]).cumprod().cummax()
    drawdown = (1 + df["returns"]).cumprod() / cumulative_roll_max - 1
    metrics["max_drawdown"] = drawdown.min()
    
    # Sharpe Ratio (simplified, assuming 0% risk free rate)
    if df["returns"].std() != 0:
        metrics["sharpe_ratio"] = (df["returns"].mean() / df["returns"].std()) * np.sqrt(252)
    else:
        metrics["sharpe_ratio"] = 0
        
    return df, metrics
