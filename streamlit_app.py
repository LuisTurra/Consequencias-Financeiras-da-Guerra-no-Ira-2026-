import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px
import sqlite3
from datetime import datetime

st.set_page_config(page_title="Guerra Irã 2026", layout="wide")
st.title("📊 Consequências Financeiras da Guerra no Irã")
st.markdown("Análise em tempo real • Dados via yfinance • Março 2026")

DATA_PRE_GUERRA = "2026-02-27"

# ====================== BANCO SQL ======================
conn = sqlite3.connect('guerra_ira.db')
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS impactos_brasil")
cursor.execute('''
CREATE TABLE IF NOT EXISTS impactos_brasil (
    metrica TEXT,
    pre_guerra TEXT,
    pos_guerra TEXT,
    variacao TEXT
)
''')

# ====================== FONTE DE DADOS  ======================
@st.cache_data(ttl=30)
def carregar_todos_dados():
    tickers = {
        'Brent': 'BZ=F',
        'WTI': 'CL=F',
        'PETR4': 'PETR4.SA',
        'Ibovespa': '^BVSP',
        'Dolar': 'USDBRL=X'
    }
    
    current = {}
    pre_guerra = {}
    historico = {}
    
    for nome, ticker in tickers.items():
        df = yf.download(ticker, period="60d", progress=False)
        if not df.empty:
            # Preço atual
            atual = round(float(df['Close'].iloc[-1]), 2)
            current[nome] = atual
            
            # Preço pré-guerra (27/02/2026)
            df_pre = df[df.index <= pd.to_datetime(DATA_PRE_GUERRA)]
            pre = round(float(df_pre['Close'].iloc[-1]), 2) if not df_pre.empty else round(float(df['Close'].iloc[0]), 2)
            pre_guerra[nome] = pre
            
            # Histórico para gráfico
            historico[nome] = df['Close']
        else:
            current[nome] = 0
            pre_guerra[nome] = 0
    
    return current, pre_guerra, historico

current, pre_guerra, historico = carregar_todos_dados()

# ====================== TABELA  ======================
def gerar_impactos():
    
    var_brent = ((current['Brent'] - pre_guerra['Brent']) / pre_guerra['Brent']) * 100 if pre_guerra['Brent'] != 0 else 0
    gasolina_atual = round(5.80 + (var_brent * 0.052), 2)
    
    impactos = [
        ("Brent", f"US$ {pre_guerra['Brent']}", f"US$ {current['Brent']}", f"+{round(((current['Brent']-pre_guerra['Brent'])/pre_guerra['Brent']*100),1)}%"),
        ("Gasolina SP (estimada)", "R$ 5,80", f"R$ {gasolina_atual}", f"+{round(var_brent*0.9,1)}%"),
        ("PETR4", f"R$ {pre_guerra['PETR4']}", f"R$ {current['PETR4']}", f"+{round(((current['PETR4']-pre_guerra['PETR4'])/pre_guerra['PETR4']*100),1)}%"),
        ("Ibovespa", f"{int(pre_guerra['Ibovespa']):,}".replace(",","."), f"{int(current['Ibovespa']):,}".replace(",","."), f"{round(((current['Ibovespa']-pre_guerra['Ibovespa'])/pre_guerra['Ibovespa']*100),1)}%"),
        ("Dólar USD/BRL", f"R$ {pre_guerra['Dolar']}", f"R$ {current['Dolar']}", f"+{round(((current['Dolar']-pre_guerra['Dolar'])/pre_guerra['Dolar']*100),1)}%")
    ]
    
    return impactos

impactos = gerar_impactos()
cursor.executemany('INSERT OR REPLACE INTO impactos_brasil VALUES (?,?,?,?)', impactos)
conn.commit()

# ====================== INTERFACE ======================
tab1, tab2, tab3 = st.tabs(["⛽ Petróleo & Bolsas", "🇧🇷 Impactos Brasil", "📊 Gráficos"])

with tab1:
    st.subheader("Preços do Petróleo")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Brent", f"US$ {current['Brent']}")
    with col2:
        st.metric("WTI", f"US$ {current['WTI']}")

    st.subheader("Mercado Brasileiro")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("PETR4", f"R$ {current['PETR4']}")
    with col2:
        st.metric("Ibovespa", f"{int(current['Ibovespa']):,}".replace(",", "."))
    with col3:
        st.metric("Dólar", f"R$ {current['Dolar']}")

with tab2:
    st.subheader("Impactos no Brasil")
    st.caption(f"Comparação: 27/02/2026 (pré-guerra) × Atual")
    df = pd.read_sql_query("SELECT * FROM impactos_brasil", conn)
    st.dataframe(df, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Evolução dos Ativos")
    ativo = st.selectbox("Escolha o ativo", list(historico.keys()))
    fig = px.line(historico[ativo], title=f"{ativo} - Últimos 60 dias")
    st.plotly_chart(fig, use_container_width=True)

if st.button("🔄 Atualizar Dados"):
    st.rerun()

st.caption("Dashboard • yfinance + SQLite")
conn.close()