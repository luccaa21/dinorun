from dino import Dino
import tkinter as tk

LARGURA = 600
ALTURA = 400

class Jogo:

    def __init__(self):
        # criação da janela
        self.janela = tk.Tk()
        # criação do canva (lugar de desenho na janela)
        self.canvas = tk.Canvas(self.janela, width = LARGURA, height = ALTURA, bg = "white")
        # instanciando um dino
        self.dino = Dino()
        # bindando a tecla space pra pular
        self.janela.bind("<space>", lambda event: self.dino.pular())

        self.canvas.pack()
        self.loop()

    def loop(self):
        self.dino.atualizar()
        self.canvas.delete("all")
        self.canvas.create_line(0, 300, LARGURA, 300)
        x1, y1, x2, y2 = self.dino.obter_coordenadas()
        self.canvas.create_rectangle(x1, y1, x2, y2, fill = "gray")
        self.janela.after(16, self.loop)

jogo = Jogo()
jogo.janela.mainloop()