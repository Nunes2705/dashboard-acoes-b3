import streamlit as st
from data.fetcher import load_data
from components.sidebar import render_sidebar
from components.metrics_bar import render_metrics_bar
from charts.line_chart import build_line_chart
from charts.performance_chart import build_performance_chart
from charts.candlestick import build_candlestick
from charts.volume_chart import build_volume_chart
import config

st.set_page_config(
    page_title="Dashboard de Ações B3 - 2025",
    page_icon="📈",
    layout="wide",
)

sidebar = render_sidebar()
config.CHART_THEME = sidebar["chart_theme"]

data, is_demo = load_data()

st.title("Dashboard de Ações B3 — 2025")
st.markdown("Acompanhe a performance de **Petrobras (PETR4)**, **Itaú (ITUB4)** e **Vale (VALE3)**.")

if is_demo:
    st.warning("Yahoo Finance temporariamente indisponível (rate limit). Exibindo dados sintéticos para demonstração. Recarregue em alguns minutos para dados reais.")

st.markdown("---")
st.subheader("Métricas")
render_metrics_bar(data, sidebar["selected_tickers"])

st.markdown("---")
st.subheader("Gráficos Comparativos")
tab1, tab2 = st.tabs(["Preço em BRL", "Performance %"])

with tab1:
    fig_line = build_line_chart(
        data,
        sidebar["selected_tickers"],
        start_date=sidebar["start_date"],
        end_date=sidebar["end_date"],
    )
    st.plotly_chart(fig_line, use_container_width=True)

with tab2:
    fig_perf = build_performance_chart(
        data,
        sidebar["selected_tickers"],
        start_date=sidebar["start_date"],
        end_date=sidebar["end_date"],
    )
    st.plotly_chart(fig_perf, use_container_width=True)

st.markdown("---")
st.subheader(f"Análise Detalhada — {config.TICKERS[sidebar['detail_ticker']]['label']}")
col_candle, col_vol = st.columns(2)

with col_candle:
    fig_candle = build_candlestick(
        data,
        sidebar["detail_ticker"],
        start_date=sidebar["start_date"],
        end_date=sidebar["end_date"],
    )
    st.plotly_chart(fig_candle, use_container_width=True)

with col_vol:
    fig_vol = build_volume_chart(
        data,
        sidebar["detail_ticker"],
        start_date=sidebar["start_date"],
        end_date=sidebar["end_date"],
    )
    st.plotly_chart(fig_vol, use_container_width=True)

if is_demo:
    st.caption("Modo demonstração — dados sintéticos")
else:
    st.caption("Dados: Yahoo Finance | Atualizado a cada 1h")
