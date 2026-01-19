import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

@st.cache_data
def carregar_dados():
    # Carrega a base com tratamento de acentos
    df = pd.read_csv('dados.csv', sep=',', encoding='utf-8-sig')
    df.columns = [c.strip() for c in df.columns]
    
    # Cálculo da métrica principal: 
    # $Quantidade\ Total = Atendimentos + Remocao$
    df['Quantidade Total'] = df['Atendimentos'] + df['Remocao']
    return df

df_base = carregar_dados()

# 1. BARRA LATERAL (Filtros) 
with st.sidebar.form(key="filtros_vtr"):
    st.header("Filtro de Pesquisa")
    
    cidades = sorted(df_base['Cidade'].unique())
    sel_cidades = st.multiselect("Selecione as Cidades:", options=cidades)

    vtrs = sorted(df_base['VTR'].unique())
    sel_vtrs = st.multiselect("Selecione as VTRs:", options=vtrs)    

    # O botão que confirma a ação
    botao_aplicar = st.form_submit_button("Aplicar Filtros")

# --- 2. LÓGICA DE TRANSIÇÃO (O segredo da exibição) ---
# Passo A: Começamos sempre com a base completa (Exibe ao abrir)
df_exibicao = df_base.copy()

# Passo B: Se o botão for clicado, filtramos a base de exibição
if botao_aplicar:
    if sel_cidades:
        df_exibicao = df_exibicao[df_exibicao['Cidade'].isin(sel_cidades)]
    if sel_vtrs:
        df_exibicao = df_exibicao[df_exibicao['VTR'].isin(sel_vtrs)]

# --- 3. INTERFACE VISUAL ---
st.title("🚑 Monitoramento de Alocações")

# KPI dinâmico: mostra o total do que está na tela
total = df_exibicao['Quantidade Total'].sum()
st.metric(label="Total de Alocações", value=f"{total} 🚑")

st.divider()

st.subheader("Detalhamento Operacional")

# Exibe a tabela (completa ou filtrada)
st.dataframe(
    df_exibicao, 
    use_container_width=True, 
    hide_index=True,
    column_config={
        "Atendimentos": st.column_config.NumberColumn(format="%d"),
        "Remocao": st.column_config.NumberColumn(format="%d"),
        "Quantidade Total": st.column_config.NumberColumn(format="%d")
    }
)