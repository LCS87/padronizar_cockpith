"""
Camada de sanitização de dados — responsabilidade única.
Toda lógica de limpeza/transformação de valores vive aqui.
"""
import re
import pandas as pd


def sanitizar_dado(valor) -> str:
    """
    Remove decimais .0, espaços e caracteres não-numéricos.
    Retorna string vazia para valores nulos ou NaN.
    """
    if pd.isna(valor) or str(valor).strip().lower() in ("nan", "none", ""):
        return ""

    # Remove sufixo .0 gerado pelo pandas ao ler inteiros do Excel
    # Usa regex para remover apenas o padrão exato ".<dígitos>" no final da string
    import re as _re
    texto = _re.sub(r'\.\d+$', '', str(valor))

    # Mantém apenas dígitos
    return re.sub(r"\D", "", texto)


def limpar_nome_arquivo(nome: str) -> str:
    """
    Normaliza o nome do arquivo para uso seguro no sistema de arquivos.
    Ex: 'AL - cockpith.xlsx' -> 'AL_cockpith.csv'
    """
    import os
    nome_base = os.path.splitext(nome)[0]
    nome_limpo = re.sub(r"[^\w]", "_", nome_base)
    nome_limpo = re.sub(r"_+", "_", nome_limpo).strip("_")
    return f"{nome_limpo}.csv"
