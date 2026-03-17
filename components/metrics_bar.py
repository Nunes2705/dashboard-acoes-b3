import streamlit as st
import pandas as pd
from config import TICKERS
from utils.formatters import format_brl, format_pct


def render_metrics_bar(data: dict[str, pd.DataFrame], selected_tickers: list[str]) -> None:
    for ticker in selected_tickers:
        if ticker not in data:
            continue
        df = data[ticker].copy()
        info = TICKERS[ticker]
        st.markdown(f"#### {info['label']}")

        if df.empty or not hasattr(df.index, 'year'):
            st.warning(f"Dados indisponíveis para {info['label']}")
            continue

        df_2025 = df[df.index.year == 2025]

        if df_2025.empty:
            st.warning(f"Dados indisponíveis para {info['label']}")
            continue

        current_price = df["Close"].iloc[-1]
        first_price_2025 = df_2025["Close"].iloc[0]
        ytd_pct = (current_price / first_price_2025 - 1) * 100
        min_2025 = df_2025["Close"].min()
        max_2025 = df_2025["Close"].max()

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Preço Atual", format_brl(current_price))
        col2.metric("Variação YTD", format_pct(ytd_pct), delta=f"{ytd_pct:.2f}%")
        col3.metric("Mínima 2025", format_brl(min_2025))
        col4.metric("Máxima 2025", format_brl(max_2025))
