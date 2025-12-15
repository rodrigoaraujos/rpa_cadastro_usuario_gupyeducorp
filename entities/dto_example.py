from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict



class GupyConfig(BaseModel):
    cpf: str
    senha: str


class somaDTO(BaseModel):
    a: int
    b: int


class ClienteDTO(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str


# cliente_dto = ClienteDTO(
#     id=1,
#     nome='João Silva',
# )


