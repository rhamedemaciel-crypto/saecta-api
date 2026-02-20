import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

async def testar_conexao():
    # URL padrão do MongoDB rodando no seu Docker local
    MONGO_URL = "mongodb://localhost:27017"
    
    print("⏳ Tentando conectar ao banco de dados do SAECTA...")
    
    try:
        # Cria o "motorista"
        cliente = AsyncIOMotorClient(MONGO_URL)
        
        # Envia um comando 'ping' para ver se o banco responde
        await cliente.admin.command('ping')
        
        print("✅ SUCESSO! O Python conectou perfeitamente ao MongoDB no Docker!")
        
    except Exception as erro:
        print("❌ Ops! Não foi possível conectar. Erro:", erro)

# Executa a função assíncrona
if __name__ == "__main__":
    asyncio.run(testar_conexao())