# app.py
import streamlit as st
import pandas as pd
from modules.data_fetcher import load_local_timeseries
from modules.preprocessor import prepare_timeseries
from modules.model import make_forecast
from modules.visualizer import timeseries_plot
from modules.alerting import send_email_alert  # optional

st.set_page_config(page_title="AI Disease Outbreak Dashboard", layout="wide")
st.title("🦠 AI-Driven Disease Outbreak Prediction & Dashboard")

# Left: controls
st.sidebar.header("Controls")
country = st.sidebar.text_input("Country/Region (as in CSV)", value="India")
days = st.sidebar.slider("Forecast days", 3, 21, 7)
auto_alert = st.sidebar.checkbox("Enable alert if projected increase > 30%", value=False)
alert_email = st.sidebar.text_input("Alert email (if enabled)")

# Load data
raw = load_local_timeseries(country=country)
if raw.empty:
    st.warning("No local data found for that country. Add CSV to data/ or use API mode.")
else:
    df = prepare_timeseries(raw, date_col="date", cases_col="cases")
    st.subheader(f"Historical data for {country}")
    st.dataframe(df.tail(10))

    # Forecast
    forecast = make_forecast(df, days=days)

    # Visualize
    fig = timeseries_plot(df, forecast)
    st.plotly_chart(fig, use_container_width=True)

    # Simple risk score
    recent_avg = df['cases_ma7'].iloc[-1]
    future_avg = forecast['yhat'].mean()
    pct_change = ((future_avg - recent_avg) / (recent_avg+1e-6)) * 100
    st.metric("Predicted % change (next days)", f"{pct_change:.2f}%")

    # Alerting
    if auto_alert and pct_change > 30:
        if alert_email:
            ok, msg = send_email_alert(
                subject=f"Outbreak risk alert for {country}",
                body=f"Projected increase {pct_change:.2f}% in next {days} days.",
                to_email=alert_email
            )
            if ok:
                st.success("Alert sent!")
            else:
                st.error(f"Alert failed: {msg}")
        else:
            st.warning("Enable alert email in the sidebar to send notifications.")
