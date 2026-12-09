import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageOps
from download import Download
from salvar import SalvarImagem
from imagem import Imagem


class GerenciadorSubmenus:
    def __init__(self, janela: tk.Tk):
        self.janela_principal = janela

    def adicionar_imagem(self, botao: tk.Button):
        botao.config(state='disabled')
        subjanela = AdicionarImagem(self.janela_principal).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal') if event.widget == subjanela else None)

    def selecionar_imagem(self, botao: tk.Button, ao_selecionar=None):
        botao.config(state='disabled')
        subjanela = SelecionarImagem(self.janela_principal, ao_selecionar).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal') if event.widget == subjanela else None)

    def mostrar_anteriores(self, botao, historico=None, ao_selecionar=None):
        botao.config(state='disabled')
        subjanela = MostrarAnteriores(self.janela_principal, historico, ao_selecionar).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal') if event.widget == subjanela else None)

    def salvar(self, botao: tk.Button, imagem):
        botao.config(state='disabled')
        subjanela = Salvar(self.janela_principal, imagem).janela
        subjanela.bind('<Destroy>', lambda event: botao.config(state='normal') if event.widget == subjanela else None)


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
            downloader.baixar(url)
            self.janela.destroy()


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
