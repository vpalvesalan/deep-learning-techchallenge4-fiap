# Usa uma imagem base leve do Python 3.10
FROM python:3.10-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia os arquivos de dependências primeiro (para aproveitar cache do Docker)
COPY requirements.txt .

# Instala as bibliotecas necessárias
# O --no-cache-dir ajuda a manter a imagem final menor
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do código fonte e os modelos para dentro da imagem
COPY . .

# Expõe a porta 8000 (padrão do FastAPI/Uvicorn)
EXPOSE 8000

# Comando para iniciar a API quando o container rodar
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]