import numpy as np
import joblib
from tensorflow.keras.models import load_model

def load_artifacts():
    """
    Carrega o modelo treinado e o scaler salvos anteriormente.
    """
    try:
        model = load_model("modelo_lstm_ibov.keras")
        scaler = joblib.load("scaler_ibov.joblib")
        return model, scaler
    except Exception as e:
        raise RuntimeError(f"Erro ao carregar artefatos do modelo: {str(e)}")

def preprocess_input(data_list, scaler):
    """
    Transforma a lista de 60 floats recebida da API no formato 
    esperado pelo modelo LSTM (samples, time_steps, features).
    """
    # 1. Converte para array numpy 2D (60 linhas, 1 coluna)
    np_data = np.array(data_list).reshape(-1, 1)
    
    # 2. Aplica a normalização (escala de 0 a 1) usando o scaler treinado
    scaled_data = scaler.transform(np_data)
    
    # 3. Redimensiona para 3D: (1 amostra, 60 timesteps, 1 feature)
    # Isso satisfaz a entrada da camada LSTM
    final_input = scaled_data.reshape(1, 60, 1)
    
    return final_input