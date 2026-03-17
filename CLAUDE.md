# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

```bash
streamlit run app.py
```

Opens at `http://localhost:8501`. To install dependencies first:

```bash
pip install -r requirements.txt
```

## Architecture

**Entry point:** `app.py` orchestrates the full layout — it calls `render_sidebar()`, then `load_data()`, then renders sections (metrics, comparative charts, detailed analysis) by calling functions from `components/` and `charts/`.

**Data flow:**
1. `data/fetcher.py::load_data()` — fetches OHLCV data via `yfinance.Ticker.history()`, one ticker at a time with 2s delays to avoid Yahoo Finance rate limiting. Returns `(dict[ticker → DataFrame], is_demo: bool)`. Cached with `@st.cache_data(ttl=3600)`. Falls back to `_generate_demo_data()` (synthetic) if all downloads fail.
2. Each DataFrame has columns: `Open, High, Low, Close, Volume, Returns, Cumulative_Return`. Index is timezone-naive `DatetimeIndex`.
3. `config.py` is the single source of truth for tickers, date range, and chart theme. `app.py` mutates `config.CHART_THEME` at runtime based on the sidebar theme toggle.

**Chart functions** (`charts/`) each accept `data: dict`, a ticker or ticker list, and optional `start_date`/`end_date`. They return a `go.Figure` and are called with `st.plotly_chart(..., use_container_width=True)`.

**Performance chart caveat:** `charts/performance_chart.py` always filters `df[df.index.year == 2025]` before normalizing — this ensures the YTD baseline is always January 2025 regardless of the sidebar date range.

**`config.CHART_THEME`** is read at function call time (not import time) by chart builders, so the runtime mutation in `app.py` propagates correctly.

## GitHub Repository

Repositório: **https://github.com/Nunes2705/dashboard-acoes-b3**

### Auto-sync
O script `auto_sync.sh` monitora alterações no projeto e faz commit+push automático para o GitHub.

Para iniciar o monitoramento, execute em um terminal separado:

```bash
./auto_sync.sh
```

O script usa `fswatch` para detectar mudanças e executa `git add -A && git commit && git push` automaticamente.
Para parar: `Ctrl+C`.

### Sincronização manual
```bash
git add -A
git commit -m "sua mensagem"
git push origin master
```

## Key Decisions

- **Tickers use Yahoo Finance suffix `.SA`** (e.g. `PETR4.SA`) — required for B3 stocks.
- **Rate limit handling:** downloads are sequential with `time.sleep(2)` between tickers; each ticker retries up to 3 times with exponential backoff (`2^attempt` seconds). If all fail, synthetic demo data is shown with a warning banner.
- **`END_DATE` in `config.py`** needs periodic updating as it is hardcoded to `"2026-03-16"`.
- Adding a new stock requires only updating the `TICKERS` dict in `config.py` — all other code is data-driven from that dict.
