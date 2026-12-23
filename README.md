# AskData AI — Natural-Language Data Analyst

![Project banner](assets/banner.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B) ![SQL](https://img.shields.io/badge/Query-SQL-336791) ![Portfolio](https://img.shields.io/badge/Project-Portfolio-success)

An interactive analytics copilot that turns common business questions into SQL-backed analysis. Built by **Saurabh Rastogi**.

## Live dashboard

[![Open live app](https://img.shields.io/badge/🚀_Open-Live_Dashboard-FF4B4B?style=for-the-badge)](https://saurabhr27-askdata-ai-data-analyst-app-pwzt2t.streamlit.app/) · [View source code](https://github.com/SaurabhR27/AskData-AI-Data-Analyst)

The app is deployed on Streamlit Community Cloud.

## Project overview

AskData is a portfolio project that demonstrates how a small retail dataset can be transformed into an interactive business analytics experience. Users can explore performance through KPI cards and charts, apply region and category filters, ask supported business questions, inspect the SQL behind the answers, and run read-only SQL queries.

## Key capabilities

- **Executive overview:** revenue, profit, order count, and profit margin.
- **Interactive filtering:** slice results by region and product category.
- **Revenue analysis:** monthly revenue trends and category contribution.
- **Product and regional analysis:** compare top products and regional performance.
- **Ask Your Data:** select a supported business question and inspect the SQL query and result table.
- **Read-only SQL workbench:** run a single SELECT query against the sales table.
- **Reproducible data:** generate the same synthetic retail dataset locally.

## Example analysis

The question interface includes supported prompts such as:
- Which category contributes the most revenue?
- Which region generates the highest profit?
- How does revenue change month by month?
- Which products are the top sellers?
- How does product mix affect profitability?

For each supported prompt, the app displays the SQL statement and tabular result so the analysis is transparent and inspectable.

## Technology

Python · Pandas · NumPy · SQLite · SQL · Streamlit · Plotly · Git · GitHub

## Dataset and metric definitions

The generator creates **1,800 reproducible synthetic transactions** across 2024–2025. Fields include order ID, date, region, category, product, segment, quantity, discount, sales, and profit. This is demonstration data, not real company data.

- **Revenue:** sum of sales.
- **Profit:** sum of transaction profit.
- **Profit margin:** total profit divided by total revenue, multiplied by 100.
- **Orders:** distinct order IDs.

## How to run locally

```bash
git clone https://github.com/SaurabhR27/AskData-AI-Data-Analyst.git
cd AskData-AI-Data-Analyst
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python generate_data.py
streamlit run app.py
```

## Architecture

```mermaid
flowchart LR
 A[Generated CSV] --> B[Pandas]
 B --> C[SQLite sales table]
 C --> D[SQL query layer]
 D --> E[Streamlit dashboard]
 E --> F[Plotly charts]
 E --> G[Business insights]
```

## Scope and limitations

The question interface currently routes supported question patterns to transparent SQL templates. It is **not** presented as a fully autonomous LLM text-to-SQL agent. The dataset is synthetic, so the displayed metrics and any patterns are illustrative and should not be interpreted as real-world business findings.

Potential next steps include adding an LLM provider, a semantic layer, query validation and evaluation, and connectors for external databases.

## Author

**Saurabh Rastogi** · [GitHub](https://github.com/SaurabhR27) · [LinkedIn](https://www.linkedin.com/in/saurabhrastogi/)
