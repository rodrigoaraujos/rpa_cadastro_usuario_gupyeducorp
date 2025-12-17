import pytest
from playwright.sync_api import sync_playwright

from config.settings import Settings
from abstract.playwright_base import PlaywrightBase
from pages.gupy_login_page import GupyLoginPage
from use_cases.gupy_login_use_case import executar_login_gupy
from entities.gupy_user import GupyConfig
from abstract.recaptcha_v3_solver import RecaptchaV3Solver

@pytest.mark.e2e
def test_login_gupy_real():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        settings = Settings()
        recaptcha_solver = RecaptchaV3Solver(
            api_key=settings.API_KEY_TWO_CAPTCHA
        )

        base = PlaywrightBase(
                settings = settings,
                page = page
            )
        
        gupy_page = GupyLoginPage(base)
        credentials = GupyConfig(
            cpf = settings.LOGIN_GUPY,
            senha = settings.SENHA_GUPY
        )

        executar_login_gupy(gupy_page)
        breakpoint()
        browser.close()