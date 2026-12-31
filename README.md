# 📊 Data Pilot

Um painel interativo de análise de vendas desenvolvido em Python, com Streamlit, Pandas, Plotly e integração com inteligência artificial por meio da API [OpenRouter](https://openrouter.ai/).

O Data Pilot permite visualizar indicadores comerciais e conversar com os dados em linguagem natural. O usuário faz perguntas em português e o assistente consulta ferramentas executadas pelo Python para apresentar respostas baseadas nos dados.

## 🖥️ Demonstração do projeto

### Dashboard de vendas

![Dashboard](prints/dashboard.png)

### Assistente de IA

![Assistente de IA](prints/assistente-ia.png)

### Receita média por cliente

![Receita média por cliente](prints/receita-media-cliente.png)

## 🚀 Funcionalidades

- Carregamento de arquivos CSV.
- Limpeza e tratamento de dados com Pandas.
- Remoção de registros duplicados.
- Padronização dos status das vendas.
- Cálculo automático de indicadores.
- Filtro de vendas por categoria.
- Visualização do faturamento mensal com Plotly.
- Assistente de IA integrado à OpenRouter.
- Function Calling para consulta de métricas calculadas pelo Python.

## 📈 Indicadores disponíveis

- Faturamento total.
- Pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Receita média por cliente.

## 🤖 Assistente de IA

O Data Pilot utiliza Function Calling para permitir que o modelo escolha qual ferramenta deve ser executada de acordo com a pergunta do usuário.

O Python realiza os cálculos e fornece os resultados à inteligência artificial, que fica responsável por interpretar e explicar as informações.

### Ferramentas disponíveis

A ferramenta `consultar_metricas` permite consultar:

- `faturamento`
- `pedidos`
- `ticket_medio`
- `clientes`
- `cancelamentos`
- `receita_por_cliente`

### Melhoria implementada

Foi adicionada a métrica de receita média por cliente, calculada pela divisão do faturamento total pelo número de clientes únicos com compras concluídas.

Essa métrica permite analisar a contribuição média de cada cliente para o faturamento.

## 🛠️ Tecnologias utilizadas

- [Python](https://www.python.org/)
- [Pandas](https://pandas.pydata.org/)
- [Streamlit](https://streamlit.io/)
- [Plotly](https://plotly.com/python/)
- [Requests](https://requests.readthedocs.io/)
- [Python-dotenv](https://pypi.org/project/python-dotenv/)
- [OpenRouter API](https://openrouter.ai/)

## 📂 Dados utilizados

O projeto utiliza um arquivo CSV de vendas com as seguintes colunas:

`order_id`, `customer_id`, `date`, `category`, `amount` e `status`.

Os dados passam por um processo de limpeza e padronização. O arquivo tratado é salvo em `data/sales_clean.csv`, utilizando ponto e vírgula como separador e vírgula como separador decimal.

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/camillyvitoria24/data-pilot.git
```

### 2. Entre na pasta do projeto

```bash
cd data-pilot
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Configure a API

Copie o arquivo `.env.example` para `.env` e informe sua chave da OpenRouter.

Acesse [OpenRouter](https://openrouter.ai/) para obter sua chave de API.

Configure o arquivo `.env` desta forma:

```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

### 7. Execute a aplicação

```bash
streamlit run app.py
```

O Streamlit abrirá o painel no navegador.

## 🔐 Segurança

O arquivo `.env`, que contém a chave privada da API, não deve ser publicado no GitHub.

O `.gitignore` está configurado para ignorar esse arquivo e o ambiente virtual.

## 🎯 Objetivo

Projeto desenvolvido como parte do desafio Data Pilot da [DIO](https://www.dio.me/), com o objetivo de praticar análise de dados em Python, construção de dashboards e integração de inteligência artificial utilizando Function Calling.

## 🔗 Repositório

[Data Pilot — GitHub](https://github.com/camillyvitoria24/data-pilot)
