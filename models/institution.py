# models/institution.py
from beanie import Document
from pydantic import Field
from typing import Optional

class Institution(Document):
    nome: str = Field(..., description="Nome da Escola/Instituição")
    municipio: str = Field(..., description="Cidade da Instituição")
    estado: str = Field(..., description="Estado (UF)")
    tipo: str = Field(default="MUNICIPAL", description="MUNICIPAL, ESTADUAL, PRIVADA")
    diretor_id: Optional[str] = Field(default=None, description="ID do Diretor responsável")

    class Settings:
        name = "institutions"