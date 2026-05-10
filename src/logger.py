import logging
import sys
from pathlib import Path
from rich.logging import RichHandler

def get_logger(name: str = "nlp-summarizer"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Evitar duplicados si se llama varias veces
    if not logger.handlers:
        # 1. Handler para Consola (Rich)
        console_handler = RichHandler(rich_tracebacks=True, show_time=True)
        
        # 2. Handler para Archivo
        log_path = Path("logs/app.log")
        log_path.parent.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger