import plotly.graph_objects as go
import pandas as pd
from config import TICKERS, CHART_THEME


def build_candlestick(data: dict[str, pd.DataFrame], ticker: str, start_date=None, end_date=None) -> go.Figure:
    if ticker not in data:
        return go.Figure()

    df = data[ticker].copy()
    if start_date:
        df = df[df.index >= pd.Timestamp(start_date)]
    if end_date:
        df = df[df.index <= pd.Timestamp(end_date)]

    info = TICKERS.get(ticker, {"label": ticker, "color": "#FFFFFF"})

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name=info["label"],
        increasing_line_color="#26A69A",
        decreasing_line_color="#EF5350",
    ))

    if len(df) >= 20:
        sma20 = df["Close"].rolling(window=20).mean()
        fig.add_trace(go.Scatter(
            x=df.index, y=sma20,
            mode="lines", name="SMA 20",
            line=dict(color="#FFD700", width=1.5),
        ))

    if len(df) >= 50:
        sma50 = df["Close"].rolling(window=50).mean()
        fig.add_trace(go.Scatter(
            x=df.index, y=sma50,
            mode="lines", name="SMA 50",
            line=dict(color="#FFA500", width=1.5),
        ))

    fig.update_layout(
        template=CHART_THEME,
        title=f"Candlestick — {info['label']}",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        xaxis_rangeslider_visible=False,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig
