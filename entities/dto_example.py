from pydantic import BaseModel


class somaDTO(BaseModel):
    a: int
    b: int


class ClienteDTO(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str


cliente_dto = ClienteDTO(
    id=1,
    nome='João Silva',
)
