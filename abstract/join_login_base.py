from abstract.playwright_base import PlaywrightBase
from config.settings import Settings


class JoinLoginBase(PlaywrightBase):
    def __init__(self, settings: Settings, page):
        super().__init__(settings, page)
        """Classe utilizada de interface para ids de login guypy educorp"""

        # TODO: PREENCHER OS SELECTORS DE LOGIN DA JOIN AQUI

        self.input_usuario = '[name="username"]'

        self.input_password = '[name="password"]'

        self.select_idioma = '#LANGUAGE_SELECT'

        self.input_client = '#CLIENT_FIELD-inner'

        self.btn_login = '[type="submit"]'

        self.btn_area = '#meAreaHeaderButton'


