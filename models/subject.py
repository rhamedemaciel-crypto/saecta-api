# models/subject.py
from beanie import Document
from pydantic import Field
from typing import Optional

class Subject(Document):
    nome: str = Field(..., description="Ex: Matemática, História")
    area_conhecimento: Optional[str] = Field(default=None, description="Ex: Ciências Humanas, Exatas")

    class Settings:
        name = "subjects"