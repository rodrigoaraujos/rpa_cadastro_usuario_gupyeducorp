import logging
from functools import wraps

from playwright.sync_api import ElementHandle, Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from abstract.recaptcha_v3_solver import RecaptchaV3Solver

from config.settings import Settings



def wait_loading_disappear():
    """Decorador que espera o carregamento padrão do sap"""

    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            try:
                self.page.wait_for_timeout(1000)
                loading_selector = '#ur-loading-box' # TODO: COLOCAR O ID DO CARRECAMENTO DA GUPY AQUI
                locator = self.frame.locator(loading_selector) if self.frame else self.page.locator(loading_selector)

                if locator.count() > 0:
                    self.logger.debug('Aguardando loading desaparecer...')
                    locator.wait_for(state='hidden', timeout=self.settings.TIMEOUT_LOADING)
                    self.logger.debug('Loading desapareceu.')
                else:
                    self.logger.debug('Loading não existe na página.')
            except PlaywrightTimeoutError:
                self.logger.warning(f'Timeout ao aguardar loading desaparecer após {self.settings.TIMEOUT_LOADING}ms')
            except Exception as e:
                self.logger.warning(f'Erro ao aguardar loading: {e}')

            return func(self, *args, **kwargs)

        return wrapper

    return decorator


class PlaywrightBase:
    def __init__(self, settings: Settings, page: Page, headless: bool = False):
        self.headless = headless
        self.settings = settings
        self.logger = logging.getLogger(self.settings.BOT_NAME)
        self.page = page
        self.frame = None

    def navigate(self, url: str):
        """Acessa uma URL."""
        self.logger.debug(f'Acessando: {url}')
        self.page.goto(url)

    def switch_to_frame(self, selector: str):
        self.frame = self.page.frame_locator(selector)
        return self.frame

    def switch_to_default(self):
        self.frame = None

    def wait_page(self):
        self.page.wait_for_load_state('load')
        self.page.wait_for_load_state('networkidle')
        self.page.wait_for_function("document.readyState === 'complete'")

    def _find_element(self, selector: str, timeout: int = 40000) -> ElementHandle | None:
        """Retorna o elemento real encontrado pelo seletor."""
        try:
            locator = self.frame.locator(selector) if self.frame else self.page.locator(selector)
            element = locator.element_handle(timeout=timeout)
            self.logger.debug(f'Elemento encontrado por seletor: {selector}')
            return element
        except PlaywrightTimeoutError:
            self.logger.error(f'Nenhum elemento encontrado para o seletor: {selector}')
            return None

    @wait_loading_disappear()
    def click_download(self, selector, timeout: int = 60000, file_name: str = None, event: bool = False):
        with self.page.expect_download(timeout=timeout) as download_info:
            self.click(selector, event=event)

        download = download_info.value
        save_path = download.path()
        print('Arquivo temporário:', save_path)
        file_name = file_name if file_name else download.suggested_filename
        download.save_as(file_name)

    def element_exists(self, seletor, timeout=2000):
        try:
            element = self._find_element(seletor, timeout=timeout)
            if element:
                element.wait_for_element_state('visible', timeout=timeout)
                return True
            return False
        except PlaywrightTimeoutError:
            return False
        except Exception as e:
            self.logger.error(f'Erro ao verificar existência do elemento {seletor}: {e}')
            return False

    def wait_selector(self, selector):
        try:
            self.page.wait_for_selector(selector, timeout=30000)
        except PlaywrightTimeoutError as e:
            raise Exception(f'tempo limite atingido para selector: {selector}erro: {e}')

    @wait_loading_disappear()
    def click(self, seletor: str, raise_error: bool = True, event: bool = False):
        """Clica em um elemento pelo seletor CSS."""
        try:
            if event:
                self.click_event(seletor)
                return
            element = self._find_element(seletor)
            if element:
                element.click()
            else:
                raise PlaywrightTimeoutError
            self.logger.debug(f'Clique em: {seletor}')
        except PlaywrightTimeoutError:
            self.logger.error(f'Elemento não encontrado para clique: {seletor}')
            if raise_error:
                raise Exception(f'Elemento não encontrado: {seletor}')

    @wait_loading_disappear()
    def click_event(self, selector: str):
        self.page.evaluate(
            """
            (selector) => {
                const btn = document.querySelector(selector);
                if (btn) {
                    btn.focus();
                    btn.dispatchEvent(new MouseEvent('mousedown', { bubbles: true }));
                    btn.dispatchEvent(new MouseEvent('mouseup', { bubbles: true }));
                    btn.click();
                }
            }
            """,
            selector,
        )

    @wait_loading_disappear()
    def type(self, seletor: str, texto: str, limpar: bool = False):
        """Preenche um campo de texto."""
        try:
            element = self._find_element(seletor)
            if element:
                if limpar:
                    element.fill(texto)
                else:
                    element.type(texto)
            else:
                raise PlaywrightTimeoutError

            self.logger.debug(f"Digitou '{texto}' em {seletor}")
        except PlaywrightTimeoutError:
            self.logger.error(f'Campo não encontrado: {seletor}')
            raise Exception(f'Campo não encontrado: {seletor}')

    def _find_by_text(self, texto: str):
        """Retorna o primeiro elemento que contém o texto informado."""
        try:
            elemento = self.page.get_by_text(texto)
            self.logger.debug(f"Elemento encontrado por texto: '{texto}'")
            return elemento
        except PlaywrightTimeoutError:
            self.logger.error(f"Nenhum elemento contém o texto: '{texto}'")
            return None

    def _find_by_name(self, nome: str):
        """Retorna o elemento localizado pelo atributo name."""
        try:
            elemento = self.page.locator(f"[name='{nome}']")
            self.logger.debug(f"Elemento encontrado por name: '{nome}'")
            return elemento
        except PlaywrightTimeoutError:
            self.logger.error(f"Nenhum elemento com name: '{nome}'")
            return None

    def click_by_text(self, texto: str):
        self._find_by_text(texto).click()

    def get_text(self, seletor: str):
        """Obtém o texto interno de um elemento."""
        try:
            element = self._find_element(seletor)
            if element:
                texto = element.inner_text()
            else:
                raise PlaywrightTimeoutError
            self.logger.debug(f'Texto obtido de {seletor}: {texto}')
            return texto
        except PlaywrightTimeoutError:
            self.logger.error(f'Elemento não encontrado para leitura: {seletor}')
            return ''

    def get_value(self, seletor: str):
        """Obtém o texto interno de um elemento."""
        try:
            element = self._find_element(seletor)
            if element:
                value = element.get_attribute('value')
            else:
                value = f'elemento `{seletor}` não encontrado'
            self.logger.debug(f'Texto obtido de {seletor}: {value}')
            return value
        except PlaywrightTimeoutError:
            self.logger.error(f'Elemento não encontrado para leitura: {seletor}')
            return ''


    def get_attr(self, seletor: str, attr: str):
        try:
            element = self._find_element(seletor)
            if element:
                attribute = element.get_attribute(attr)
            else:
                attribute = f'elemento `{seletor}` não encontrado'
            self.logger.debug(f'Texto obtido de {seletor}: {attribute}')
            return attribute
        except PlaywrightTimeoutError:
            self.logger.error(f'Elemento não encontrado para leitura: {seletor}')
            return ''


    @wait_loading_disappear()
    def wait_for_element(self, seletor: str, timeout: int = 50000, raise_error: bool = True) -> bool:
        """Espera até que um elemento esteja visível na página."""
        try:
            element = self._find_element(seletor, timeout=timeout)
            element.wait_for_element_state('stable', timeout=timeout)
            element.wait_for_element_state('enabled', timeout=timeout)
            self.logger.debug(f'Elemento visível: {seletor}')
            return True
        except PlaywrightTimeoutError:
            self.logger.error(f'Tempo esgotado esperando pelo elemento: {seletor}')
            if raise_error:
                raise Exception(f'Tempo esgotado de {timeout} esperando pelo elemento: {seletor}')
            return False

    def select(self, seletor: str, valor: str):
        """Seleciona uma opção em um dropdown."""
        try:
            self.page.select_option(seletor, valor)
            self.logger.debug(f"Selecionou '{valor}' em {seletor}")
        except PlaywrightTimeoutError:
            self.logger.error(f'Dropdown não encontrado: {seletor}')

    def resolver_recaptcha_v3(self, site_key, site_url, action="submit"):
        token = self.resolver_recaptcha(
            site_key=site_key,
            site_url=site_url,
            action=action
        )

        self.page.evaluate(
            """(token) => {
                document.getElementById("g-recaptcha-response").innerHTML = token;
            }""", token
        )