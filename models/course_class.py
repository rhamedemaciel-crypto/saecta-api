from beanie import Document
from pydantic import Field
from typing import Optional

class CourseClass(Document):
    nome_turma: str = Field(..., description="Ex: 1º Período - Direito Noturno")
    ano_letivo: int = Field(..., description="Ex: 2026")
    turno: str = Field(..., description="MATUTINO, VESPERTINO ou NOTURNO")
    coordenador_id: Optional[str] = None

    instituicao_id: Optional[str] = Field(default=None, description="ID da Escola/Instituição")

    class Settings:
        name = "classes"