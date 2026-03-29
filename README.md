# Real-Time Stock Analysis Dashboard

This project is a comprehensive and professional stock analysis dashboard built with Python and Streamlit. It provides real-time financial tracking, advanced technical indicators, backtesting simulations, and machine learning-powered forecasting.

## Features

- **Real-Time Data**: Track live stock prices and historic performance.
- **Technical Analysis**: View visual representations of moving averages (MA20, MA50) and other technical indicators to analyze stock trends.
- **Backtesting Engine**: Simulate trading strategies against historical data. Calculate potential returns, max drawdowns, and portfolio value over time.
- **Machine Learning Forecasts**: Generate 30-day stock price predictions based on historical patterns.
- **Portfolio Comparison**: Construct a multi-stock portfolio with equal weight allocation and perform comparative analysis of cumulative returns.
- **Automated Insights**: Receive text-based insights on current stock performance and technical standing.

## Architecture

The project is structured modularly for maintainability and scalability:

- `app/`: Contains the main Streamlit application (`dashboard.py`).
- `src/`: Houses the core logic modules:
  - `data_fetch.py`: Handles fetching historical and real-time stock data.
  - `analysis.py`: Computes metrics and technical indicators.
  - `forecast.py`: Handles the predictive machine learning models.
  - `backtest.py`: The simulation engine for analyzing trading strategies.
  - `portfolio.py`: Facilitates multi-stock portfolio analysis.
  - `insights.py`: Generates automated textual insights.
  - `risk.py`: Provides risk management metrics.
  - `indicators.py`: Defines and calculates individual technical indicators.

## Getting Started

### Prerequisites

You need Python installed on your system. It is highly recommended to use a virtual environment.

### Installation

1. Clone this repository.
2. Navigate to the project directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Dashboard

Execute the following command to launch the Streamlit frontend:

```bash
streamlit run app/dashboard.py
```

The application will open in your default web browser, allowing you to interact with the dashboard.

## Usage

1. Open the settings sidebar.
2. Enter a comma-separated list of stock ticker symbols (e.g., AAPL, MSFT, GOOGL).
3. Adjust the slider to set the desired range of historical data.
4. Set the initial capital for the backtesting engine.
5. Navigate through the "Analysis", "Forecast", and "Portfolio" tabs to explore various insights.

## Disclaimer

This tool is for educational and informational purposes only and does not constitute financial advice. Always perform your own research before making any investment decisions.
