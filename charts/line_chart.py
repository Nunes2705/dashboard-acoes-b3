import plotly.graph_objects as go
import pandas as pd
from config import TICKERS, CHART_THEME
from utils.formatters import format_brl


def build_line_chart(data: dict[str, pd.DataFrame], selected_tickers: list[str], start_date=None, end_date=None) -> go.Figure:
    fig = go.Figure()

    for ticker in selected_tickers:
        if ticker not in data:
            continue
        df = data[ticker].copy()
        if start_date:
            df = df[df.index >= pd.Timestamp(start_date)]
        if end_date:
            df = df[df.index <= pd.Timestamp(end_date)]
        if df.empty:
            continue

        info = TICKERS[ticker]
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Close"],
            mode="lines",
            name=info["label"],
            line=dict(color=info["color"], width=2),
            hovertemplate=f"<b>{info['label']}</b><br>Data: %{{x|%d/%m/%Y}}<br>Preço: R$ %{{y:.2f}}<extra></extra>",
        ))

    fig.update_layout(
        template=CHART_THEME,
        title="Preço de Fechamento (BRL)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(
            rangeselector=dict(
                buttons=[
                    dict(count=1, label="1M", step="month", stepmode="backward"),
                    dict(count=3, label="3M", step="month", stepmode="backward"),
                    dict(count=6, label="6M", step="month", stepmode="backward"),
                    dict(count=1, label="YTD", step="year", stepmode="todate"),
                    dict(count=1, label="1A", step="year", stepmode="backward"),
                    dict(step="all", label="Tudo"),
                ]
            ),
            rangeslider=dict(visible=True),
            type="date",
        ),
    )
    return fig
