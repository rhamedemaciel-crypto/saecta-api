import qrcode
import os

def gerar_qr_code_aluno(matricula: str) -> str:
    """
    Função responsável por gerar um QR Code contendo a matrícula do aluno 
    e persistir a imagem no sistema de arquivos local.
    """
    # 1. Instanciação do Objeto QRCode
    # Define os parâmetros de formatação geométrica e tolerância a falhas.
    qr = qrcode.QRCode(
        version=1, # Complexidade da matriz 
        error_correction=qrcode.constants.ERROR_CORRECT_L, # Nível de correção de erro (Low)
        box_size=10, # Escala de cada "pixel" do QR Code
        border=4, # Margem de segurança obrigatória para escaneamento
    )
    
    # 2. Injeção de Dados (Payload)
    # Codifica a matrícula dentro da matriz visual.
    qr.add_data(matricula)
    qr.make(fit=True)

    # 3. Renderização Gráfica
    # Transforma a matriz de dados em uma imagem rasterizada (PNG).
    img = qr.make_image(fill_color="black", back_color="white")
    
    # 4. Definição do Diretório e Persistência
    # Garante a existência da pasta e salva o arquivo em disco.
    diretorio = "uploads/qrcodes"
    os.makedirs(diretorio, exist_ok=True) 
    caminho_arquivo = os.path.join(diretorio, f"{matricula}_qrcode.png")
    
    img.save(caminho_arquivo)
    

    return caminho_arquivo