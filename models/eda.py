# models/eda.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# --- CONFIGURAÇÃO DE CAMINHOS ---
# Este arquivo está em /models, sobe para raiz, entra em /data
CAMINHO_RAIZ = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = CAMINHO_RAIZ / 'data' / 'dados_agricolas.csv'

# 1. Carregar Dados
try:
    df = pd.read_csv(ARQUIVO_DADOS)
    print("--- 📄 ANÁLISE EXPLORATÓRIA DE DADOS (EDA) ---")
    print(f"Total de Registros: {len(df)}")
except FileNotFoundError:
    print("ERRO: Arquivo não encontrado. Execute 'python models/gerar_dados.py'")
    exit()

# 2. Estatísticas
print("\nEstatísticas Descritivas:")
print(df.describe().T)

# 3. Correlação
correlacao = df[['Umidade_Solo', 'pH_Solo', 'Temperatura_Ambiente', 'Nivel_N', 'Historico_Irrigacao_mm', 'Produtividade_Esperada']].corr()
print("\nCorrelação com Produtividade:")
print(correlacao['Produtividade_Esperada'].sort_values(ascending=False))

# 4. Gráficos (Vai abrir janelas popup)
# Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(correlacao, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlação')
plt.show()

# Scatter Plot (Umidade vs Produtividade)
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Umidade_Solo', y='Produtividade_Esperada', data=df)
plt.title('Relação: Umidade vs Produtividade')
plt.axvspan(50, 70, color='green', alpha=0.1, label='Faixa Ideal')
plt.legend()
plt.show()