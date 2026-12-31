import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from analytics import load_and_clean, calculate_metrics
from ai_assistant import ask_data_pilot
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")
st.title("📊 Data Pilot")
st.caption("Painel de vendas com análise de dados e assistente de IA")

uploaded = st.sidebar.file_uploader("Envie seu arquivo CSV", type=["csv"])
default_path = Path("data/sales.csv")

try:
    if uploaded:
        raw = pd.read_csv(uploaded)
    else:
        raw = pd.read_csv(default_path)
    df = load_and_clean(raw)
except Exception as exc:
    st.error(f"Não foi possível carregar os dados: {exc}")
    st.info("Confira se o CSV possui as colunas: order_id, customer_id, date, category, amount e status.")
    st.stop()

categories = ["Todas"] + sorted(df["category"].dropna().astype(str).unique().tolist())
selected = st.sidebar.selectbox("Categoria", categories)
filtered = df if selected == "Todas" else df[df["category"] == selected]
metrics = calculate_metrics(filtered)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Faturamento", f"R$ {metrics['revenue']:,.2f}")
c2.metric("Pedidos concluídos", metrics["orders"])
c3.metric("Ticket médio", f"R$ {metrics['average_ticket']:,.2f}")
c4.metric("Clientes únicos", metrics["unique_customers"])

st.subheader("Faturamento mensal")
monthly = (filtered[filtered["status"] == "concluido"]
           .assign(month=lambda x: x["date"].dt.to_period("M").astype(str))
           .groupby("month", as_index=False)["amount"].sum())
if monthly.empty:
    st.warning("Não há vendas concluídas para exibir.")
else:
    fig = px.bar(monthly, x="month", y="amount", labels={"month": "Mês", "amount": "Faturamento (R$)"})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Dados tratados")
st.dataframe(filtered, use_container_width=True)

st.divider()
st.subheader("💬 Converse com seus dados")
question = st.text_input("Pergunte sobre as vendas", placeholder="Ex.: Qual é o faturamento total?")
if st.button("Perguntar", type="primary", disabled=not question):
    with st.spinner("Analisando..."):
        answer = ask_data_pilot(question, metrics, monthly.to_dict(orient="records"))
    st.write(answer)

st.caption("Os indicadores consideram apenas pedidos com status concluído, exceto clientes únicos, que são contados no conjunto filtrado.")
