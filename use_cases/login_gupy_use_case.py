import logging

from config.settings import Settings
from abstract.gupy_login_base import GupyLoginBase
from playwright.sync_api import Page
from entities.dto_example import GupyConfig

from utils.py_utils import resolver_captcha


# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def login_gupy(gupy_config:GupyConfig, page:Page, settings:Settings) -> int:

    logger = logging.getLogger(settings.BOT_NAME)

    gupy = GupyLoginBase(settings, page)  # TODO: PASSAR A PÁGINA DO PLAYWRIGHT AQUI
    gupy.wait_selector(gupy.input_cpf)
    gupy.type(gupy.input_cpf, gupy_config.cpf)
    gupy.wait_for_element(gupy.btn_continuar)
    gupy.click(gupy.btn_continuar)
    gupy.wait_for_element(gupy.input_usuario)
    gupy.type(gupy.input_password, gupy_config.senha)
    gupy.btn_login_data_sitekey = gupy.get_attr(gupy.btn_login,'data-sitekey')
    # gupy.btn_login_data_sitekey = page.locator(gupy.btn_login).get_attribute('data-sitekey')
    breakpoint()
    result_captcha = resolver_captcha(settings.TOKEN_TWOCAPTCHA, settings.URL_GUPY, gupy.btn_login_data_sitekey)
    gupy.click_event(gupy.btn_login)
    # exemplo: gupy.type(gupy.input_usuario, "meu_usuario")