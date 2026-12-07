import tkinter as tk
from PIL import ImageTk, ImageOps
from imagem import Imagem
from logica_programa import LogicaPrograma
from submenus_gui import GerenciadorSubmenus

class InterfaceGUI:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Manipulador de Imagens")
        self.janela.geometry("800x600")
        self.gerenciador_submenus = GerenciadorSubmenus(self.janela)
        self.executor = LogicaPrograma()
        self.imagem_selecionada = Imagem('Teste.png') #Temporario, apenas para teste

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

    def botoes_init(self):
        b1 = tk.Button(self.frame_botoes, text="Adicionar Imagem")
        b1.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b1.config(command=lambda: self.gerenciador_submenus.adicionar_imagem(b1))
        
        b2 = tk.Button(self.frame_botoes, text="Selecionar Imagem")
        b2.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b2.config(command=lambda: self.gerenciador_submenus.selecionar_imagem(b2))

        b3 = tk.Button(self.frame_botoes, text="Mostrar anteriores")
        b3.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b3.config(command=lambda: self.gerenciador_submenus.mostrar_anteriores(b3))

        b4 = tk.Button(self.frame_botoes, text="Salvar")
        b4.pack(side='left', padx=5, pady=10, expand=True, fill='both')
        b4.config(command=lambda: self.gerenciador_submenus.salvar(b4))

    def filtros_init(self):
        tk.Label(self.frame_filtros, text="Filtros Disponíveis", fg="black", font=("Arial", 10)).pack(side='top', pady=5)
        tk.Button(self.frame_filtros, text="Escala de Cinza").pack(side='left', padx=5, pady=5, expand=True, fill='both')
        tk.Button(self.frame_filtros, text="Preto e Branco").pack(side='left', padx=5, pady=5, expand=True, fill='both')
        tk.Button(self.frame_filtros, text="Filtro Cartoon").pack(side='left', padx=5, pady=5, expand=True, fill='both')
        tk.Button(self.frame_filtros, text="Modo Foto Negativa").pack(side='left', padx=5, pady=5, expand=True, fill='both')
        tk.Button(self.frame_filtros, text="Modo Contorno").pack(side='left', padx=5, pady=5, expand=True, fill='both')
        tk.Button(self.frame_filtros, text="Modo Blurred").pack(side='left', padx=5, pady=5, expand=True, fill='both')
    
    def atualizar_preview_imagem(self):
        imagem_redimensionada = ImageOps.contain(self.imagem_selecionada.img, (800, 460))
        imagem_tk = ImageTk.PhotoImage(imagem_redimensionada)
        self.label_imagem.configure(text='', image=imagem_tk)
        self.label_imagem.image = imagem_tk # Necessario para o coletor de lixo não descartar a imagem
    
    def execucao(self):
        self.janela.mainloop()

if __name__ == '__main__':
    gui = InterfaceGUI()
    #gui.atualizar_preview_imagem()
    gui.execucao()