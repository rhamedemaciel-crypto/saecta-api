from fastapi import APIRouter
from models.institution import Institution

router = APIRouter(prefix="/api/institutions", tags=["Instituições"])

@router.post("/")
async def criar_instituicao(instituicao: Institution):
    # O Beanie faz a mágica de salvar no MongoDB aqui:
    await instituicao.insert()
    return {"status": "sucesso", "mensagem": "Instituição salva com sucesso!", "dados": instituicao}