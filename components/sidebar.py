import streamlit as st
from datetime import date, datetime
from config import TICKERS, START_DATE, END_DATE


def render_sidebar():
    st.sidebar.title("Configurações")

    all_tickers = list(TICKERS.keys())
    all_labels = [TICKERS[t]["label"] for t in all_tickers]

    selected_labels = st.sidebar.multiselect(
        "Ações para comparação",
        options=all_labels,
        default=all_labels,
    )
    selected_tickers = [t for t, info in TICKERS.items() if info["label"] in selected_labels]
    if not selected_tickers:
        selected_tickers = all_tickers

    detail_label = st.sidebar.selectbox(
        "Ação para análise detalhada",
        options=all_labels,
        index=0,
    )
    detail_ticker = next(t for t, info in TICKERS.items() if info["label"] == detail_label)

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Período**")
    start_dt = st.sidebar.date_input("Data inicial", value=date(2025, 1, 1), min_value=date(2025, 1, 1), max_value=date.today())
    end_dt = st.sidebar.date_input("Data final", value=date.today(), min_value=date(2025, 1, 1), max_value=date.today())

    st.sidebar.markdown("---")
    theme = st.sidebar.radio("Tema do gráfico", options=["Escuro", "Claro"], index=0)
    chart_theme = "plotly_dark" if theme == "Escuro" else "plotly_white"

    return {
        "selected_tickers": selected_tickers,
        "detail_ticker": detail_ticker,
        "start_date": start_dt,
        "end_date": end_dt,
        "chart_theme": chart_theme,
    }
