import logging

from playwright.sync_api import Page, sync_playwright

from lib_sap.config.settings import Settings


class PlaywrightManager:
    def __init__(self, settings: Settings, headless: bool = False):
        self.settings = settings
        self.headless = headless
        self.logger = logging.getLogger(settings.BOT_NAME)
        self.playwright = None
        self.browser = None

    def start(self):
        try:
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=self.headless)
            self.logger.info('Playwright e navegador iniciados.')
        except Exception as e:
            self.logger.error(f'Erro ao iniciar Playwright: {e}')
            raise

    def new_page(self) -> Page:
        try:
            if not self.browser:
                raise RuntimeError('Navegador não iniciado.')
            page = self.browser.new_page()
            page.set_default_timeout(self.settings.TIMEOUT_SAP)
            return page
        except Exception as e:
            self.logger.error(f'Erro ao abrir nova página: {e}')
            raise

    def stop(self):
        try:
            if self.browser:
                self.browser.close()
                self.logger.info('Navegador fechado.')
            if self.playwright:
                self.playwright.stop()
                self.logger.info('Playwright encerrado.')
        except Exception as e:
            self.logger.error(f'Erro ao encerrar o Playwright: {e}')
            raise
