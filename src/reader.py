"""
Camada de leitura — responsável apenas por ler e validar o schema do Excel.
Lança exceções tipadas para que o orquestrador decida o que fazer.
"""
from pathlib import Path
import pandas as pd
from logger import get_logger

logger = get_logger("reader")


class SchemaError(ValueError):
    """Levantada quando o arquivo não possui as colunas esperadas."""
    pass


def ler_excel(path: Path, colunas_esperadas: list[str]) -> pd.DataFrame:
    """
    Lê o arquivo Excel e valida se as colunas esperadas estão presentes.

    Args:
        path: Caminho para o arquivo .xlsx
        colunas_esperadas: Lista de nomes de colunas obrigatórias

    Returns:
        DataFrame com apenas as colunas esperadas

    Raises:
        SchemaError: Se alguma coluna obrigatória estiver ausente
        FileNotFoundError: Se o arquivo não existir
    """
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    logger.debug("Lendo arquivo: %s", path.name)
    df = pd.read_excel(path, engine="openpyxl")

    colunas_ausentes = [c for c in colunas_esperadas if c not in df.columns]
    if colunas_ausentes:
        raise SchemaError(
            f"Colunas ausentes em '{path.name}': {colunas_ausentes}. "
            f"Colunas encontradas: {list(df.columns)}"
        )

    return df[colunas_esperadas]
