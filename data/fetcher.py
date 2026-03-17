import time
import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from config import TICKERS, START_DATE, END_DATE


def _generate_demo_data(ticker: str) -> pd.DataFrame:
    """Generates synthetic OHLCV data for demo purposes when Yahoo Finance is unavailable."""
    rng = np.random.default_rng(seed=abs(hash(ticker)) % (2**32))
    dates = pd.bdate_range(start=START_DATE, end=END_DATE)

    base_prices = {"PETR4.SA": 38.0, "ITUB4.SA": 32.0, "VALE3.SA": 60.0}
    base = base_prices.get(ticker, 40.0)

    returns = rng.normal(0.0003, 0.015, size=len(dates))
    close = base * np.exp(np.cumsum(returns))
    high = close * (1 + rng.uniform(0.002, 0.02, size=len(dates)))
    low = close * (1 - rng.uniform(0.002, 0.02, size=len(dates)))
    open_ = low + rng.uniform(0, 1, size=len(dates)) * (high - low)
    volume = rng.integers(5_000_000, 50_000_000, size=len(dates)).astype(float)

    df = pd.DataFrame({"Open": open_, "High": high, "Low": low, "Close": close, "Volume": volume}, index=dates)
    df["Returns"] = df["Close"].pct_change()
    df["Cumulative_Return"] = (1 + df["Returns"]).cumprod() - 1
    return df


def _download_ticker(ticker: str) -> pd.DataFrame:
    for attempt in range(3):
        try:
            t = yf.Ticker(ticker)
            df = t.history(start=START_DATE, end=END_DATE, auto_adjust=True)
            if not df.empty:
                return df
        except Exception:
            pass
        time.sleep(2 ** attempt)
    return pd.DataFrame()


@st.cache_data(ttl=3600)
def load_data() -> tuple[dict[str, pd.DataFrame], bool]:
    """Returns (data_dict, is_demo). is_demo=True when using synthetic data."""
    tickers_list = list(TICKERS.keys())
    result = {}
    any_real = False

    for i, ticker in enumerate(tickers_list):
        df = _download_ticker(ticker)

        if not df.empty:
            any_real = True
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna(subset=["Close"])
            df.index = pd.to_datetime(df.index).tz_localize(None)
            if not df.empty:
                df["Returns"] = df["Close"].pct_change()
                df["Cumulative_Return"] = (1 + df["Returns"]).cumprod() - 1
            result[ticker] = df
        else:
            result[ticker] = pd.DataFrame()

        if i < len(tickers_list) - 1:
            time.sleep(2)

    is_demo = not any_real
    if is_demo:
        result = {ticker: _generate_demo_data(ticker) for ticker in tickers_list}

    return result, is_demo
