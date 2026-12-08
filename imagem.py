from PIL import Image

class Imagem:
    def __init__(self, nome_arquivo: str):
        self.nome_arquivo = nome_arquivo
        self.img_original = Image.open(nome_arquivo)
        self.img = self.img_original.copy()