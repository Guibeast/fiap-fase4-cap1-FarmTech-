# src/dashboard.py

import streamlit as st
import pandas as pd
import joblib
import numpy as np
from pathlib import Path
from sklearn.metrics import r2_score, mean_absolute_error
import matplotlib.pyplot as plt
import seaborn as sns

# --- 1. CONFIGURAÇÃO DE CAMINHOS ---
# Este arquivo está em /src, sobe um nível para raiz
CAMINHO_RAIZ = Path(__file__).resolve().parent.parent
CAMINHO_DADOS = CAMINHO_RAIZ / 'data' / 'dados_agricolas.csv'
CAMINHO_MODELO = CAMINHO_RAIZ / 'models' / 'regressor_model.pkl'

# --- 2. CONSTANTES AGRONÔMICAS IDEAIS ---
# Usadas para exibir na barra lateral e na lógica de sugestão
IDEAIS = {
    'Umidade_Solo': (50.0, 70.0),  # %
    'pH_Solo': (6.0, 7.0),  # Nível
    'Nivel_N': (150.0, 300.0)  # ppm
}
LIMIAR_PRODUTIVIDADE_CRITICO = 3500.0  # kg/ha

# --- 3. CARREGAMENTO DE DADOS E MODELO ---
try:
    # Lê o CSV 
    df = pd.read_csv(CAMINHO_DADOS)
    model = joblib.load(CAMINHO_MODELO)
except FileNotFoundError:
    st.error("ERRO CRÍTICO: Arquivos não encontrados.")
    st.warning("Certifique-se de ter executado 'python models/gerar_dados.py' e 'python models/train_model.py'")
    st.stop()


# --- 4. FUNÇÃO DE SUGESTÃO DE MANEJO ---
def sugerir_acoes(umidade, ph, nitrogenio, previsao_produtividade):
    acoes = []

    # Sugestão baseada na Produtividade
    if previsao_produtividade < LIMIAR_PRODUTIVIDADE_CRITICO:
        acoes.append("🚨 ALERTA CRÍTICO: Rendimento muito baixo. Priorize a análise de solo/água.")
    elif previsao_produtividade < 5000:
        acoes.append("⚠️ OTIMIZAÇÃO: Rendimento abaixo do ideal. Considere ajustes finos.")
    else:
        acoes.append("✅ BOM RENDIMENTO: Previsão saudável. Manter o manejo atual.")

    # Sugestões Agronômicas Específicas
    min_u, max_u = IDEAIS['Umidade_Solo']
    if umidade < min_u:
        acoes.append(f"💧 IRRIGAÇÃO: Umidade abaixo do ideal ({min_u}-{max_u}%). Aumentar volume.")
    elif umidade > max_u:
        acoes.append(f"📉 DRENAGEM: Umidade excessiva. Reduzir irrigação.")

    min_ph, max_ph = IDEAIS['pH_Solo']
    if ph < min_ph:
        acoes.append(f"🔬 FERTILIZAÇÃO: Solo ácido (pH < {min_ph}). Aplicar calcário.")
    elif ph > max_ph:
        acoes.append(f"🔬 FERTILIZAÇÃO: Solo alcalino (pH > {max_ph}). Consultar agrônomo.")

    min_n, max_n = IDEAIS['Nivel_N']
    if nitrogenio < min_n:
        acoes.append(f"🌿 FERTILIZAÇÃO: Nitrogênio baixo (< {min_n} ppm). Aplicar reforço.")

    return acoes


# --- 5. INTERFACE STREAMLIT ---
st.set_page_config(page_title="FarmTech - Assistente Agrícola", layout="wide")
st.title("🌱 Assistente Agrícola Inteligente (FarmTech)")
st.markdown("Dashboard interativo para previsão de produtividade e sugestões de manejo.")

