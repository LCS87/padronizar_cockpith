"""
Configuração centralizada via variáveis de ambiente.
Todas as constantes do projeto vivem aqui — nunca hardcoded no código.
"""
import os
from pathlib import Path

# --- Diretórios ---
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = Path(os.getenv("INPUT_DIR", str(BASE_DIR / "raw_data")))
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", str(BASE_DIR / "data_processed")))

# --- Schema esperado do XLSX ---
# Mapeamento: coluna_origem -> coluna_destino
COLUNAS_MAPEAMENTO: dict[str, str] = {
    "DOCUMENTO": "DOCUMENTO",
    "CEP": "CEP",
    "NUMERO": "NUMERO",
    "TELEFONE1": "TELEFONE",
}

COLUNAS_ORIGEM: list[str] = list(COLUNAS_MAPEAMENTO.keys())

# --- CSV de saída ---
CSV_SEPARADOR = ","
CSV_ENCODING = "utf-8"

# --- Logging ---
LOG_FILE = Path(os.getenv("LOG_FILE", str(BASE_DIR / "auditoria.log")))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
