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

    def remover_codigos_invalidos(self):
        antes = len(self.dados)
        self.dados = self.dados[
            (self.dados["HighBP"] != 9) & (self.dados["Age"] != 99)
        ]
        removidas = antes - len(self.dados)
        logger.info("Linhas com códigos inválidos removidas: %d", removidas)
        return self