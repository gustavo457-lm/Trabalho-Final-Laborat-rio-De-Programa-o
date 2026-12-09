import tkinter as tk
import os
from PIL import Image, ImageOps, ImageTk

class SelecionarImagem:
    def __init__(self, janela: tk.Tk, ao_selecionar=None):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Selecionar Imagem")
        self.janela.geometry('320x500')
        self.janela.resizable(False, False)

        self.pasta = "imagens_disponiveis"
        self.ao_selecionar = ao_selecionar
        self.arquivos = []

        # 1. Título
        tk.Label(
            self.janela,
            text="Imagens Disponíveis",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        # 2. Lista com barra de rolagem
        frame_lista = tk.Frame(self.janela)
        frame_lista.pack(fill="both", expand=True, padx=15, pady=5)

        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side="right", fill="y")

        self.lista = tk.Listbox(
            frame_lista,
            yscrollcommand=scrollbar.set,
            font=("Arial", 10),
            activestyle="none",
            height=8
        )
        self.lista.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.lista.yview)

        self.lista.bind("<<ListboxSelect>>", self.mostrar_preview)

        # 3. Área de preview
        self.label_preview = tk.Label(
            self.janela,
            text="Clique em uma imagem para visualizar",
            bg="#ccd4db",
            width=35,
            height=10
        )
        self.label_preview.pack(padx=15, pady=10, fill="x")

        self.carregar_imagens()

        # 4. Botões
        frame_botoes = tk.Frame(self.janela)
        frame_botoes.pack(fill="x", padx=15, pady=10)

        tk.Button(
            frame_botoes,
            text="Selecionar",
            command=self.confirmar_selecao
        ).pack(side="left", expand=True, fill="x", padx=(0, 5))

        tk.Button(
            frame_botoes,
            text="Fechar",
            command=self.janela.destroy
        ).pack(side="right", expand=True, fill="x", padx=(5, 0))

    def carregar_imagens(self):
        os.makedirs(self.pasta, exist_ok=True)
        extensoes = (".png", ".jpg", ".jpeg")

        self.arquivos = [
            f for f in os.listdir(self.pasta)
            if f.lower().endswith(extensoes)
        ]

        self.lista.delete(0, tk.END)

        if not self.arquivos:
            self.lista.insert(tk.END, "Nenhuma imagem disponível.")
            self.lista.config(state="disabled")
            return

        self.lista.config(state="normal")
        for nome in self.arquivos:
            self.lista.insert(tk.END, nome)

    def mostrar_preview(self, event):
        selecao = self.lista.curselection()
        if not selecao:
            return

        nome_arquivo = self.arquivos[selecao[0]]
        caminho = os.path.join(self.pasta, nome_arquivo)

        img = Image.open(caminho)
        miniatura = ImageOps.contain(img, (180, 180))
        img_tk = ImageTk.PhotoImage(miniatura)

        self.label_preview.config(text="", image=img_tk, width=180, height=180)
        self.label_preview.image = img_tk

    def confirmar_selecao(self):
        selecao = self.lista.curselection()
        if not selecao:
            return

        nome_arquivo = self.arquivos[selecao[0]]
        caminho = os.path.join(self.pasta, nome_arquivo)

        if self.ao_selecionar:
            self.ao_selecionar(caminho)

        self.janela.destroy()