# pylint: disable=too-few-public-methods,too-many-instance-attributes

import dataclasses
import getpass
import logging
import os
import sys
import time

import dotenv
import monitor
from botcity.maestro import AutomationTaskFinishStatus, BotMaestroSDK
from google.cloud import secretmanager
from monitor import Recipients, SmtpAuth
from slugify import slugify


@dataclasses.dataclass
class Sap:
    client_number: str
    connection_name: str
    language: str
    url: str
    login: str
    password: str


@dataclasses.dataclass
class Pasta:
    logs: str
    originais: str
    processados: str
    imagens: str
    temp: str


class Parametros:
    """Classe para armazenar configurações"""

    def __init__(self, debug: bool = False, maestro=None, pipeline: bool = False):
        self.debug = debug
        self.maestro = maestro
        self.pipeline = pipeline
        self.nome_processo = "Nome do Bot"
        self.bot_id = slugify(self.nome_processo, separator="_")
        self._env_file()

        # Configuração de Pastas
        raiz = os.path.join(r"d:\Automation Anywhere", getpass.getuser(), self.nome_processo)
        data_hoje = time.strftime("%Y-%m-%d")
        self.pasta = Pasta(
            logs=os.path.join(raiz, "Logs", data_hoje),
            imagens=os.path.join(raiz, "Logs", data_hoje, "Imagens"),
            originais=os.path.join(raiz, "Originais", data_hoje),
            processados=os.path.join(raiz, "Processados", data_hoje),
            temp=os.path.join(raiz, "temp"),
        )
        self._criar_pastas()

        # Configuração de Credenciais e E-mail
        self.email = self._configuracao_email()
        self.sap = Sap(
            client_number="200",
            connection_name="002 - QUALIDADE S4HANA",
            language="PT",
            url=os.getenv("URL_SAP"),
            login=os.getenv("SAP_LOGIN"),
            password=os.getenv("SAP_PASS"),
        )
        self.smtp_auth = SmtpAuth(
            server=os.getenv("SMTP_SERVER"),
            port=int(os.getenv("SMTP_PORT", "0")),
            login=os.getenv("SMTP_LOGIN"),
            password=os.getenv("SMTP_PASSWORD"),
            from_email=os.getenv("SMTP_FROM"),
        )

    def _configuracao_email(self) -> Recipients:
        if self.debug:
            return Recipients(
                to=[f"{getpass.getuser()}@valgroupco.com"],
                cc=[""],
                bcc=[""],
            )
        return Recipients(
            to=[""],
            cc=[""],
            bcc=["suporte.valgroup@earqconsultoria.com", "monitoramento.rpa@valgroupco.com"],
        )

    def _env_file(self):
        if not os.path.exists(".env") and os.getenv("GCP_RPA_APPLICATION_CREDENTIALS"):
            client = secretmanager.SecretManagerServiceClient.from_service_account_json(
                os.getenv("GCP_RPA_APPLICATION_CREDENTIALS")
            )

            response = client.access_secret_version(
                request={"name": f"projects/{os.getenv("GOOGLE_PROJECT_ID")}/secrets/{self.bot_id}/versions/latest"}
            )

            payload = response.payload.data.decode("UTF-8")

            with open(".env", "w", encoding="utf-8") as env_file:
                env_file.write(payload)

            dotenv.load_dotenv()

    def _criar_pastas(self) -> None:
        if not self.pipeline:
            for caminho in dataclasses.asdict(self.pasta).values():
                os.makedirs(caminho, exist_ok=True)


def inicializar_componentes(parametros: Parametros, execution):
    """Inicializa logger e o report."""
    # Configuração do Logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(module)s.%(funcName)s - %(message)s",
        handlers=[
            logging.FileHandler(f"{parametros.pasta.logs}\\log_{time.strftime('%Y-%m-%d')}.txt", "a+"),
            logging.StreamHandler(stream=sys.stdout),
        ],
    )
    logger = logging.getLogger(__name__)

    # Configuração do Report
    report = monitor.Report(
        nome_processo=parametros.nome_processo,
        bot_id=parametros.bot_id,
        logger=logger,
        recipients=parametros.email,
        smtp_auth=parametros.smtp_auth,
        maestro=monitor.MaestroReport(AutomationTaskFinishStatus, BotMaestroSDK(), execution),
    )
    return logger, report


__all__ = ["Parametros", "inicializar_componentes"]
