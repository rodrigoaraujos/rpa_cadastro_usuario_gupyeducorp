import time
import traceback
from contextlib import suppress

from botcity.core import DesktopBot
from botcity.maestro import BotMaestroSDK

from parametros import Parametros, inicializar_componentes

BotMaestroSDK.RAISE_NOT_CONNECTED = False
maestro = BotMaestroSDK.from_sys_args()
execution = maestro.from_sys_args().get_execution()

parametros = Parametros(maestro=maestro, debug=True)
logger, report = inicializar_componentes(parametros, execution)


def main():
    try:
        logger.info("====INICIO %s====", parametros.nome_processo)
        logger.info("Task ID is: %s", maestro.task_id)
        logger.info("Task Parameters are: %s", execution.parameters)
        report.start()

        #
        # O código principal da sua automação vai aqui
        #

        report.end(success=True)
    except Exception as e:  # pylint: disable=broad-exception-caught
        screenshot_erro = f"{parametros.pasta.imagens}\\{time.strftime("%Y-%m-%d_%H-%M-%S")}-except.png"
        with suppress(Exception):
            DesktopBot().save_screenshot(screenshot_erro)
        stack_trace = traceback.format_exc()
        logger.error("Processo finalizado com erro: %s [IMG - %s]\nStack Trace: %s", e, screenshot_erro, stack_trace)
        report.end(success=False, result_details=str(e))
    finally:
        logger.info("====FIM %s====", parametros.nome_processo)


if __name__ == "__main__":
    main()
