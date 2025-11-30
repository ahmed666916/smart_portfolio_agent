import pandas as pd
import numpy as np


def compute_indicators(hist):

    # Make a copy (avoid mutating original DataFrame)
    df = hist.copy()

    # ------------------------------
    # SMA 50 and SMA 200
    # ------------------------------
    df["SMA50"] = df["Close"].rolling(window=50).mean()
    df["SMA200"] = df["Close"].rolling(window=200).mean()

    # ------------------------------
    # RSI (proper calculation)
    # ------------------------------
    delta = df["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=14, min_periods=14).mean()
    avg_loss = loss.rolling(window=14, min_periods=14).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)
    df["RSI"] = 100 - (100 / (1 + rs))

    # ------------------------------
    # Extract latest values safely
    # ------------------------------
    def safe_get(series):
        val = series.iloc[-1]
        if pd.isna(val):
            return None
        try:
            return float(val)
        except:
            return None

    return {
        "SMA50": safe_get(df["SMA50"]),
        "SMA200": safe_get(df["SMA200"]),
        "RSI": safe_get(df["RSI"])
    }
