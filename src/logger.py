"""
Logger estruturado centralizado.
Substitui todos os print() por logging com timestamp, nível e arquivo de auditoria.
"""
import logging
import sys
from config import LOG_FILE, LOG_LEVEL


def get_logger(name: str = "cockpith") -> logging.Logger:
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger  # evita duplicar handlers em re-imports

    logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))

    fmt = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(name)s — %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(fmt)
    logger.addHandler(console_handler)

    # Arquivo de auditoria
    try:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        file_handler.setFormatter(fmt)
        logger.addHandler(file_handler)
    except OSError as e:
        logger.warning("Não foi possível criar log em arquivo: %s", e)

    return logger
