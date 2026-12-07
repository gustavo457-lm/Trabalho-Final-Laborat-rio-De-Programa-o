from PIL import Image

class Imagem:
    def __init__(self, nome_arquivo: str):
        self.nome_arquivo = nome_arquivo
        self.img = Image.open(nome_arquivo)