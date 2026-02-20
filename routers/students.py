from fastapi import APIRouter, HTTPException
from typing import List
from models.student import Student

# Criamos um "mini-aplicativo" de rotas exclusivo para os alunos
router = APIRouter(
    prefix="/api/alunos",
    tags=["Gestão de Alunos"]
)

# 1. ROTA DE CADASTRO (Cria um aluno novo no banco)
@router.post("/", response_model=Student, status_code=201)
async def cadastrar_aluno(aluno: Student):
    # Verifica se a matrícula já existe para não ter aluno duplicado
    aluno_existente = await Student.find_one(Student.matricula == aluno.matricula)
    if aluno_existente:
        raise HTTPException(status_code=400, detail="Já existe um aluno com esta matrícula.")
    
    # Se for novo, salva no MongoDB
    await aluno.insert()
    return aluno

# 2. ROTA DE LISTAGEM (Puxa todos os alunos do banco)
@router.get("/", response_model=List[Student])
async def listar_alunos():
    alunos = await Student.find_all().to_list()
    return alunos