from PIL import Image
from tkinter import messagebox
from tkinter import messagebox
from pathlib import Path

class salvar:
    def __init__(self, diretorio_final: str = "imagens_manipuladas"):
        self.diretorio_final = Path(diretorio_final)
        self.diretorio_final.mkdir(parents=True, exist_ok=True)

    def _confirmar_sobrescrita(self, caminho: Path) -> bool:
        return messagebox.askyesno(
            title="AVISO",
            message=f"A imagem '{caminho.name}' já existe em '{caminho.parent}'.\n\nDeseja sobrescrever?",
        )
    
    def salvar(self,imagem: Image.Image,nome_arquivo: str) -> Path | None:
        caminho_final = self.diretorio_final / nome_arquivo
        if caminho_final.exists():
            if not self._confirmar_sobrescrita(caminho_final):
                return None
            if not self._confirmar_sobrescrita(caminho_final):
                return None
        imagem.save(caminho_final)
        return caminho_final
        