import logging

from abstract.gupy_login_base import GupyLoginBase
from config.settings import Settings
# from abstract.gupy_login_base import GupyLoginBase
from playwright.sync_api import Page
from entities.dto_example import GupyConfig
from pages.gupy_login_page import GupyLoginPage

from utils.py_utils import resolver_captcha


# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def executar_login_gupy(base):
    gupy_login_page = GupyLoginPage(base)

    gupy_login_page.acessar(URL)
    gupy_login_page.realizar_login(
        Settings.LOGIN_GUPY,
        Settings.SENHA_GUPY
    )
