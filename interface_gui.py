import os
import tkinter as tk
from PIL import ImageTk, ImageOps
from imagem import Imagem
from logica_programa import LogicaPrograma
from submenus_gui import GerenciadorSubmenus
from filtros import EscalaCinza, PretoEBranco, FiltroCartoon, FotoNegativa, ModoContorno, ModoBlurred


class InterfaceGUI:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Manipulador de Imagens")
        self.janela.geometry("800x600")
        self.gerenciador_submenus = GerenciadorSubmenus(self.janela)
        self.executor = LogicaPrograma()
        self.imagem_selecionada = None
        self.nome_imagem_atual = ""
        self.historico = []  # Vai guardar tuplas: (texto_exibido, copia_da_imagem)

        self.frame_botoes = tk.Frame(self.janela, bg="#565d64", height=60)
        self.frame_imagem = tk.Frame(self.janela, bg="#ccd4db", height=460)
        self.frame_filtros = tk.Frame(self.janela, bg="#565d64", height=80)

        self.frame_botoes.pack(side="top", fill="x")
        self.frame_botoes.pack_propagate(False)
        self.frame_imagem.pack(fill="both", expand=True)
        self.frame_filtros.pack(side="bottom", fill="x")

        self.botoes_init()
        self.label_imagem = tk.Label(self.frame_imagem, text="Nenhuma imagem selecionada até o momento", fg='black', font=("Arial", 16, 'bold'))
        self.label_imagem.pack(expand=True)
        self.filtros_init()

    def carregar_do_historico(self, item_escolhido):
        descricao, img_salva = item_escolhido
        self.imagem_selecionada.img = img_salva.copy()
        self.atualizar_preview_imagem()

    def botoes_init(self):
        b1 = tk.Button(self.frame_botoes, text="Adicionar Imagem")
        b1.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b1.config(command=lambda: self.gerenciador_submenus.adicionar_imagem(b1))

        b2 = tk.Button(self.frame_botoes, text="Selecionar Imagem")
        b2.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b2.config(command=lambda: self.gerenciador_submenus.selecionar_imagem(b2, self.trocar_imagem))

        b3 = tk.Button(self.frame_botoes, text="Mostrar anteriores")
        b3.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b3.config(command=lambda: self.gerenciador_submenus.mostrar_anteriores(b3, self.historico, self.carregar_do_historico))

        b4 = tk.Button(self.frame_botoes, text="Salvar")
        b4.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b4.config(command=lambda: self.gerenciador_submenus.salvar(b4, self.imagem_selecionada.img) if self.imagem_selecionada else None)

    def filtros_init(self):
        tk.Label(self.frame_filtros, text="Filtros Disponíveis", fg="black", font=("Arial", 10)).pack(side='top', pady=5)

        f1 = tk.Button(self.frame_filtros, text="Escala de Cinza")
        f1.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f1.config(command=lambda: self.aplicar_filtro(EscalaCinza))

        f2 = tk.Button(self.frame_filtros, text="Preto e Branco")
        f2.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f2.config(command=lambda: self.aplicar_filtro(PretoEBranco))

        f3 = tk.Button(self.frame_filtros, text="Filtro Cartoon")
        f3.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f3.config(command=lambda: self.aplicar_filtro(FiltroCartoon))

        f4 = tk.Button(self.frame_filtros, text="Modo Foto Negativa")
        f4.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f4.config(command=lambda: self.aplicar_filtro(FotoNegativa))

        f5 = tk.Button(self.frame_filtros, text="Modo Contorno")
        f5.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f5.config(command=lambda: self.aplicar_filtro(ModoContorno))

        f6 = tk.Button(self.frame_filtros, text="Modo Blurred")
        f6.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f6.config(command=lambda: self.aplicar_filtro(ModoBlurred))

        f7 = tk.Button(self.frame_filtros, text="Foto Original")
        f7.pack(side='left', padx=5, pady=5, expand=True, fill='both')
        f7.config(command=lambda: self.aplicar_filtro())

    def atualizar_preview_imagem(self):
        imagem_redimensionada = ImageOps.contain(self.imagem_selecionada.img, (800, 460))
        imagem_tk = ImageTk.PhotoImage(imagem_redimensionada)
        self.label_imagem.configure(text='', image=imagem_tk)
        self.label_imagem.image = imagem_tk  # Necessario para o coletor de lixo não descartar a imagem

    def aplicar_filtro(self, filtro=None):
        if self.imagem_selecionada is None:
            return
        if filtro is None:
            self.imagem_selecionada.img = self.imagem_selecionada.img_original.copy()
        else:
            instancia = filtro()
            self.imagem_selecionada.img = instancia.aplicar(self.imagem_selecionada.img_original)

            descricao = f"{self.nome_imagem_atual} - {instancia.nome}"
            nomes_no_historico = [item[0] for item in self.historico]
            if descricao not in nomes_no_historico:
                self.historico.append((descricao, self.imagem_selecionada.img.copy()))

        self.atualizar_preview_imagem()

    def trocar_imagem(self, caminho):
        self.imagem_selecionada = Imagem(caminho)
        self.nome_imagem_atual = os.path.basename(caminho)
        self.atualizar_preview_imagem()

    def execucao(self):
        self.janela.mainloop()


if __name__ == '__main__':
    gui = InterfaceGUI()
    gui.execucao()
