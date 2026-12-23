# AskData AI — Natural-Language Data Analyst

![Project banner](assets/banner.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B) ![SQL](https://img.shields.io/badge/Query-SQL-336791) ![Portfolio](https://img.shields.io/badge/Project-Portfolio-success)

An interactive analytics copilot that turns common business questions into SQL-backed analysis. Built by **Saurabh Rastogi**.

## Live dashboard

<https://saurabhr27-askdata-ai-data-analyst-app-pwzt2t.streamlit.app/>

[![Open live app](https://img.shields.io/badge/🚀_Open-Live_Dashboard-FF4B4B?style=for-the-badge)](https://saurabhr27-askdata-ai-data-analyst-app-pwzt2t.streamlit.app/) · [View source code](https://github.com/SaurabhR27/AskData-AI-Data-Analyst)

The app is deployed on Streamlit Community Cloud.

## What it demonstrates
- Executive KPIs: revenue, profit, order count, and profit margin.
- Region and category filters.
- Monthly revenue trends, category contribution, regional performance, and top products.
- Natural-language question panel with transparent SQL and result tables.
- Read-only SQL workbench.
- Reproducible synthetic retail dataset.

## Technology
Python, Pandas, NumPy, SQLite, SQL, Streamlit, Plotly, Git, GitHub.

## Run locally
~~~bash
git clone https://github.com/SaurabhR27/AskData-AI-Data-Analyst.git
cd AskData-AI-Data-Analyst
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python generate_data.py
streamlit run app.py
~~~

## Dataset and metrics
The generator creates 1,800 reproducible synthetic transactions over 2024–2025. Fields include order ID, date, region, category, product, segment, quantity, discount, sales, and profit. This is demo data, not real company data.

- Revenue = sum of sales.
- Profit = sum of transaction profit.
- Profit margin = total profit divided by total revenue, multiplied by 100.
- Orders = distinct order IDs.

## Business questions
1. Which category contributes the most revenue?
2. Which region generates the highest profit?
3. How does revenue change month by month?
4. Which products are the top sellers?
5. How does product mix affect profitability?

## Architecture
~~~mermaid
flowchart LR
 A[Generated CSV] --> B[Pandas]
 B --> C[SQLite sales table]
 C --> D[SQL query layer]
 D --> E[Streamlit dashboard]
 E --> F[Plotly charts]
 E --> G[Business insights]
~~~

## Honest scope
The question interface currently routes common question patterns to transparent SQL templates. It is not claimed to be a fully autonomous LLM text-to-SQL agent. A future iteration can add an LLM provider, semantic layer, query evaluation, and enterprise database connectors.

## Author
**Saurabh Rastogi** · [GitHub](https://github.com/SaurabhR27) · [LinkedIn](https://www.linkedin.com/in/saurabhrastogi/)
