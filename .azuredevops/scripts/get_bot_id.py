import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
bot_id = str(ROOT_DIR.name).lower()
sys.path.insert(0, str(ROOT_DIR))

print(bot_id)
