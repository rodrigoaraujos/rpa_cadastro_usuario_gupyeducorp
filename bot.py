import logging
import sys
import time
import traceback
from contextlib import suppress

import monitor
from botcity.core import DesktopBot
from botcity.maestro import AutomationTaskFinishStatus, BotMaestroSDK

from parametros import Parametros

BotMaestroSDK.RAISE_NOT_CONNECTED = False
maestro = BotMaestroSDK()
execution = maestro.from_sys_args().get_execution()

parametros = Parametros(maestro=maestro, debug=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(module)s.%(funcName)s - %(message)s",
    handlers=[
        logging.FileHandler(f"{parametros.pasta.logs}\\log_{time.strftime("%Y-%m-%d")}.txt", "a+"),  # Salvar log
        logging.StreamHandler(stream=sys.stdout),  # Mostrar log no terminal
    ],
)

report = monitor.Report(
    nome_processo=parametros.nome_processo,
    bot_id=parametros.bot_id,
    logger=logging.getLogger(__name__),
    recipients=parametros.email,
    smtp_auth=parametros.smtp_auth,
    maestro=monitor.MaestroReport(AutomationTaskFinishStatus, BotMaestroSDK(), execution),
)


def main():
    try:
        logging.info("====INICIO %s====", parametros.nome_processo)
        logging.info("Task ID is: %s", execution.task_id)
        logging.info("Task Parameters are: %s", execution.parameters)
        report.start()

        # Codigo principal vai aqui
        i = 2
        try:
            while True:
                print(10 / i)
                report.add_exec_data("Divisão", i, True)
                i = i - 1
        except ZeroDivisionError:
            report.add_exec_data("Divisão", i, False, "[BUSINESS] divisão por zero")
        # Codigo principal vai aqui

        report.end(success=True)
    except Exception as e:  # pylint: disable=broad-exception-caught
        screenshot_erro = f"{parametros.pasta.imagens}\\{time.strftime("%Y-%m-%d_%H-%M-%S")}-except.png"
        with suppress(Exception):
            DesktopBot().save_screenshot(screenshot_erro)
        stack_trace = traceback.format_exc()
        logging.error("Processo finalizado com erro: %s [IMG - %s]\nStack Trace: %s", e, screenshot_erro, stack_trace)
        report.end(success=False, result_details=str(e))
    finally:
        logging.info("====FIM %s====", parametros.nome_processo)


if __name__ == "__main__":
    main()
