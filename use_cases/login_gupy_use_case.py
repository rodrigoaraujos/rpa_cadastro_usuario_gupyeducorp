import logging

from config.settings import Settings
from abstract.gupy_login_base import GupyLoginBase
from playwright.sync_api import Page
from entities.dto_example import GupyConfig

from utils.resolve_captcha import resolver_captcha


# Essa camada é responsável pela maioria das regras de negócio
# utilize-a para criar arquivos.py que atendam cada caso de uso
# lembre-se de respeitar a responsabilidade única de cada arquivo
# e de cada função


def login_gupy(page, user, password):
    # CPF
    page.locator("//div[1]/div[1]/div[1]/form/div/input").fill(user)

    # Botão continuar
    page.locator(
        '//*[@id="app"]/div/div/div/div[1]/div[1]/div[1]/form/button'
    ).click()

    # Senha
    page.locator("#password").fill(password)

    # Botão de login (contém o data-sitekey)
    btn_element = page.locator('//*[@id="kc-form-login"]/button')

    data_site = btn_element.get_attribute("data-sitekey")

    captcha = resolver_captcha(data_site, page.url)

    # Injetar g-recaptcha-response
    page.evaluate(
        """(captcha) => {
            document.getElementById("g-recaptcha-response").value = captcha;
        }""",
        captcha,
    )

    breakpoint()
    btn_element.click()