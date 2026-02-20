from fastapi import APIRouter, HTTPException
from typing import List
from models.course_class import CourseClass

router = APIRouter(
    prefix="/api/turmas",
    tags=["Gestão de Turmas"]
)

# 1. CADASTRAR TURMA
@router.post("/", response_model=CourseClass, status_code=201)
async def cadastrar_turma(turma: CourseClass):
    # Opcional: Verificar se já existe uma turma com o mesmo nome no mesmo ano
    await turma.insert()
    return turma

# 2. LISTAR TODAS AS TURMAS
@router.get("/", response_model=List[CourseClass])
async def listar_turmas():
    return await CourseClass.find_all().to_list()

# 3. BUSCAR TURMA POR ID
@router.get("/{id}", response_model=CourseClass)
async def obter_turma(id: str):
    turma = await CourseClass.get(id)
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")
    return turma