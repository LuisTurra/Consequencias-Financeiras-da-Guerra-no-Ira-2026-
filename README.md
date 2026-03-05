# Impacto Financeiro: Conflito Irã 2026

Dashboard interativo que analisa as consequências econômicas do conflito no Irã iniciado em março de 2026, com dados em tempo real e projeções estatísticas.

## Funcionalidades

- **Dados em tempo real**: Preços do Brent, WTI, PETR4, Ibovespa e Dólar via Yahoo Finance
- **Impactos no Brasil**: Tabela automática com variação de preços e estimativa da gasolina em SP
- **Projeções avançadas**: Modelo Holt-Winters com dois cenários (Guerra Continua × Cessar-fogo)
- **Intervalo de confiança**: Margem de erro visual nas projeções de 30 dias
- **Acurácia do modelo**: Backtesting automático com percentual de precisão histórica

## Tecnologias Utilizadas

- Python 3.10+
- Streamlit
- yfinance
- Plotly
- Pandas
- Statsmodels (Holt-Winters)
- SQLite

## Como executar

### 1. Clone o repositório
```bash
git clone https://github.com/seuusuario/consequencias-financeiras-guerra-ira.git
cd consequencias-financeiras-guerra-ira

### 2. Instale as dependênciasbash
    ```bash
    pip install -r requirements.txt

### 3. Execute o dashboardbash
    ```bash
    streamlit run streamlit_app.py



# Licença
    Projeto desenvolvido para fins educacionais e de análise financeira.

