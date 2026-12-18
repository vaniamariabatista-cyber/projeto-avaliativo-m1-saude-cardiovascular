import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)

class LeitorDados:
    def __init__(self, caminho):
        self.caminho = Path(caminho)

    def carregar(self):
        logger.info("Iniciando leitura de %s", self.caminho)

        if not self.caminho.exists():
            logger.error("Arquivo não encontrado: %s", self.caminho)
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho}")

        df = pd.read_csv(self.caminho)

        if df.empty:
            logger.error("O arquivo está vazio: %s", self.caminho)
            raise ValueError("O arquivo está vazio.")

        linhas, colunas = df.shape
        logger.info("Arquivo carregado: %d linhas e %d colunas", linhas, colunas)
        return df

    
