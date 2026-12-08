import os
import shutil
import tkinter as tk
from tkinter import filedialog
from download import Download
from imagem import Imagem

class GerenciadorSubmenus:
    def __init__(self, janela: tk.Tk):
        self.janela_principal = janela

    def adicionar_imagem(self, botao: tk.Button):
        botao.config(state='disabled')
        subjanela = AdicionarImagem(self.janela_principal).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal'))

    def selecionar_imagem(self, botao: tk.Button):
        botao.config(state='disabled')
        subjanela = SelecionarImagem(self.janela_principal).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal'))

    def mostrar_anteriores(self, botao: tk.Button):
        botao.config(state='disabled')
        subjanela = MostrarAnteriores(self.janela_principal).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal'))

    def salvar(self, botao: tk.Button):
        botao.config(state='disabled')
        subjanela = Salvar(self.janela_principal).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal'))

class AdicionarImagem:
    def __init__(self, janela: tk.Tk):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Adicionar Imagem")
        self.janela.geometry('300x400')
        container = tk.Frame(self.janela)
        container.pack(expand=True, fill="x", padx=25)

    # 1. Botão "Abrir Arquivo"
        self.btn_arquivo = tk.Button(
            container,
            text="Abrir Arquivo",
            font=("Arial", 11),
            height=2,
            command=self.abrir_arquivo,
        )
        self.btn_arquivo.pack(fill="x", pady=(10, 15))

        # 2. Palavra "ou"
        tk.Label(container, text="ou", font=("Arial", 11, "bold"), fg="#555555").pack(
            pady=5
        )

        # 3. Retângulo com "URL:" e campo de entrada
        frame_url = tk.LabelFrame(
            container,
            text="URL:",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10,
            bd=2,
            relief="groove",
        )
        frame_url.pack(fill="x", pady=(15, 15))

        self.entrada_url = tk.Entry(frame_url, font=("Arial", 10))
        self.entrada_url.pack(fill="x")

        # 4. Botão "Baixar Imagem"
        self.btn_baixar = tk.Button(
            container,
            text="Baixar Imagem",
            font=("Arial", 11),
            height=2,
            command=self.baixar_imagem,
        )
        self.btn_baixar.pack(fill="x")

    def abrir_arquivo(self):
      caminho = filedialog.askopenfilename(
          parent=self.janela,
          title="Selecione uma imagem",
          filetypes=[("Imagens JPG e PNG", "*.jpg *.jpeg *.png")],
      )
      if caminho:
        pasta_destino = "imagens_disponiveis"
        os.makedirs(pasta_destino, exist_ok=True)

        nome_arquivo = os.path.basename(caminho)
        caminho_final = os.path.join(pasta_destino, nome_arquivo)

        if os.path.abspath(caminho) != os.path.abspath(caminho_final):
          shutil.copy2(caminho, caminho_final)

        self.janela.destroy()


    def baixar_imagem(self):
      url = self.entrada_url.get().strip()
      if url:
        downloader = Download("imagens_disponiveis")
        caminho_final = downloader.baixar(url)
        self.janela.destroy()

class SelecionarImagem:
    def __init__(self, janela: tk.Tk):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Selecionar Imagem")
        self.janela.geometry('300x400')
    
class MostrarAnteriores:
    def __init__(self, janela: tk.Tk):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Imagens anteriormente editadas")
        self.janela.geometry('300x400')

class Salvar:
    def __init__(self, janela: tk.Tk):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Salvar edição")
        self.janela.geometry('300x400')