# --- 6. BARRA LATERAL (Sidebar) ---
with st.sidebar:
    st.header("✨ Níveis Agronômicos Ideais")
    st.info(
        f"**Umidade:** {IDEAIS['Umidade_Solo'][0]}-{IDEAIS['Umidade_Solo'][1]}%\n\n"
        f"**pH:** {IDEAIS['pH_Solo'][0]}-{IDEAIS['pH_Solo'][1]}\n\n"
        f"**Nitrogênio:** {IDEAIS['Nivel_N'][0]}-{IDEAIS['Nivel_N'][1]} ppm"
    )
    st.markdown("---")
    st.header("⚙️ Entrada de Dados (Simulação)")

    # Sliders
    umidade = st.slider("Umidade do Solo (%)", float(df['Umidade_Solo'].min()), float(df['Umidade_Solo'].max()), 55.0)
    ph = st.slider("pH do Solo", float(df['pH_Solo'].min()), float(df['pH_Solo'].max()), 6.5, 0.1)
    temp = st.slider("Temperatura Ambiente (°C)", float(df['Temperatura_Ambiente'].min()),
                     float(df['Temperatura_Ambiente'].max()), 25.0)
    nitrogenio = st.slider("Nível de Nitrogênio (ppm)", float(df['Nivel_N'].min()), float(df['Nivel_N'].max()), 150.0)
    irrigacao_hist = st.slider("Irrigação Histórica (mm/sem)", float(df['Historico_Irrigacao_mm'].min()),
                               float(df['Historico_Irrigacao_mm'].max()), 20.0)

    # Cálculo das Métricas para Exibição
    st.subheader("Performance do Modelo")
    features_cols = ['Umidade_Solo', 'pH_Solo', 'Temperatura_Ambiente', 'Nivel_N', 'Historico_Irrigacao_mm']
    y_true = df['Produtividade_Esperada']
    y_pred_all = model.predict(df[features_cols])

    col1, col2 = st.columns(2)
    col1.metric("R² (Precisão)", f"{r2_score(y_true, y_pred_all):.4f}")
    col2.metric("MAE (Erro)", f"{mean_absolute_error(y_true, y_pred_all):.1f}")

# --- 7. PREVISÃO E RESULTADOS ---
dados_entrada = pd.DataFrame([[umidade, ph, temp, nitrogenio, irrigacao_hist]], columns=features_cols)
previsao = model.predict(dados_entrada)[0]

col_prev, col_sug = st.columns(2)

with col_prev:
    st.subheader("Previsão de Produtividade")
    st.metric(label="Rendimento Esperado (kg/ha)", value=f"{previsao:.2f}", delta="Baseado na simulação atual")

with col_sug:
    st.subheader("Ações Futuras de Manejo")
    sugestoes = sugerir_acoes(umidade, ph, nitrogenio, previsao)
    for acao in sugestoes:
        if "ÓTIMO" in acao or "BOM" in acao:
            st.success(acao)
        elif "ALERTA" in acao:
            st.error(acao)
        else:
            st.info(acao)

# --- 8. VISUALIZAÇÃO GRÁFICA ---
st.markdown("---")
st.subheader("Análise Visual e Histórica")

fig, ax = plt.subplots(1, 2, figsize=(15, 6))

# Gráfico 1: Heatmap (Correlação)
# Removemos colunas não numéricas se existirem, para evitar erros
corr_df = df[features_cols + ['Produtividade_Esperada']].corr()
sns.heatmap(corr_df, annot=True, cmap='coolwarm', fmt=".2f", ax=ax[0])
ax[0].set_title("O que mais impacta a produção?")

# Gráfico 2: Scatter Plot (Dispersão)
ax[1].scatter(df['Umidade_Solo'], df['Produtividade_Esperada'], alpha=0.4, label='Histórico')
ax[1].scatter(umidade, previsao, color='red', s=150, marker='X', label='Sua Simulação')
# Faixa Ideal visual
ax[1].axvspan(IDEAIS['Umidade_Solo'][0], IDEAIS['Umidade_Solo'][1], color='green', alpha=0.1,
              label='Faixa Ideal de Umidade')
ax[1].set_xlabel("Umidade do Solo (%)")
ax[1].set_ylabel("Produtividade (kg/ha)")
ax[1].legend()
ax[1].set_title("Sua Posição vs. Histórico da Fazenda")

st.pyplot(fig)