import sqlite3
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="AskData AI", page_icon="📊", layout="wide")
ROOT=Path(__file__).parent
DATA=ROOT/"data"/"sales_data.csv"
@st.cache_data
def load_data():
    if not DATA.exists():
        from generate_data import build_data
        build_data()
    return pd.read_csv(DATA,parse_dates=["order_date"])
df=load_data()
con=sqlite3.connect(":memory:",check_same_thread=False)
df.to_sql("sales",con,index=False,if_exists="replace")
st.title("📊 AskData AI")
st.caption("Natural-language analytics copilot | Synthetic retail dataset")
with st.sidebar:
    st.header("Filters")
    regions=st.multiselect("Region",sorted(df.region.unique()),default=sorted(df.region.unique()))
    categories=st.multiselect("Category",sorted(df.category.unique()),default=sorted(df.category.unique()))
f=df[df.region.isin(regions)&df.category.isin(categories)]
if f.empty:
    st.warning("Select at least one region and category.")
    st.stop()
rev,prof,orders=f.sales.sum(),f.profit.sum(),f.order_id.nunique()
margin=prof/rev*100 if rev else 0
c1,c2,c3,c4=st.columns(4)
c1.metric("Revenue",f"₹{rev:,.0f}")
c2.metric("Profit",f"₹{prof:,.0f}")
c3.metric("Orders",f"{orders:,}")
c4.metric("Profit margin",f"{margin:.1f}%")
left,right=st.columns([1.4,1])
with left:
    st.subheader("Monthly revenue")
    trend=f.groupby(f.order_date.dt.to_period("M").astype(str),as_index=False).sales.sum()
    st.plotly_chart(px.line(trend,x="order_date",y="sales",markers=True,template="plotly_dark"),use_container_width=True)
with right:
    st.subheader("Category mix")
    cat=f.groupby("category",as_index=False).sales.sum()
    st.plotly_chart(px.pie(cat,names="category",values="sales",hole=.55,template="plotly_dark"),use_container_width=True)
l,r=st.columns(2)
with l:
    st.subheader("Regional performance")
    reg=f.groupby("region",as_index=False).agg(sales=("sales","sum"),profit=("profit","sum"))
    st.plotly_chart(px.bar(reg,x="region",y="sales",color="profit",template="plotly_dark"),use_container_width=True)
with r:
    st.subheader("Top products")
    top=f.groupby("product",as_index=False).sales.sum().nlargest(8,"sales")
    st.plotly_chart(px.bar(top,x="sales",y="product",orientation="h",template="plotly_dark"),use_container_width=True)
st.divider()
st.header("Ask your data")
examples=["Which category generated the highest revenue?","Show monthly sales trend","Which region has the highest profit?","What are the top 5 products by sales?"]
question=st.text_input("Ask a business question",placeholder="Which category generated the highest revenue?")
sample=st.selectbox("Try a sample question",["Choose an example"]+examples)
q=question.strip() or (sample if sample!="Choose an example" else "")
def build_query(question):
    q=question.lower()
    if "month" in q or "trend" in q:
        return "SELECT strftime('%Y-%m', order_date) AS month, ROUND(SUM(sales),2) AS revenue, ROUND(SUM(profit),2) AS profit FROM sales GROUP BY month ORDER BY month"
    if "region" in q:
        return "SELECT region, ROUND(SUM(sales),2) AS revenue, ROUND(SUM(profit),2) AS profit FROM sales GROUP BY region ORDER BY profit DESC"
    if "product" in q:
        return "SELECT product, ROUND(SUM(sales),2) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC LIMIT 5"
    return "SELECT category, ROUND(SUM(sales),2) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC"
if st.button("Analyze question",type="primary",disabled=not q):
    sql=build_query(q)
    st.code(sql,language="sql")
    result=pd.read_sql_query(sql,con)
    st.dataframe(result,use_container_width=True,hide_index=True)
    if not result.empty:
        st.plotly_chart(px.bar(result,x=result.columns[0],y=result.select_dtypes("number").columns[0],template="plotly_dark"),use_container_width=True)
with st.expander("Read-only SQL workbench"):
    st.caption("One SELECT statement only. The sales table is available.")
    sql=st.text_area("SQL query","SELECT region, ROUND(SUM(sales),2) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC")
    if st.button("Run SQL"):
        low=sql.strip().lower()
        blocked=["insert ","update ","delete ","drop ","alter ","pragma ","attach ",";"]
        if not low.startswith("select") or any(x in low for x in blocked):
            st.error("Only a single read-only SELECT statement is permitted.")
        else:
            try: st.dataframe(pd.read_sql_query(sql,con),use_container_width=True,hide_index=True)
            except Exception as e: st.error(str(e))
with st.expander("Data dictionary"):
    st.dataframe(pd.DataFrame({"column":df.columns,"type":[str(x) for x in df.dtypes]}),use_container_width=True,hide_index=True)
st.caption("Built by Saurabh Rastogi | Python · Pandas · SQLite · SQL · Streamlit · Plotly")
