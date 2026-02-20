# Tech Challenge - Fase 4: Machine Learning Engineering (FIAP)

## 📈 Previsão de Fechamento do IBOV com Deep Learning (LSTM)

Este repositório contém o projeto final da Fase 4 do curso de pós-graduação em Machine Learning Engineering da FIAP.  
O objetivo é desenvolver uma pipeline completa de Deep Learning, desde a coleta de dados financeiros até o deploy de um modelo preditivo em uma API RESTful.

---

## 📋 Sumário do Projeto

Desenvolvemos uma Rede Neural Recorrente com arquitetura **LSTM (Long Short-Term Memory)** para prever o valor de fechamento diário do Índice Bovespa (IBOV).  
A solução foi empacotada em uma API com **FastAPI** e containerizada via **Docker**.

---

## 📁 Estrutura do Repositório

```
/
├── README.md                           # Documentação principal do projeto
├── notebooks/
│   ├── fase1_coleta_pre_processamento.ipynb  # Coleta, limpeza e criação das janelas temporais
│   └── fase2_treinamento_lstm.ipynb          # Fine-tuning, treinamento e avaliação do modelo
├── api_ibov/                           # Diretório da API RESTful para Deploy
│   ├── Dockerfile                      # Instruções de containerização
│   ├── app.py                          # Servidor FastAPI com endpoints e monitoramento
│   ├── utils.py                        # Funções de pré-processamento para inferência
│   ├── requirements.txt                # Dependências da API
│   ├── modelo_lstm_ibov.keras          # Modelo final exportado
│   └── scaler_ibov.joblib              # Objeto de normalização (MinMaxScaler)
```

---

## 🔬 Fase 1: Coleta e Pré-processamento

🔗 **Acessar Notebook da Fase 1**

A primeira etapa consistiu em obter os dados históricos:

- **Ativo:** IBOV (^BVSP)  
- **Período:** 01/01/2019 até o momento atual  
- **Fonte:** Yahoo Finance (via biblioteca `yfinance`)  

### Engenharia de Features

- Foco na série univariada do preço de fechamento (`Close`)
- Normalização entre 0 e 1 utilizando `MinMaxScaler`
- Objetivo: facilitar a convergência da rede neural

### Janela Temporal

Implementação da técnica de **Sliding Window** com 60 time steps, gerando matrizes tridimensionais compatíveis com a arquitetura do Keras.

---

## 🧠 Fase 2: Modelagem e Fine-Tuning

🔗 **Acessar Notebook da Fase 2**

A arquitetura profunda foi desenvolvida utilizando **TensorFlow/Keras**.  
Para garantir melhor performance e evitar overfitting, foi utilizada busca automatizada de hiperparâmetros com **KerasTuner**.

### 🔧 Hiperparâmetros do Modelo Final

- Camadas LSTM: 2 (64 neurônios cada)
- Camadas de Dropout: 2
- Otimizador: Adam
- Learning Rate: 0.01

---

## 📊 Análise de Resultados e Métricas

Avaliação realizada com dados de validação não vistos durante o treinamento.

- **MAE:** 1.195,11 pontos  
- **RMSE:** 1.645,02 pontos  
- **MAPE:** 0.84%

### 📌 Discussão Técnica

O MAPE de 0.84% indica erro relativo extremamente baixo, confirmando a capacidade do modelo de mapear a magnitude do índice.

O modelo captura bem a tendência geral do ativo, porém apresenta comportamento esperado de **lag (atraso)** em relação ao preço real, característico da minimização do erro quadrático (MSE) em séries temporais financeiras sob a hipótese de **Random Walk**.

A acurácia direcional foi de **49.85%**.

Para aplicações práticas em Trading, a saída do modelo **não deve ser utilizada isoladamente de forma direcional**, mas sim como:

> Filtro de Viés (Directional Bias)

Podendo validar setups técnicos de Swing Trade em conjunto com dados exógenos e macroeconômicos.

---

## 🚀 Fase 3 e 4: Deploy e Monitoramento

A inferência foi encapsulada em uma API desenvolvida com **FastAPI**.

O serviço:

- Recebe um payload com os últimos 60 preços de fechamento
- Aplica a transformação inversa do scaler
- Retorna a predição para o próximo pregão

### Monitoramento

A API possui rota `/metrics` para monitoramento de:

- Uso de CPU
- Uso de Memória do host/container

---

## 🐳 Como rodar a API localmente via Docker

Certifique-se de ter o Docker instalado.

Execute na raiz do diretório `api_ibov`:

```bash
# 1. Construir a imagem
docker build -t ibov-api .

# 2. Executar o container
docker run -p 8000:8000 ibov-api
```

Acesse a documentação interativa (Swagger UI):

```
http://localhost:8000/docs
```

## Acesse a aplicação na web via Render

https://deep-learning-techchallenge4-fiap.onrender.com/

---