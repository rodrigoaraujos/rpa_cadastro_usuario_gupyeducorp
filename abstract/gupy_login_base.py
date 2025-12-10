from lib_sap.config.settings import Settings
from lib_sap.fiori.abstract.playwright_base import PlaywrightBase


class GupyLoginBase(PlaywrightBase):
    def __init__(self, settings: Settings, page):
        super().__init__(settings, page)
        """Classe utilizada de interface para ids de login guypy educorp"""

        # TODO: PREENCHER OS SELECTORS DE LOGIN DA GUPY AQUI

        self.input_usuario = '#USERNAME_FIELD-inner'

        self.input_password = '#PASSWORD_FIELD-inner'

        self.select_idioma = '#LANGUAGE_SELECT'

        self.input_client = '#CLIENT_FIELD-inner'

        self.btn_login = '#LOGIN_LINK'

        self.btn_area = '#meAreaHeaderButton'
