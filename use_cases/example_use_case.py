import logging

from config.settings import Settings
from entities.dto_example import somaDTO

# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def somar_numeros(soma_dto: somaDTO, settings: Settings) -> int:
    logger = logging.getLogger(settings.BOT_NAME)

    logger.info('iniciando a soma de %s + %s', soma_dto.a, soma_dto.b)

    resultado = soma_dto.a + soma_dto.b

    logger.info('resultado de %s + %s é %s', soma_dto.a, soma_dto.b, resultado)

    return resultado

