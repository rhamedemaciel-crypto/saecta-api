# models/assessment.py
from beanie import Document
from pydantic import Field
from typing import List, Optional

class Assessment(Document):
    titulo: str = Field(..., description="Ex: Prova Bimestral de História - 1º Ano")
    disciplina_id: str = Field(..., description="ID da Disciplina")
    autor_id: str = Field(..., description="ID do Professor que criou a prova")
    
    # Relações
    turmas_ids: List[str] = Field(default=[], description="Turmas a quem a prova será aplicada")
    questoes_ids: List[str] = Field(default=[], description="Lista de IDs das Questões que compõem a prova")
    
    data_aplicacao: Optional[str] = Field(default=None, description="Data prevista para a avaliação")

    class Settings:
        name = "assessments"