from abstract.playwright_base import PlaywrightBase
from config.settings import Settings

class GupyLoginBase(PlaywrightBase):
    def __init__(self, settings: Settings, page):
        super().__init__(settings, page)
        """Classe utilizada de interface para ids de login guypy educorp"""

        # TODO: PREENCHER OS SELECTORS DE LOGIN DA GUPY AQUI

        self.input_cpf = '[type="text"]'

        self.btn_continuar = '[class="n-button"]'

        self.input_usuario = '#username'

        self.input_password = '#password'

        self.select_idioma = '#LANGUAGE_SELECT'

        self.input_client = '#CLIENT_FIELD-inner'

        self.btn_login = '[type="submit"]'

        self.btn_login_data_sitekey = ''

        self.btn_area = '#meAreaHeaderButton'
