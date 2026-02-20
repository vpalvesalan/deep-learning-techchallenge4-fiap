from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import uvicorn
import psutil # Para monitoramento de recursos
import numpy as np
import utils

# Inicializa a aplicação FastAPI
app = FastAPI(
    title="IBOV Predictor API",
    description="API de Deep Learning para prever o fechamento do IBOV - FIAP - TechChallenge4",
    version="1.0.0"
)

# Carrega Modelo e Scaler na memória assim que a API inicia
# Isso evita lentidão de carregar disco a cada requisição
MODEL, SCALER = utils.load_artifacts()

# --- Definição dos Schemas de Entrada (Validação) ---
class InputData(BaseModel):
    # O usuário deve enviar exatos 60 dias de preços
    prices: List[float] = Field(
        ..., 
        min_length=60, 
        max_length=60, 
        description="Lista com os últimos 60 preços de fechamento (float)."
    )

class PredictionOutput(BaseModel):
    prediction: float
    message: str

# --- Rotas da API ---

@app.get("/")
def home():
    return {"status": "online", "message": "Bem-vindo à API do Tech Challenge Fase 4"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data: InputData):
    """
    Endpoint principal: Recebe 60 preços passados e retorna a previsão do próximo dia.
    """
    try:
        # 1. Pré-processamento (Normalização e Reshape)
        processed_data = utils.preprocess_input(data.prices, SCALER)
        
        # 2. Inferência (O modelo retorna um valor normalizado entre 0 e 1)
        normalized_prediction = MODEL.predict(processed_data)
        
        # 3. Pós-processamento (Inverte a escala para voltar ao valor em Pontos/Reais)
        real_prediction = SCALER.inverse_transform(normalized_prediction)
        
        # Extrai o valor float do array numpy
        result_value = float(real_prediction[0][0])
        
        return {
            "prediction": round(result_value, 2),
            "message": "Previsão realizada com sucesso."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/metrics")
def get_metrics():
    """
    Endpoint de Monitoramento:
    Retorna o uso de CPU e Memória do container para monitorar a saúde da API.
    """
    return {
        "cpu_usage_percent": psutil.cpu_percent(),
        "memory_usage_percent": psutil.virtual_memory().percent,
        "api_status": "healthy"
    }

# Bloco para rodar localmente com: python app.py
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)