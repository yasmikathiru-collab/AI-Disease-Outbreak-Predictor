# modules/data_fetcher.py
import pandas as pd
import requests
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
SAMPLE_CSV = DATA_DIR / "covid_timeseries_sample.csv"

def load_local_timeseries(country=None):
    """
    Load sample CSV. CSV columns: country,date,cases
    If country is provided, filter.
    """
    if not SAMPLE_CSV.exists():
        return pd.DataFrame(columns=["date","cases","country"])
    df = pd.read_csv(SAMPLE_CSV, parse_dates=["date"])
    if country:
        df = df[df["country"].str.lower() == country.lower()]
    df = df.sort_values("date").reset_index(drop=True)
    return df

def fetch_api_timeseries(api_url, params=None):
    """
    Generic function to fetch CSV/JSON from an API. Returns DataFrame with date & cases.
    Example: disease API that returns date/cases per day.
    """
    r = requests.get(api_url, params=params, timeout=10)
    r.raise_for_status()
    try:
        df = pd.DataFrame(r.json())
    except Exception:
        df = pd.read_csv(pd.compat.StringIO(r.text))
    return df
