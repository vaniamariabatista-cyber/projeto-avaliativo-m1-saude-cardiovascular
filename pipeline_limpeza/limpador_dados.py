import logging

logger = logging.getLogger(__name__)


class LimpadorDados:
    """Aplica as regras de limpeza na base."""

    def __init__(self, dados):
        self.dados = dados.copy()

    def remover_duplicatas(self):
        antes = len(self.dados)
        self.dados = self.dados.drop_duplicates()
        removidas = antes - len(self.dados)
        logger.info("Duplicatas removidas: %d", removidas)
        return self