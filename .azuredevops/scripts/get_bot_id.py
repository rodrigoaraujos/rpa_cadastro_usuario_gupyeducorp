import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[2]
data = tomllib.loads((root / 'pyproject.toml').read_text(encoding='utf-8'))

bot_id = (
    data.get('project', {}).get('name')
    or data.get('tool', {}).get('poetry', {}).get('name')
    or ''
).lower()

if 'template' in bot_id or not bot_id:
    raise ValueError('Bot ID not configured in pyproject.toml')
print(bot_id)
