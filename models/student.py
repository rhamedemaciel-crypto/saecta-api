from beanie import Document
from pydantic import Field
from typing import Optional, List, Dict

class Student(Document):
    nome: str = Field(..., description="Nome completo do aluno")
    matricula: str = Field(..., description="Número de matrícula único")
    turma_id: Optional[str] = Field(default=None, description="ID da turma")
    qr_code_hash: Optional[str] = Field(default=None, description="Hash do QR Code")
    status: str = Field(default="MATRICULADO")
    # Este campo guardará a data da prova e as respostas extraídas
    avaliacoes: List[Dict] = Field(default=[], description="Histórico de provas corrigidas")

    class Settings:
        name = "students"