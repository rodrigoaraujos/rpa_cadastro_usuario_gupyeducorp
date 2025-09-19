from lib_core.frameworks.bot_framework import BotBaseFramework

from config.settings import Settings
from entities.dto_example import somaDTO
from use_cases.example_use_case import somar_numeros


class MeuBot(BotBaseFramework):
    def __init__(self):
        self.itens_sucesso = 0
        self.itens_falha = 0
        super().__init__(Settings())

    def foo(self):
        # Instale o gerenciador de pacote\projeto UV: pip install uv
        # para lint digite no console: task lint
        # isso listará todos os erros no console.
        # para auto formatação digite task format
        # isso te ajudara com alguns linteres
        # para testes se for o caso e espero que seja :)
        # digite no console task test
        self.report.start()

        self.logger.debug('esse template ficou ótimo!')

        self.logger.info('olha um exemplo de info')

        self.logger.warning('olha o exemplo de warning')

        self.logger.error('olha o exemplo de error')

        soma_dto = somaDTO(a=1, b=2)
        somar_numeros(soma_dto=soma_dto, settings=self.settings)

        # isso já finaliza a task no maestro
        self.report.end(
            success=True,
            mensagem='sucesso no template',
            total_falhas=0,
            total_sucesso=4,
        )

        self.report.end(
            success=False,
            mensagem='erro no template',
            total_falhas=4,
            total_sucesso=0,
        )


if __name__ == '__main__':
    meu_bot = MeuBot()
    meu_bot.foo()
