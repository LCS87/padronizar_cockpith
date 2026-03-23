"""Testes unitários para a camada de leitura e validação de schema."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
import pandas as pd
from pathlib import Path
from unittest.mock import patch, MagicMock
from reader import ler_excel, SchemaError


COLUNAS_VALIDAS = ["DOCUMENTO", "CEP", "NUMERO", "TELEFONE1"]


def _mock_df(colunas: list[str]) -> pd.DataFrame:
    return pd.DataFrame({c: ["123"] for c in colunas})


class TestLerExcel:
    def test_levanta_file_not_found_se_arquivo_inexistente(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            ler_excel(tmp_path / "inexistente.xlsx", COLUNAS_VALIDAS)

    def test_levanta_schema_error_se_coluna_ausente(self, tmp_path):
        path = tmp_path / "teste.xlsx"
        df = _mock_df(["DOCUMENTO", "CEP"])  # faltam NUMERO e TELEFONE1
        df.to_excel(path, index=False)

        with pytest.raises(SchemaError) as exc_info:
            ler_excel(path, COLUNAS_VALIDAS)

        assert "NUMERO" in str(exc_info.value)
        assert "TELEFONE1" in str(exc_info.value)

    def test_retorna_apenas_colunas_esperadas(self, tmp_path):
        path = tmp_path / "teste.xlsx"
        colunas_extras = COLUNAS_VALIDAS + ["COLUNA_EXTRA", "OUTRA"]
        df = _mock_df(colunas_extras)
        df.to_excel(path, index=False)

        resultado = ler_excel(path, COLUNAS_VALIDAS)
        assert list(resultado.columns) == COLUNAS_VALIDAS

    def test_leitura_bem_sucedida(self, tmp_path):
        path = tmp_path / "teste.xlsx"
        df = _mock_df(COLUNAS_VALIDAS)
        df.to_excel(path, index=False)

        resultado = ler_excel(path, COLUNAS_VALIDAS)
        assert len(resultado) == 1
