import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import plotly.graph_objects as go

from src.data_fetch import get_historical_data, get_realtime_price
from src.analysis import analyze_stock
from src.forecast import forecast_stock
from src.backtest import run_backtest
from src.portfolio import calculate_portfolio_performance
from src.insights import generate_text_insights

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Professional Stock Analysis", layout="wide")

st.title("Stock Market Analysis Dashboard")

# -------------------------------
# Sidebar Inputs
# -------------------------------
st.sidebar.header("Settings")
symbols_input = st.sidebar.text_input("Enter Stock Symbols (comma separated)", "AAPL, MSFT")
symbols = [s.strip().upper() for s in symbols_input.split(",") if s.strip()]

if not symbols:
    st.error("Please enter at least one valid stock symbol.")
    st.stop()

primary_symbol = symbols[0]

days = st.sidebar.slider("Select Days of Historical Data", 50, 365 * 5, 365)
initial_capital = st.sidebar.number_input("Initial Backtest Capital ($)", min_value=1000, value=10000)

tabs = st.tabs(["Analysis", "Forecast", "Portfolio"])

# Fetch main data
df_main = get_historical_data(primary_symbol, days)
if df_main is None or df_main.empty:
    st.error(f"Failed to fetch data for {primary_symbol}. Check symbol or increase date range.")
    st.stop()

# Analyze primary stock
df_main, main_metrics = analyze_stock(df_main)
df_main = df_main.dropna()

if df_main.empty:
    st.warning("Not enough data to compute technical indicators. Increase the date range.")
    st.stop()

# -------------------------------
# Tab 1: Analysis & Backtesting
# -------------------------------
with tabs[0]:
    st.header(f"{primary_symbol} Performance & Technical Analysis")
    
    realtime = get_realtime_price(primary_symbol)
    if realtime:
        price = realtime["current"]
        prev = realtime["prev_close"]
        delta = price - prev if price and prev else 0
        st.metric(
            label=f"{primary_symbol} Current Price",
            value=f"${price:.2f}" if price else "N/A",
            delta=f"{delta:.2f}"
        )
        
    st.markdown("### Risk Metrics")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Daily Avg Return", f"{main_metrics.get('daily_return_avg', 0)*100:.2f}%")
    with col2:
        val = main_metrics.get('cumulative_return', 0)*100
        st.metric("Cumulative Return", f"{val:.2f}%", delta=f"{val:.2f}%")
    with col3:
        val = main_metrics.get('max_drawdown', 0)*100
        st.metric("Max Drawdown", f"{val:.2f}%", delta=f"{val:.2f}%", delta_color="inverse")
    with col4:
        st.metric("Sharpe Ratio", f"{main_metrics.get('sharpe_ratio', 0):.2f}")

    # Plot Chart for single stock
    st.markdown("### Price & Indicators")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_main.index, y=df_main["close"], mode='lines', name='Price', line=dict(color='blue')))
    fig.add_trace(go.Scatter(x=df_main.index, y=df_main["MA20"], mode='lines', name='MA20', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=df_main.index, y=df_main["MA50"], mode='lines', name='MA50', line=dict(color='green')))
    
    fig.update_layout(title="Historical Price with Moving Averages", xaxis_title="Date", yaxis_title="Price", template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
    
    # Backtesting Engine
    st.markdown("### Backtesting Simulation")
    df_bt, summary, trades = run_backtest(df_main, initial_capital=initial_capital)
    
    bc1, bc2, bc3, bc4 = st.columns(4)
    with bc1:
        st.metric("Initial Capital", f"${summary['initial_capital']:.2f}")
    with bc2:
        val = summary['final_value'] - summary['initial_capital']
        st.metric("Final Value", f"${summary['final_value']:.2f}", delta=f"${val:.2f}")
    with bc3:
        st.metric("Total Return", f"{summary['total_return_pct']:.2f}%", delta=f"{summary['total_return_pct']:.2f}%")
    with bc4:
        st.metric("Total Trades", summary['total_trades'])
        
    # Portfolio Value Chart
    fig_bt = go.Figure()
    fig_bt.add_trace(go.Scatter(x=df_bt.index, y=df_bt["portfolio_value"], mode='lines', name='Portfolio Value', line=dict(color='purple')))
    fig_bt.update_layout(title="Simulated Portfolio Value Over Time", xaxis_title="Date", yaxis_title="Dollar Value", template="plotly_dark")
    st.plotly_chart(fig_bt, use_container_width=True)
    
    st.markdown("### Automated Insights")
    insights = generate_text_insights(df_main)
    for insight in insights:
        st.markdown(f"- {insight}")

# -------------------------------
# Tab 2: Forecast
# -------------------------------
with tabs[1]:
    st.header(f"{primary_symbol} Price Forecast")
    
    try:
        forecast = forecast_stock(df_main, 30)
        
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=df_main.index, y=df_main["close"], mode='lines', name='Actual Price'))
        fig2.add_trace(go.Scatter(x=forecast["ds"], y=forecast["yhat"], mode='lines', name='Predicted Forecast', line=dict(dash='dash', color='yellow')))
        
        fig2.update_layout(title="30-Day Machine Learning Forecast", xaxis_title="Date", yaxis_title="Price", template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)
        st.caption("The forecast line shows the predicted future prices based on historical data patterns.")
    except Exception as e:
        st.error(f"Failed to generate forecast: {e}")

# -------------------------------
# Tab 3: Portfolio
# -------------------------------
with tabs[2]:
    st.header("Multi-Stock Portfolio Comparison")
    
    if len(symbols) < 2:
        st.info("Add more stock symbols in the sidebar to use the Portfolio mode.")
    else:
        st.markdown("### Equal Weight Allocation")
        weight_per_stock = 1.0 / len(symbols)
        weights = {sym: weight_per_stock for sym in symbols}
        
        # Display Pie Chart allocation
        fig_pie = go.Figure(data=[go.Pie(labels=list(weights.keys()), values=list(weights.values()), hole=.3)])
        fig_pie.update_layout(title="Portfolio Allocation", template="plotly_dark")
        
        col_pie, col_stats = st.columns([1, 1])
        with col_pie:
            st.plotly_chart(fig_pie, use_container_width=True)
            
        data_dict = {}
        fig_comp = go.Figure()
        
        for sym in symbols:
            df_sym = get_historical_data(sym, days)
            if df_sym is not None and not df_sym.empty:
                df_sym, _ = analyze_stock(df_sym)
                df_sym = df_sym.dropna()
                data_dict[sym] = df_sym
                
                # Add to comparison chart
                cumulative = (1 + df_sym["returns"]).cumprod() - 1
                fig_comp.add_trace(go.Scatter(x=df_sym.index, y=cumulative * 100, mode='lines', name=sym))
                
        fig_comp.update_layout(title="Comparative Cumulative Returns (%)", xaxis_title="Date", yaxis_title="Return (%)", template="plotly_dark")
        
        with col_stats:
            st.markdown("### Combined Metrics")
            if data_dict:
                port_df, port_metrics = calculate_portfolio_performance(data_dict, weights)
                val = port_metrics.get('cumulative_return', 0)*100
                st.metric("Portfolio Cumulative Return", f"{val:.2f}%", delta=f"{val:.2f}%")
                st.metric("Portfolio Volatility", f"{port_metrics.get('volatility', 0)*100:.2f}%")
            else:
                st.error("Could not fetch data for any symbols.")
                
        st.plotly_chart(fig_comp, use_container_width=True)