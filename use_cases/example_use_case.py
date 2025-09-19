import logging

from entities.dto_example import somaDTO


def somar_numeros(soma_dto: somaDTO, settings):
    logger = logging.getLogger(settings.BOT_NAME)

    logger.info('iniciando a soma de %s + %s', soma_dto.a, soma_dto.b)

    resultado = soma_dto.a + soma_dto.b

    logger.info('resultado de %s + %s é %s', soma_dto.a, soma_dto.b, resultado)
