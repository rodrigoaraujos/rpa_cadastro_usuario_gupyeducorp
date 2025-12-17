from config.settings import Settings
from entities.gupy_user import GupyConfig
from entities.join_user import JoinConfig


def create_gupy_credentials():
    return GupyConfig(
        user=Settings.LOGIN_GUPY,
        password=Settings.SENHA_GUPY
    )
    
def create_join_credentials():
    return JoinConfig(
        user=Settings.LOGIN_JOIN,
        password=Settings.SENHA_JOIN
    )