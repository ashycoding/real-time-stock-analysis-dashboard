from src.indicators import add_rsi, add_moving_averages, generate_signals, add_volatility
from src.risk import calculate_risk_metrics

def analyze_stock(df):
    df = add_moving_averages(df)
    df = add_rsi(df, period=14)
    df = generate_signals(df)
    df = add_volatility(df)
    df, metrics = calculate_risk_metrics(df)
    return df, metrics