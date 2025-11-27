# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href= "https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Admnistração Paulista" border="0" width=40% height=40%></a>
</p>

<br>

# FarmTech Solutions - Assistente Agrícola Inteligente

## Nome do grupo
Turma XX - Grupo XX

## 👨‍🎓 Integrantes: 
- <a href="#">Guilherme da Nóbrega Gontijo - RM562211</a>
- <a href="#">Murilo Ferreira Borges - RM567738</a>
- <a href="#">Estevão Ferreira - RM567522</a> 
- <a href="#">Durval de O Dorta Jr - RM567007</a> 
- <a href="#">Guilherme Cury - RM564011</a>

## 👩‍🏫 Professores:
### Tutor(a) 
- <a href="#">Ana Cristina dos Santos</a>
### Coordenador(a)
- <a href="#">André Godoi Chiovato</a>


## 📜 Descrição

O projeto **FarmTech Solutions** marca a consolidação da Fase 4, introduzindo a Agricultura Cognitiva. O objetivo é transformar dados brutos coletados no campo em conhecimento acionável para o gestor agrícola.

Desenvolvemos um **Assistente Agrícola Inteligente** que utiliza Inteligência Artificial (Machine Learning) para analisar variáveis críticas — Umidade do Solo, pH, Temperatura, Nível de Nitrogênio e Histórico de Irrigação — e prever a produtividade esperada da lavoura (kg/ha).

A solução é composta por:
1.  **Simulação de Dados IoT**: Geração de dados sintéticos realistas para treinamento.
2.  **Análise Exploratória (EDA)**: Identificação visual de padrões e correlações nos dados.
3.  **Modelo Preditivo**: Implementação de um algoritmo de Regressão (*Random Forest*) com alta precisão (R² ≈ 0.90).
4.  **Interface Interativa**: Um dashboard desenvolvido em **Streamlit** que permite ao usuário simular cenários e receber sugestões automáticas de manejo (ex: "Aumentar Irrigação", "Corrigir pH") baseadas nas previsões da IA.

## 📁 Estrutura de pastas

Dentre os arquivos e pastas presentes na raiz do projeto, definem-se:

- <b>assets</b>: Armazena o arquivo `logo-fiap.png`, logo da FIAP deste README.

- <b>data</b>: Armazena o arquivo `dados_agricolas.csv`, que serve como base de dados para o treinamento do modelo.

- <b>docs</b>: Contém a documentação de dependências do projeto, incluindo o arquivo `requirements.txt`.

- <b>models</b>: Contém os scripts de processamento de dados e inteligência artificial (`gerar_dados.py`, `eda.py`, `train_model.py`) e o arquivo binário do modelo treinado (`regressor_model.pkl`).

- <b>src</b>: Todo o código fonte da aplicação principal, o dashboard (`dashboard.py`).

- <b>README.md</b>: arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora).

## 🔧 Como executar o código

Para executar este projeto, você precisará do **Python 3.8+** instalado. Siga o passo a passo abaixo para configurar o ambiente e rodar a aplicação.

### 🚀 Instalação e Execução

1.  **Instalação das Dependências**
    Abra o terminal na raiz do projeto e instale as bibliotecas necessárias:
    ```bash
    pip install -r docs/requirements.txt
    ```

2.  **Geração da Base de Dados (Simulação IoT)**
    Gere os dados sintéticos dos sensores (cria o arquivo CSV na pasta `data`):
    ```bash
    python models/gerar_dados.py
    ```

3.  **Análise Exploratória (Opcional)**
    Gere gráficos para visualizar as correlações dos dados antes do treino:
    ```bash
    python models/eda.py
    ```

4.  **Treinamento do Modelo**
    Treine a Inteligência Artificial. Observe o **R²** (precisão) exibido no terminal:
    ```bash
    python models/train_model.py
    ```

5.  **Inicialização do Dashboard**
    Inicie a interface interativa. O navegador abrirá automaticamente:
    ```bash
    streamlit run src/dashboard.py
    ```

---

### 📖 Manual de Uso do Dashboard

Ao abrir o dashboard no navegador, siga este fluxo para testar a Inteligência Artificial:

#### 1. Painel Lateral (Entrada de Dados)
Na barra lateral esquerda, você encontrará os **controles dos sensores**. Eles simulam as condições atuais do campo.
* **Mova os Sliders:** Altere os valores de *Umidade do Solo*, *pH*, *Temperatura*, *Nitrogênio* e *Irrigação*.
* **Observe as Métricas:** Logo abaixo dos sliders, veja o **R²** (precisão do modelo) e o **MAE** (erro médio), garantindo a confiabilidade da IA.

#### 2. Área Principal (Previsões e Ações)
Assim que você move um slider, a IA recalcula tudo em tempo real:
* **Produtividade Esperada:** O valor grande em destaque mostra quantos kg/ha a fazenda deve produzir naquelas condições.
* **Sugestões de Manejo (Caixas Coloridas):** O sistema analisa a previsão e sugere ações automáticas.
    * *Exemplo de Teste 1 (Cenário Ruim):* Coloque a **Umidade em 20%** e **pH em 4.0**. O sistema alertará: *"Aumentar Irrigação"* e *"Corrigir pH do solo"*.
    * *Exemplo de Teste 2 (Cenário Ideal):* Coloque a **Umidade em 60%** e **pH em 6.5**. O sistema mostrará: *"✅ ÓTIMO: Rendimento Alto"*.


## 🗃 Histórico de lançamentos

* 0.1.0 - 27/11/2025
    * Entrega Fase 4: Versão final do Assistente Agrícola Inteligente (Dashboard + ML).

## 📋 Licença

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.com/agodoi/template">MODELO GIT FIAP</a> por <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://fiap.com.br">Fiap</a> está licenciado sobre <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>