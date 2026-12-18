import logging
from pathlib import Path

def configurar_log(arquivo="logs/pipeline.log"):
    Path(arquivo).parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(arquivo, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )