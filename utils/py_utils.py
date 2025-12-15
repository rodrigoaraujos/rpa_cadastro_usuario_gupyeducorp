from pathlib import Path
from twocaptcha import TwoCaptcha
from config.settings import Settings


# Utilize essa camada para utilidades.
# Um bom exemplo são essas funções abaixo.
# elas deixam o código mais legível e evitam repetição.

# isso realmente não é apenas para funções de arquivo
# utilize para qualquer função que seja utilitária
# se for o caso divida arquivos em utils diferentes
# exemplo arquivo para utils de arquivos (path)
# arquivo para utils de matemática. etc.


def obter_nome_arquivo(path: str) -> str:
    """
    Função para obter o nome do arquivo sem a extensão
    """
    return Path(path).stem


def obter_nome_arquivo_com_extensao(path: str) -> str:
    """
    Função para obter o nome do arquivo com a extensão.
    """
    return Path(path).name


def to_br_date(value):
    if value is None:
        return ''
    if hasattr(value, 'strftime') and callable(value.strftime):
        return value.strftime('%d.%m.%Y')
    return str(value)

def resolver_captcha(token, url, data_sitekey):
    solver = TwoCaptcha(token)
    return solver.recaptcha(data_sitekey,url)
