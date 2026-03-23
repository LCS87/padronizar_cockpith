"""
Orquestrador do pipeline de processamento.
Coordena: descoberta -> leitura -> transformação -> escrita -> auditoria.
"""
import sys
from pathlib import Path

from config import INPUT_DIR, OUTPUT_DIR, COLUNAS_ORIGEM, COLUNAS_MAPEAMENTO
from logger import get_logger
from reader import ler_excel, SchemaError
from transformer import transformar
from writer import salvar_csv
from sanitizer import limpar_nome_arquivo

logger = get_logger("processor")


def descobrir_arquivos(diretorio: Path) -> list[Path]:
    """Retorna todos os .xlsx encontrados no diretório de entrada."""
    if not diretorio.exists():
        raise FileNotFoundError(f"Diretório de entrada não encontrado: {diretorio}")
    arquivos = list(diretorio.glob("*.xlsx"))
    logger.info("Encontrados %d arquivo(s) em '%s'", len(arquivos), diretorio)
    return arquivos


def processar_arquivo(path_in: Path, path_out: Path) -> None:
    """Pipeline completo para um único arquivo."""
    df_raw = ler_excel(path_in, COLUNAS_ORIGEM)
    df_final = transformar(df_raw, COLUNAS_MAPEAMENTO)
    checksum = salvar_csv(df_final, path_out)
    logger.info(
        "OK | %s -> %s | linhas=%d | sha256=%s",
        path_in.name, path_out.name, len(df_final), checksum[:12] + "..."
    )


def executar_pipeline() -> int:
    """
    Executa o pipeline completo para todos os arquivos.

    Returns:
        0 se todos os arquivos foram processados com sucesso.
        1 se houve ao menos uma falha.
    """
    logger.info("=== Início do pipeline ===")
    logger.info("INPUT_DIR : %s", INPUT_DIR)
    logger.info("OUTPUT_DIR: %s", OUTPUT_DIR)

    try:
        arquivos = descobrir_arquivos(INPUT_DIR)
    except FileNotFoundError as e:
        logger.critical("Diretório de entrada inválido: %s", e)
        return 1

    if not arquivos:
        logger.warning("Nenhum arquivo .xlsx encontrado. Encerrando.")
        return 0

    erros: list[str] = []

    for path_in in arquivos:
        nome_saida = limpar_nome_arquivo(path_in.name)
        path_out = OUTPUT_DIR / nome_saida
        try:
            processar_arquivo(path_in, path_out)
        except SchemaError as e:
            logger.error("Schema inválido — %s", e)
            erros.append(path_in.name)
        except FileNotFoundError as e:
            logger.error("Arquivo não encontrado — %s", e)
            erros.append(path_in.name)
        except Exception as e:
            logger.critical("Falha inesperada — %s: %s", path_in.name, e, exc_info=True)
            erros.append(path_in.name)

    total = len(arquivos)
    sucesso = total - len(erros)
    logger.info("=== Fim do pipeline: %d/%d processados com sucesso ===", sucesso, total)

    if erros:
        logger.warning("Arquivos com falha (%d): %s", len(erros), erros)
        return 1

    return 0
