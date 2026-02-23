from fastapi import APIRouter, HTTPException
from typing import List
from models.student import Student
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import gerar_qr_code_aluno 

# Rotas modularizadas para a entidade Aluno
router = APIRouter(
    prefix="/api/alunos",
    tags=["Gestão de Alunos"]
)

# 1. ROTA DE CADASTRO
@router.post("/", response_model=Student, status_code=201)
async def cadastrar_aluno(aluno: Student):
    # Validação de integridade: Impede a duplicação de chaves primárias lógicas (matrícula)
    aluno_existente = await Student.find_one(Student.matricula == aluno.matricula)
    if aluno_existente:
        raise HTTPException(status_code=400, detail="Já existe um aluno com esta matrícula.")
    
    # Executa a inserção inicial no banco de dados para garantir o registro
    await aluno.insert()
    
    # Invocação do módulo utilitário para renderizar o QR Code em formato PNG
    caminho_qr = gerar_qr_code_aluno(aluno.matricula)
    
    # Atualização de estado: Vincula o caminho relativo da imagem gerada ao atributo do modelo
    aluno.qr_code_hash = caminho_qr
    await aluno.save()
    
    return aluno

# 2. ROTA DE LISTAGEM
@router.get("/", response_model=List[Student])
async def listar_alunos():
    # Executa uma query de busca total na coleção e converte o cursor para uma lista estática
    alunos = await Student.find_all().to_list()
    return alunos