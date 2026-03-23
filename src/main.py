"""
Ponto de entrada da aplicação.
Responsabilidade única: iniciar o pipeline e propagar o exit code.
"""
import sys
from processor import executar_pipeline

if __name__ == "__main__":
    sys.exit(executar_pipeline())
