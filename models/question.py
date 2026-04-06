# models/question.py
from beanie import Document
from pydantic import Field
from typing import Optional, List

class Question(Document):
    disciplina_id: str = Field(..., description="ID da Disciplina (Subject)")
    assunto: str = Field(..., description="Ex: Revolução Francesa, Equações de 2º Grau")
    tipo: str = Field(..., description="MULTIPLA_ESCOLHA ou DISCURSIVA")
    dificuldade: str = Field(default="MEDIA", description="FACIL, MEDIA, DIFICIL")
    
    # Base da Pergunta
    enunciado: str = Field(..., description="Texto detalhado da pergunta")
    
    # Específico para Múltipla Escolha (Correção OMR)
    alternativas: Optional[List[str]] = Field(default=None, description="Lista de alternativas (A, B, C...)")
    gabarito_correto: Optional[str] = Field(default=None, description="Letra correta para a escolha múltipla")
    
    # Específico para Discursivas (CORREÇÃO VIA IA - GEMINI)
    resposta_esperada: Optional[str] = Field(
        default=None, 
        description="Rubrica ou padrão de resposta esperado para balizar a correção da IA"
    )

    class Settings:
        name = "questions"