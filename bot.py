import logging
import sys
import time
from contextlib import suppress

import monitor
from botcity.core import DesktopBot
from botcity.maestro import AutomationTaskFinishStatus, BotMaestroSDK

from parametros import Parametros

parametros = Parametros(True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(module)s.%(funcName)s - %(message)s",
    handlers=[
        logging.FileHandler(f"{parametros.pasta.logs}\\log.txt", "a+"),  # Salvar log
        logging.StreamHandler(stream=sys.stdout),  # Mostrar log no terminal
    ],
)

BotMaestroSDK.RAISE_NOT_CONNECTED = False
maestro = BotMaestroSDK.from_sys_args()
execution = maestro.get_execution()

report = monitor.Report(
    nome_processo=parametros.nome_processo,
    bot_id=parametros.bot_id,
    logger=logging.getLogger(__name__),
    recipients=parametros.email,
    smtp_auth=parametros.smtp_auth,
    maestro=monitor.MaestroReport(AutomationTaskFinishStatus, BotMaestroSDK, execution),
)


def main():
    try:
        logging.info("====INICIO %s====", parametros.nome_processo)
        logging.info("Task ID is: %s", execution.task_id)
        logging.info("Task Parameters are: %s", execution.parameters)
        report.start()

        # Codigo principal vai aqui

        # Codigo principal vai aqui

        report.end(success=True)
    except Exception as e:  # pylint: disable=broad-exception-caught
        screenshot_erro = f"{parametros.pasta.imagens}\\{time.strftime("%Y-%m-%d_%H-%M-%S")}-except.png"
        with suppress(Exception):
            DesktopBot().save_screenshot(screenshot_erro)
        logging.error("Processo finalizado com erro %s [IMG - %s]", e, screenshot_erro)
        report.end(success=False, result_details=str(e))
    finally:
        logging.info("====FIM %s====", parametros.nome_processo)


if __name__ == "__main__":
    main()
