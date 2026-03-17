import plotly.graph_objects as go
import pandas as pd
from config import TICKERS, CHART_THEME


def build_performance_chart(data: dict[str, pd.DataFrame], selected_tickers: list[str], start_date=None, end_date=None) -> go.Figure:
    fig = go.Figure()

    for ticker in selected_tickers:
        if ticker not in data:
            continue
        df = data[ticker].copy()
        df = df[df.index.year == 2025]
        if start_date:
            df = df[df.index >= pd.Timestamp(start_date)]
        if end_date:
            df = df[df.index <= pd.Timestamp(end_date)]
        if df.empty:
            continue

        first_price = df["Close"].iloc[0]
        df["Perf"] = (df["Close"] / first_price - 1) * 100

        info = TICKERS[ticker]
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Perf"],
            mode="lines",
            name=info["label"],
            line=dict(color=info["color"], width=2),
            hovertemplate=f"<b>{info['label']}</b><br>Data: %{{x|%d/%m/%Y}}<br>Perf: %{{y:.2f}}%<extra></extra>",
        ))

    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

    fig.update_layout(
        template=CHART_THEME,
        title="Performance Acumulada em 2025 (%)",
        xaxis_title="Data",
        yaxis_title="Retorno (%)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig
