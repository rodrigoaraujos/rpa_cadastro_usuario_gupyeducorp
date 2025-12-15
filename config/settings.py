from pathlib import Path

from lib_core.configs.settings import Settings as core_settings
from pydantic import Field
from pydantic_settings import SettingsConfigDict


class Settings(core_settings):
    model_config = SettingsConfigDict(
        env_file=r'.env',
        env_file_encoding='utf-8',
        extra='allow',
    )
    BOT_NAME: str = Path().cwd().resolve().name.lower()
    LOGIN_JOIN: str
    SENHA_JOIN: str
    NOME_GUPY: str
    TOKEN_TWOCAPTCHA: str
    URL_GUPY: str



class GupySettings(core_settings):
    model_config = SettingsConfigDict(
        env_file=r'.env',
        env_file_encoding='utf-8',
        extra='allow',
    )
    cpf: str = Field(alias="LOGIN_GUPY")
    senha: str = Field(alias="SENHA_GUPY")

# settings = Settings()