from pydantic import BaseModel

# Eemplo de uso para entidades relacionadas ao SAP
# Sempre utilize entidades, deixa o código mais organizado e fácil de manter


class CredentialSap(BaseModel):
    user: str
    password: str
    client: str
