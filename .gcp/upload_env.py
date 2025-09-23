from pathlib import Path

from lib_core.configs.google_env import upload_env_file

if __name__ == '__main__':
    bot_name = Path().cwd().resolve().name.lower()
    upload_env_file(bot_name=bot_name)
