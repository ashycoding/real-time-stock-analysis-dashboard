import pandas as pd

def calculate_portfolio_performance(data_dict, weights):
    """
    data_dict: dict of symbol -> DataFrame
    weights: dict of symbol -> float (e.g., {'AAPL': 0.5, 'MSFT': 0.5})
    """
    combined_returns = None
    
    for symbol, df in data_dict.items():
        if "returns" not in df.columns:
            df["returns"] = df["close"].pct_change()
            
        weight = weights.get(symbol, 0)
        weighted_return = df["returns"] * weight
        
        if combined_returns is None:
            combined_returns = weighted_return
        else:
            combined_returns = combined_returns + weighted_return
            
    # Create portfolio dataframe
    portfolio_df = pd.DataFrame(index=combined_returns.index)
    portfolio_df["portfolio_returns"] = combined_returns
    
    # Cumulative return
    portfolio_df["cumulative_return"] = (1 + portfolio_df["portfolio_returns"]).cumprod() - 1
    
    # Volatility
    portfolio_volatility = portfolio_df["portfolio_returns"].std()
    
    metrics = {}
    if not portfolio_df.empty and not pd.isna(portfolio_df["cumulative_return"].iloc[-1]):
        metrics["cumulative_return"] = portfolio_df["cumulative_return"].iloc[-1]
    else:
        metrics["cumulative_return"] = 0
        
    metrics["volatility"] = portfolio_volatility
    
    return portfolio_df, metrics
