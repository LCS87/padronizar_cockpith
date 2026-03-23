"""Testes unitários para a camada de transformação."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pandas as pd
from transformer import transformar

MAPEAMENTO = {
    "DOCUMENTO": "DOCUMENTO",
    "CEP": "CEP",
    "NUMERO": "NUMERO",
    "TELEFONE1": "TELEFONE",
}


class TestTransformar:
    def test_renomeia_colunas_conforme_mapeamento(self):
        df = pd.DataFrame({
            "DOCUMENTO": ["12.069.228/0001-17"],
            "CEP": ["57300-340"],
            "NUMERO": [171.0],
            "TELEFONE1": ["(82) 99681-4142"],
        })
        resultado = transformar(df, MAPEAMENTO)
        assert list(resultado.columns) == ["DOCUMENTO", "CEP", "NUMERO", "TELEFONE"]

    def test_sanitiza_valores(self):
        df = pd.DataFrame({
            "DOCUMENTO": ["12.069.228/0001-17"],
            "CEP": ["57300-340"],
            "NUMERO": [171.0],
            "TELEFONE1": ["(82) 99681-4142"],
        })
        resultado = transformar(df, MAPEAMENTO)
        assert resultado["DOCUMENTO"].iloc[0] == "12069228000117"
        assert resultado["CEP"].iloc[0] == "57300340"
        assert resultado["NUMERO"].iloc[0] == "171"
        assert resultado["TELEFONE"].iloc[0] == "82996814142"

    def test_trata_valores_nulos(self):
        df = pd.DataFrame({
            "DOCUMENTO": [None],
            "CEP": [float("nan")],
            "NUMERO": ["nan"],
            "TELEFONE1": [""],
        })
        resultado = transformar(df, MAPEAMENTO)
        for col in resultado.columns:
            assert resultado[col].iloc[0] == ""
