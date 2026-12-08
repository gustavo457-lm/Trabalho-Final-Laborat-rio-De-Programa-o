
from PIL import Image
from pathlib import Path

class salvar:
    def __init__(self, diretorio_final: str = "imagens_manipuladas"):
        self.diretorio_final = Path(diretorio_final)
        self.diretorio_final.mkdir(parents=True, exist_ok=True)

    def salvar(self,imagem: Image.Image, arquivo: str)-> Path: 
        caminho_final = self.diretorio_final / arquivo
        if caminho_final.exists():
            return None
        imagem.save(caminho_final)
        return caminho_final
        
        

