# 📈 Dashboard de Ações B3 — 2025

Aplicação web interativa para acompanhamento e análise de ações da Bolsa de Valores brasileira (B3), desenvolvida com Python, Streamlit e Plotly.

![Python](https://img.shields.io/badge/Python-3.13-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red) ![Plotly](https://img.shields.io/badge/Plotly-5.x-blue) ![Yahoo Finance](https://img.shields.io/badge/Dados-Yahoo%20Finance-purple)

---

## 🖥️ Demonstração

O dashboard exibe:
- **Métricas em tempo real** — preço atual, variação YTD, mínima e máxima do período
- **Gráficos comparativos** — preço em BRL e performance % entre múltiplas ações
- **Análise detalhada** — candlestick com médias móveis (SMA 20 e SMA 50) e volume
- **Tema claro/escuro** — alternável diretamente na sidebar

---

## 🚀 Como rodar

### Pré-requisitos

- Python 3.10+
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/Nunes2705/ProjetoClaudeCode.git
cd ProjetoClaudeCode

# Instale as dependências
pip install -r requirements.txt

# Rode o app
streamlit run app.py
```

O app abrirá automaticamente em `http://localhost:8501`.

---

## 🗂️ Estrutura do projeto

```
ProjetoClaudeCode/
├── app.py                  # Entrada principal do Streamlit
├── config.py               # Constantes: tickers, cores, datas
├── requirements.txt        # Dependências do projeto
├── CLAUDE.md               # Instruções para o Claude Code
├── charts/
│   ├── line_chart.py       # Gráfico de preço comparativo
│   ├── performance_chart.py # Gráfico de performance %
│   ├── candlestick.py      # Candlestick com SMA
│   └── volume_chart.py     # Gráfico de volume
├── components/
│   ├── metrics_bar.py      # Cards de métricas
│   └── sidebar.py          # Painel lateral de configuração
├── data/
│   └── fetcher.py          # Busca de dados via yfinance
└── utils/
    └── formatters.py       # Formatadores de número e data
```

---

## 📊 Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| Seleção de ações | Escolha múltiplas ações da B3 para comparar |
| Filtro de período | Define data inicial e final da análise |
| Preço em BRL | Gráfico de linha com range selector (1M, 3M, 6M, YTD, 1A) |
| Performance % | Retorno acumulado com base 0% desde o início do período |
| Candlestick | Candles com SMA 20 e SMA 50 sobrepostas |
| Volume | Barras de volume diário |
| Tema | Alternância entre modo escuro e claro |

---

## 🔧 Tecnologias utilizadas

- **[Streamlit](https://streamlit.io/)** — framework para criação da interface web
- **[Plotly](https://plotly.com/)** — gráficos interativos
- **[yfinance](https://github.com/ranaroussi/yfinance)** — dados de mercado via Yahoo Finance
- **[Pandas](https://pandas.pydata.org/)** — manipulação de dados

---

## 🤖 Desenvolvido com Claude Code

Este projeto foi criado utilizando o **[Claude Code](https://claude.ai/code)** da Anthropic, uma ferramenta de IA para desenvolvimento de software diretamente no terminal e no VS Code.

---

## 📝 Licença

Este projeto é de uso educacional e pessoal.
