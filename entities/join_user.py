from pydantic import BaseModel

class JoinConfig(BaseModel):
    cpf: str
    senha: str