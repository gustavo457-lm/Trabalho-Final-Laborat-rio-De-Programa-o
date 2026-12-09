from tkinter import messagebox
from pathlib import Path
from PIL import Image

class SalvarImagem:
    def __init__(self, diretorio_final="imagens_manipuladas"):
        self.diretorio_final = Path(diretorio_final)
        try:
            self.diretorio_final.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            print(f"Erro ao criar o diretório '{self.diretorio_final}': {e}")

    def _confirmar_sobrescrita(self, caminho):
        return messagebox.askyesno(
            title="AVISO",
            message=f"A imagem '{caminho.name}' já existe em '{caminho.parent}'.\n\nDeseja sobrescrever?"
        )

    def salvar(self, imagem: Image.Image, nome_arquivo: str):
        caminho_final = self.diretorio_final / nome_arquivo

        try:
            if caminho_final.exists():
                if not self._confirmar_sobrescrita(caminho_final):
                    return None
            imagem.save(caminho_final)
        except (OSError, ValueError) as e:
            print(f"Erro ao salvar a imagem '{caminho_final}': {e}")
            return None

        return caminho_final
