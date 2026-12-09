import tkinter as tk
import os
from PIL import Image, ImageOps, ImageTk

class MostrarAnteriores:
    def __init__(self, janela: tk.Tk, historico=None, ao_selecionar=None):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Imagens anteriormente editadas")
        self.janela.geometry('320x500')
        self.janela.resizable(False, False)

        self.historico = historico if historico is not None else []
        self.ao_selecionar = ao_selecionar

        # 1. Título
        tk.Label(
            self.janela,
            text="Histórico de Edições",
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

        # 3. Área de preview da imagem selecionada
        self.label_preview = tk.Label(
            self.janela,
            text="Clique em um item para ver a imagem",
            bg="#ccd4db",
            width=35,
            height=10
        )
        self.label_preview.pack(padx=15, pady=10, fill="x")

        self.carregar_historico()

        # 4. Botão
        frame_botoes = tk.Frame(self.janela)
        frame_botoes.pack(fill="x", padx=15, pady=10)

        tk.Button(
            frame_botoes,
            text="Fechar",
            command=self.janela.destroy
        ).pack(fill="x")

    def carregar_historico(self):
        self.lista.delete(0, tk.END)

        if not self.historico:
            self.lista.insert(tk.END, "Nenhuma imagem editada ainda.")
            self.lista.config(state="disabled")
            return

        self.lista.config(state="normal")
        for i, item in enumerate(self.historico, start=1):
            self.lista.insert(tk.END, f"{i}. {item[0]}")

    def mostrar_preview(self, event):
        selecao = self.lista.curselection()
        if not selecao:
            return

        indice = selecao[0]
        _, img_salva = self.historico[indice]

        miniatura = ImageOps.contain(img_salva, (180, 180))
        img_tk = ImageTk.PhotoImage(miniatura)

        self.label_preview.config(text="", image=img_tk, width=180, height=180)
        self.label_preview.image = img_tk