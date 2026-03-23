"""
Camada de escrita — responsável por persistir o DataFrame como CSV
e gerar o checksum SHA-256 para garantia de integridade (LGPD Art. 46).
"""
import hashlib
from pathlib import Path
import pandas as pd
from logger import get_logger
from config import CSV_SEPARADOR, CSV_ENCODING

logger = get_logger("writer")


def salvar_csv(df: pd.DataFrame, path: Path) -> str:
    """
    Salva o DataFrame como CSV e retorna o hash SHA-256 do arquivo gerado.

    Args:
        df: DataFrame transformado
        path: Caminho de destino do CSV

    Returns:
        Hash SHA-256 do arquivo salvo (para log de auditoria)
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, sep=CSV_SEPARADOR, encoding=CSV_ENCODING)

    checksum = _calcular_checksum(path)
    logger.debug("Checksum SHA-256 de '%s': %s", path.name, checksum)
    return checksum


def _calcular_checksum(path: Path) -> str:
    """Calcula SHA-256 do arquivo para verificação de integridade."""
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for bloco in iter(lambda: f.read(8192), b""):
            sha256.update(bloco)
    return sha256.hexdigest()
