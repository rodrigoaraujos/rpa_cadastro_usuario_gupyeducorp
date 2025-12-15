import logging

from config.settings import Settings
from abstract.join_login_base import JoinLoginBase
from playwright.sync_api import Page

# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def login_join(page: Page, settings: Settings) -> int:
    logger = logging.getLogger(settings.BOT_NAME)

    join = JoinLoginBase(settings, page)  # TODO: PASSAR A PÁGINA DO PLAYWRIGHT AQUI
    join.type('[name="username"]', settings.LOGIN_JOIN)
    join.wait_selector('[name="password"]')
    page.locator('[name="password"]').click()
    join.type('[name="password"]', settings.SENHA_JOIN)
    breakpoint()
    join.click('[type="submit"]')
    # exemplo: join.type(join.input_usuario, "meu_usuario")