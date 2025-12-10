import logging

from config.settings import Settings
from entities.dto_example import somaDTO
from abstract.gupy_login_base import GupyLoginBase

# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def login_gupy(settings: Settings) -> int:
    logger = logging.getLogger(settings.BOT_NAME)

    gupy = GupyLoginBase(settings, None)  # TODO: PASSAR A PÁGINA DO PLAYWRIGHT AQUI

    gupy.type("veja a função e passe o necessário")
    # exemplo: gupy.type(gupy.input_usuario, "meu_usuario")