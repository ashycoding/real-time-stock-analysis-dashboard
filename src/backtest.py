import pandas as pd

def run_backtest(df, initial_capital=10000.0):
    capital = initial_capital
    position = 0  # number of shares
    
    portfolio_value = []
    trades = []
    
    buy_price = 0
    
    for i in range(len(df)):
        price = df["close"].iloc[i]
        signal = df["signal"].iloc[i]
        date = df.index[i]
        
        # Execute BUY
        if signal == "BUY" and capital > price:
            shares_to_buy = int(capital // price)
            if shares_to_buy > 0:
                cost = shares_to_buy * price
                capital -= cost
                position += shares_to_buy
                buy_price = price
                trades.append({"date": date, "type": "BUY", "price": price, "shares": shares_to_buy, "profit": 0})
                
        # Execute SELL
        elif signal == "SELL" and position > 0:
            revenue = position * price
            profit = revenue - (position * buy_price)
            capital += revenue
            trades.append({"date": date, "type": "SELL", "price": price, "shares": position, "profit": profit})
            position = 0
            
        portfolio_value.append(capital + (position * price))
        
    df["portfolio_value"] = portfolio_value
    
    final_value = portfolio_value[-1] if portfolio_value else initial_capital
    total_return = ((final_value - initial_capital) / initial_capital) * 100
    
    summary = {
        "initial_capital": initial_capital,
        "final_value": final_value,
        "total_return_pct": total_return,
        "total_trades": len(trades),
    }
    
    return df, summary, trades
