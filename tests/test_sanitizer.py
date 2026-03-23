"""Testes unitários para a camada de sanitização."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
import pandas as pd
from sanitizer import sanitizar_dado, limpar_nome_arquivo


class TestSanitizarDado:
    def test_remove_decimal_ponto_zero(self):
        assert sanitizar_dado(12345.0) == "12345"

    def test_remove_caracteres_nao_numericos(self):
        assert sanitizar_dado("(82) 99681-4142") == "82996814142"

    def test_retorna_vazio_para_nan(self):
        assert sanitizar_dado(float("nan")) == ""

    def test_retorna_vazio_para_none(self):
        assert sanitizar_dado(None) == ""

    def test_retorna_vazio_para_string_nan(self):
        assert sanitizar_dado("nan") == ""

    def test_retorna_vazio_para_string_vazia(self):
        assert sanitizar_dado("") == ""

    def test_cnpj_com_mascara(self):
        assert sanitizar_dado("12.069.228/0001-17") == "12069228000117"

    def test_cep_com_hifen(self):
        assert sanitizar_dado("57300-340") == "57300340"

    def test_inteiro_puro(self):
        assert sanitizar_dado(57300340) == "57300340"

    def test_string_numerica(self):
        assert sanitizar_dado("696175000185") == "696175000185"


class TestLimparNomeArquivo:
    def test_remove_espacos_e_hifen(self):
        assert limpar_nome_arquivo("AL - cockpith.xlsx") == "AL_cockpith.csv"

    def test_troca_extensao_para_csv(self):
        assert limpar_nome_arquivo("PE- cockpith.xlsx") == "PE_cockpith.csv"

    def test_nome_sem_espacos(self):
        assert limpar_nome_arquivo("BA_cockpith.xlsx") == "BA_cockpith.csv"

    def test_multiplos_separadores(self):
        result = limpar_nome_arquivo("RN  --  cockpith.xlsx")
        assert result.endswith(".csv")
        assert "__" not in result
