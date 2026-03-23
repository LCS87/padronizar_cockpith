FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Diretórios de dados montados via volume em produção
RUN mkdir -p /app/raw_data /app/data_processed

ENV INPUT_DIR=/app/raw_data
ENV OUTPUT_DIR=/app/data_processed
ENV LOG_FILE=/app/auditoria.log
ENV LOG_LEVEL=INFO

CMD ["python", "src/main.py"]
