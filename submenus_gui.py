import tkinter as tk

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