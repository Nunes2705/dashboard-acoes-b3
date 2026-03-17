import plotly.graph_objects as go
import pandas as pd
from config import TICKERS, CHART_THEME
from utils.formatters import format_volume


def build_volume_chart(data: dict[str, pd.DataFrame], ticker: str, start_date=None, end_date=None) -> go.Figure:
    if ticker not in data:
        return go.Figure()

    df = data[ticker].copy()
    if start_date:
        df = df[df.index >= pd.Timestamp(start_date)]
    if end_date:
        df = df[df.index <= pd.Timestamp(end_date)]

    info = TICKERS.get(ticker, {"label": ticker, "color": "#FFFFFF"})
    colors = ["#26A69A" if (df["Close"].iloc[i] >= df["Open"].iloc[i]) else "#EF5350" for i in range(len(df))]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df.index,
        y=df["Volume"],
        name="Volume",
        marker_color=colors,
        hovertemplate="Data: %{x|%d/%m/%Y}<br>Volume: %{y:,.0f}<extra></extra>",
    ))

    max_vol = df["Volume"].max() if not df.empty else 1
    tickvals = [i * max_vol / 4 for i in range(5)]
    ticktext = [format_volume(v) for v in tickvals]

    fig.update_layout(
        template=CHART_THEME,
        title=f"Volume — {info['label']}",
        xaxis_title="Data",
        yaxis_title="Volume",
        yaxis=dict(tickvals=tickvals, ticktext=ticktext),
        bargap=0.1,
    )
    return fig
