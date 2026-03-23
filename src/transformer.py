"""
Camada de transformação — aplica sanitização e renomeia colunas conforme o mapeamento.
"""
import pandas as pd
from sanitizer import sanitizar_dado


def transformar(df: pd.DataFrame, mapeamento: dict[str, str]) -> pd.DataFrame:
    """
    Aplica sanitização em todas as colunas e renomeia conforme o mapeamento.

    Args:
        df: DataFrame com as colunas originais
        mapeamento: dict {coluna_origem: coluna_destino}

    Returns:
        Novo DataFrame com colunas renomeadas e dados sanitizados
    """
    df_out = pd.DataFrame()
    for col_origem, col_destino in mapeamento.items():
        df_out[col_destino] = df[col_origem].apply(sanitizar_dado)
    return df_out
