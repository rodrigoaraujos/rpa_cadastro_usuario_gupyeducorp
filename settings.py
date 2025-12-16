import sys
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=r'.env',
        env_file_encoding='utf-8',
    )

    BOT_NAME: str = Field(
        default_factory=lambda: Path(sys.modules['__main__'].__file__)
        .resolve()
        .parent.name
    )

    # BASICS
    LOCAL_PATH_BASE: str = 'C:\\Arquivos\\envs\\'
    PROJECT_PATH_BASE: str = '.'

    # BOTCITY
    MAESTRO_SERVER: str = 'https://valgroup.botcity.dev'
    MAESTRO_LOGIN: str | None = None
    MAESTRO_KEY: str | None = None

    BOTCITY_AUTOMATION_LABEL: str | None = 'template'
    BOTCITY_PARAMS_FILE: str | None = None

    # N8N
    URL_REPORT_N8N: str = 'https://n8n.valgroupco.com/webhook/f4752f4c-13f8-4973-8075-aa534bcecc92'
