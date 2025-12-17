from lib_core.frameworks.bot_framework import BotBaseFramework

from config.settings import Settings
from entities.dto_example import somaDTO
from use_cases.gupy_login_use_case import somar_numeros

# Primeiro vá em projects.toml e altere o nome do projeto
# para o nome do seu bot em letras minúsculas e sem espaços
# Exemplo: template_dev
# sim é o mesmo nome da pasta do projeto


class MeuBot(BotBaseFramework):
    # Lembre-se de sempre chamar o super().__init__()
    # para garantir que tudo seja inicializado corretamente
    # Sempre utilizem o BotBaseFramework como super classe
    # Ele já traz toda a estrutura necessária para o bot rodar
    # e facilita a manutenção do código
    # Já estão disponiveis:
    # self.logger -> para logs
    # self.report -> para o monitor
    # self.settings -> para as configurações
    # self.maestro -> para interagir com o maestro
    def __init__(self):
        self.itens_sucesso = 0
        self.itens_falha = 0
        super().__init__(Settings())

    def foo(self):
        # Instale o gerenciador de pacote\projeto UV: pip install uv

        # para sincronizar as dependências do projeto digite no console:
        # uv sync
        # isso instalará todas as libs do pyproject.toml e
        # criará o ambiente virtual

        # para lint digite no console: task lint
        # isso listará todos os erros no console.

        # para auto formatação digite task format
        # isso te ajudara com alguns linteres

        # para testes se for o caso e espero que seja :)
        # digite no console task test

        # PARA GERAR O REQUIREMENTS DA BOTCITY DIGITE NO CONSOLE:
        # task export_requirements
        # isso gerará o requirements.txt com as libs usadas no projeto

        # PARA UPLOAD DO .ENV NO GCP DIGITE NO CONSOLE:
        # task upload_env
        # isso fará o upload do .env para o secret manager.
        # faça isso sempre que atualizar o .env
        # utilize para hml também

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
