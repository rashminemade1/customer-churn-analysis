import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")
df = pd.read_csv("churn_clean.csv")

st.title("Customer Churn Dashboard")

# Sidebar filters
st.sidebar.header("Filters")
contract = st.sidebar.multiselect("Contract", df["Contract"].unique(), default=list(df["Contract"].unique()))
internet = st.sidebar.multiselect("Internet service", df["InternetService"].unique(), default=list(df["InternetService"].unique()))
tenure = st.sidebar.slider("Tenure (months)", int(df.tenure.min()), int(df.tenure.max()), (1, 72))

f = df[df["Contract"].isin(contract) & df["InternetService"].isin(internet) & df["tenure"].between(*tenure)].copy()
f["TenureGroup"] = pd.cut(f["tenure"], [0, 12, 24, 48, 72], labels=["0-12", "13-24", "25-48", "49-72"])

# KPI cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Customers", f"{len(f):,}")
c2.metric("Churn rate", f"{f['Churn'].mean() * 100:.1f}%")
c3.metric("Avg monthly charge", f"${f['MonthlyCharges'].mean():.2f}")
c4.metric("Monthly revenue at risk", f"${f.loc[f['Churn'] == 1, 'MonthlyCharges'].sum():,.0f}")

def rate_chart(col, title):
    g = f.groupby(col, observed=True)["Churn"].mean().mul(100).reset_index()
    g.columns = [col, "Churn rate (%)"]
    return px.bar(g, x=col, y="Churn rate (%)", title=title, text_auto=".1f")

left, right = st.columns(2)
left.plotly_chart(rate_chart("Contract", "Churn rate by contract"), use_container_width=True)
right.plotly_chart(rate_chart("TenureGroup", "Churn rate by tenure"), use_container_width=True)

left, right = st.columns(2)
left.plotly_chart(rate_chart("PaymentMethod", "Churn rate by payment method"), use_container_width=True)
right.plotly_chart(rate_chart("InternetService", "Churn rate by internet service"), use_container_width=True)

fig = px.box(f.assign(Status=f["Churn"].map({0: "Stayed", 1: "Churned"})),
             x="Status", y="MonthlyCharges", title="Monthly charges: stayed vs churned")
st.plotly_chart(fig, use_container_width=True)

st.caption("Data: Telco Customer Churn (Kaggle)")
