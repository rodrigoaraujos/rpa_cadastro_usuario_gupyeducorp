from pydantic import BaseModel

class GupyConfig(BaseModel):
    cpf: str
    senha: str