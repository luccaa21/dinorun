from dino import Dino
from obstaculo import Obstaculo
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
        # contador pra criação de obstáculos
        self.contador_frames = 0
        # lista para ter vários obstáculos
        self.obstaculos = []

        # exibe e posiciona o widget Canvas dentro da janela criada - fazendo aparecer na tela
        self.canvas.pack()
        # chama o método 
        self.loop()

    def loop(self):
        self.dino.atualizar()
        # precisamos apagar o desenho anterior pra redesenhar
        self.canvas.delete("all")
        self.canvas.create_line(0, 300, LARGURA, 300)
        x1, y1, x2, y2 = self.dino.obter_coordenadas()
        self.canvas.create_rectangle(x1, y1, x2, y2, fill = "gray")
        # atualizamos a variável de contador pra criação de obstáculos
        self.contador_frames += 1
        # verificamos se é hora de criar um obstáculo - a cada 90 frames (~1.5 segundo)
        if (self.contador_frames % 90 == 0):
            self.obstaculos.append(Obstaculo())
        for obs in self.obstaculos[:]: # percorre uma cópia segura da lista - para poder excluir o item dentro dela
            obs.atualizar()
            dino_x1, dino_y1, dino_x2, dino_y2 = self.dino.obter_coordenadas()
            obs_x1, obs_y1, obs_x2, obs_y2 = obs.obter_coordenadas()
            self.canvas.create_rectangle(obs_x1, obs_y1, obs_x2, obs_y2, fill = "green")
            if (obs.saiu_da_tela()):
                self.obstaculos.remove(obs)
            if (dino_x2 >= obs_x1 and dino_y2 >= obs_y1 and dino_x1 <= obs_x2 and dino_y1 <= obs_y2):
                # colisão!
                self.canvas.create_text(300, 150, text="GAME OVER")
                return # interrompe
        # agenda para que essa mesma função seja executada novamente depois de 16 milissegundos (~60 fps)
        self.janela.after(16, self.loop)

jogo = Jogo()
# cria um loop que fica rodando pra manter a janela viva
jogo.janela.mainloop()