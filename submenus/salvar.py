import tkinter as tk
from tkinter import messagebox
from salvar_imagem import SalvarImagem

class Salvar:
    def __init__(self, janela: tk.Tk, imagem):
        self.janela = tk.Toplevel(janela)
        self.janela.title("Salvar edição")
        self.janela.geometry('300x200')
        self.imagem = imagem
        self.salvador = SalvarImagem()

        tk.Label(
            self.janela,
            text="Digite o nome da imagem:"
        ).pack(pady=15)

        self.entrada_nome = tk.Entry(self.janela)
        self.entrada_nome.pack(padx=20, fill="x")

        tk.Button(
            self.janela,
            text="Salvar",
            command=self.confirmar_salvamento
        ).pack(pady=20)

    def confirmar_salvamento(self):
        nome = self.entrada_nome.get().strip()
        if not nome:
            messagebox.showwarning(
                "Aviso",
                "Digite um nome para a imagem."
            )
            return
        if not nome.lower().endswith((".jpg", ".jpeg", ".png")):
            nome += ".png"
        caminho = self.salvador.salvar(self.imagem, nome)
        if caminho:
            messagebox.showinfo(
                "Sucesso",
                f"Imagem salva em:\n{caminho}"
            )
            self.janela.destroy()