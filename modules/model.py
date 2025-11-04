# modules/model.py
import pandas as pd
import numpy as np

# Try to import prophet; if unavailable, we'll fallback
try:
    from prophet import Prophet
    PROPHET_AVAILABLE = True
except Exception:
    PROPHET_AVAILABLE = False

def forecast_with_prophet(df, days=7):
    """
    Expects df with columns 'date' and 'cases' (date = pandas datetime)
    Returns forecast dataframe with ds, yhat, yhat_lower, yhat_upper
    """
    m = Prophet(daily_seasonality=True)
    train = df[["date", "cases"]].rename(columns={"date": "ds", "cases": "y"})
    m.fit(train)
    future = m.make_future_dataframe(periods=days)
    forecast = m.predict(future)
    return forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(days)

def forecast_simple_linear(df, days=7):
    """
    Quick fallback: fit linear regression on last N days of cases
    """
    from sklearn.linear_model import LinearRegression
    last_n = max(7, len(df))
    tmp = df.tail(last_n).reset_index(drop=True)
    X = np.arange(len(tmp)).reshape(-1,1)
    y = tmp['cases'].values
    model = LinearRegression().fit(X, y)
    future_X = np.arange(len(tmp), len(tmp)+days).reshape(-1,1)
    preds = model.predict(future_X)
    future_dates = pd.date_range(tmp['date'].iloc[-1] + pd.Timedelta(days=1), periods=days)
    forecast = pd.DataFrame({
        'ds': future_dates,
        'yhat': np.maximum(preds, 0),
        'yhat_lower': np.maximum(preds*0.9, 0),
        'yhat_upper': np.maximum(preds*1.1, 0)
    })
    return forecast

def make_forecast(df, days=7):
    if PROPHET_AVAILABLE:
        return forecast_with_prophet(df, days=days)
    else:
        return forecast_simple_linear(df, days=days)
