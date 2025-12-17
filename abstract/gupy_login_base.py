from abstract.playwright_base import PlaywrightBase
from config.settings import Settings

class GupyLoginBase(PlaywrightBase):
    def __init__(self, settings: Settings, page):
        super().__init__(settings, page)
        """Classe utilizada de interface para ids de login guypy educorp"""

        # TODO: PREENCHER OS SELECTORS DE LOGIN DA GUPY AQUI

        self.URL = "https://niduu.com/admin/"

        self.input_cpf = '//*[@id="app"]/div/div/div/div[1]/div[1]/div[1]/form/div/input'

        self.btn_continuar = '//*[@id="app"]/div/div/div/div[1]/div[1]/div[1]/form/button'

        self.input_usuario = '//*[@id="username"]'

        self.input_password = '//*[@id="password"]'

        self.btn_login = '//*[@id="kc-form-login"]/button'

        self.recaptcha_sitekey = '6LcEhf8ZAAAAAOfYkqlZkCElDMyttbwsNuxSFU69'

        self.select_idioma = '#LANGUAGE_SELECT'

        self.input_client = '#CLIENT_FIELD-inner'

        self.btn_area = '#meAreaHeaderButton'

        self.recaptcha_action = "submit"
