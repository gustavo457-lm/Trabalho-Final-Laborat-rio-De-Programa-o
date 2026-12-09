import tkinter as tk
from submenus.adicionar_imagem import AdicionarImagem
from submenus.mostrar_anteriores import MostrarAnteriores
from submenus.salvar import Salvar
from submenus.selecionar_imagem import SelecionarImagem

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