from pathlib import Path

from lib_core.configs.settings import Settings as core_settings
from pydantic_settings import SettingsConfigDict


class Settings(core_settings):
    model_config = SettingsConfigDict(
        env_file=r'.env',
        env_file_encoding='utf-8',
        extra='allow',
    )
    BOT_NAME: str = Path().cwd().resolve().name.lower()
