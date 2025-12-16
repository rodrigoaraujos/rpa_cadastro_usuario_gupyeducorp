import re
import pytest
from playwright.sync_api import Page, expect

from config.settings import GupySettings, Settings
from entities.dto_example import GupyConfig
from use_cases.login_gupy_use_case import login_gupy
from use_cases.login_join_use_case import login_join

@pytest.fixture
def settings():
    return Settings()

def test_inicial(page:Page, settings:Settings):
    # page.goto("https://joinrh.net/ng25_11_3_2/pt-BR/c/login")
    # login_join(page, settings)
    # page.goto("https://idp.app.gupy.io/realms/gupy/protocol/openid-connect/auth?client_id=niduu-web&redirect_uri=https%3A%2F%2Fniduu.com%2Faccounts%2Fprofiles%3Fredirect%3D%2Fadmin%2F&state=ee6f5738-e0fc-4085-b2ec-c39e1033c37f&response_mode=fragment&response_type=code&scope=openid&nonce=1d84ff31-51b1-4aa5-acc7-979766bd5db1&login_hint=93431314023&code_challenge=8HkeJhjXmExwoHDyS556j2Y9fJi0eizUwMmcLGocrzQ&code_challenge_method=S256")
    page.goto(settings.URL_GUPY)
    gupy_settings = GupySettings()
    gupy_config = GupyConfig(cpf=gupy_settings.cpf, senha=gupy_settings.senha)  
    login_gupy(page, gupy_settings.cpf, gupy_settings.senha)
