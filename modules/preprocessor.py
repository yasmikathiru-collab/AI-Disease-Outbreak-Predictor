# modules/preprocessor.py
import pandas as pd

def prepare_timeseries(df, date_col="date", cases_col="cases"):
    """Ensure continuous daily index, fill missing days with 0, compute rolling metrics."""
    df = df[[date_col, cases_col]].copy()
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.groupby(date_col).sum().reset_index()
    df = df.set_index(date_col).asfreq("D", fill_value=0).rename_axis("date").reset_index()
    df["cases_ma7"] = df[cases_col].rolling(7, min_periods=1).mean()
    df["daily_change_pct"] = df[cases_col].pct_change().fillna(0) * 100
    return df
