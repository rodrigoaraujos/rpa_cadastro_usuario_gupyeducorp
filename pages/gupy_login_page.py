from abstract.gupy_login_base import GupyLoginBase
from abstract.playwright_base import PlaywrightBase

class GupyLoginPage(GupyLoginBase):
    def __init__(self, base:PlaywrightBase):
        self.base = base
    
    def acessar(self):
        self.base.navigate(self.URL)

    def realizar_login_gupy(self, cpf, password):
        self.base.type(self.input_cpf, cpf)
        self.base.click(self.btn_continuar)
        self.base.type(self.input_password, password)

        self.base.resolver_recaptcha_v3(
            site_key=self.recaptcha_sitekey,
            site_url=self.URL,
            action=self.recaptcha_action
        )

        self.base.click(self.btn_login)