from prophet import Prophet
import pandas as pd


# -------------------------------
# Prepare Data for Prophet
# -------------------------------
def prepare_data(df):
    df_prophet = df.reset_index()
    
    # yfinance index is usually "Date"
    if "Date" in df_prophet.columns:
        df_prophet = df_prophet.rename(columns={"Date": "ds"})
    elif "date" in df_prophet.columns:
        df_prophet = df_prophet.rename(columns={"date": "ds"})
    elif "index" in df_prophet.columns:
        df_prophet = df_prophet.rename(columns={"index": "ds"})
        
    df_prophet = df_prophet.rename(columns={"close": "y"})
    return df_prophet[["ds", "y"]]


# -------------------------------
# Train Model
# -------------------------------
def train_model(df_prophet):
    model = Prophet(daily_seasonality=True)
    model.fit(df_prophet)
    return model


# -------------------------------
# Make Forecast
# -------------------------------
def make_forecast(model, periods=30):
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)
    return forecast


# -------------------------------
# Full Pipeline
# -------------------------------
def forecast_stock(df, periods=30):
    df_prophet = prepare_data(df)
    model = train_model(df_prophet)
    forecast = make_forecast(model, periods)
    return forecast